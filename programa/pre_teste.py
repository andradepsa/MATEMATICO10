#!/usr/bin/env python3
"""Pré-teste COMPLETO antes do publicador (ordem de Paulo, 2026-12-19 21:14).

Paulo: "teste prévio bem completo, tudo, não faltar nada" e "até mais
completo que teste programa já feito". Então o pré-teste verifica TUDO:

1. MESMO teste da postagem: roda publicar_lote.py em seco (anti-repetição
   slug/hash/título/tema semelhante contra sitemap ao vivo + aprovados já
   aguardando; gerar_pagina.py schema/padrão/SEO/HTML). O publicador
   retesta depois também: antes E depois, sem atrapalhar o que já existe.
2. MAIS que o publicador (só o pré-teste verifica):
   - zip seguro: sem caminho ../, sem zip dentro de zip, sem arquivo
     não-JSON escondido, tamanho descompactado limitado;
   - slug/título/descricao: tamanho, ENEM no título, slug sem prefixo
     trilha- (slug cru), descricao diferente do título;
   - conteúdo mínimo: introdução, texto de cada etapa, porque, fonte;
   - sem repetição dentro da página: questões, exemplos e títulos de
     etapa duplicados barram;
   - conteúdo ou descricao duplicados contra lote + aguardando barram
     (mesmo texto com slug diferente não passa);
   - BNCC: área válida e compatível com a matéria (CHS/CNT/MAT/LGG/LP);
   - e-mail da equipe reconhecido; CTA só Hotmart/Udemy/Matemático 10;
   - links de trilhas existem no sitemap (link interno quebrado barra);
   - índice da matéria (trilhas-<matéria>) existe no sitemap, senão a
     página nasceria órfã;
   - HTML gerado conferido de novo: lang, viewport, meta/og, links
     internos resolvíveis, sem undefined/None/mojibake/script injetado,
     tamanho são, chave de progresso com o slug;
   - sitemap simulado: XML válido e slug entrando uma vez só;
   - vício de gabarito: resposta sempre na mesma posição é CORRIGIDO
     embaralhando as alternativas de forma balanceada (conjunto de
     opções e resposta preservados; máximo 4 de 10 na mesma posição).
3. Avisos de qualidade (não barram, ficam registrados): porque curto,
   texto de etapa raso, introdução curta, resposta sempre a mais longa.

Resultado:
- APROVADO: JSON (já embaralhado) em aguardando-relogio/, esperando o
  relógio de 12min + limite 10/h, juntando lote máximo.
- BARRADO: motivo exato volta para a IA dona (ponte responde por e-mail).
Nada é publicado aqui. Exit 0 mesmo com barrados; !=0 só falha do programa.

Uso:
  pre_teste.py --sitemap BASE.xml [--aguardando DIR] entrada.json|pasta|pacote.zip [...]
  pre_teste.py --autoteste"""
import argparse, hashlib, html as html_mod, json, random, re, shutil, subprocess
import sys, tempfile, unicodedata, zipfile
from collections import Counter
from pathlib import Path
from urllib.parse import urljoin, urlparse
import xml.etree.ElementTree as ET

BASE = Path(__file__).resolve().parent
AGUARDANDO_PADRAO = BASE / 'aguardando-relogio'
RELATORIO = BASE / 'pre-teste-ultimo.json'
EQUIPE = {'andradepsa@gmail.com', 'andradepsageral@gmail.com',
          'andradepsageral2@gmail.com', 'andradepsageral3@gmail.com',
          '10matematico10@gmail.com', 'a78247431@gmail.com',
          'revistazen10@gmail.com', 'ccbuirapuru@gmail.com'}
CTA_HOSTS = {'go.hotmart.com', 'www.udemy.com', 'udemy.com',
             'www.matematico10.com.br', 'matematico10.com.br'}
BNCC_AREA = {  # área BNCC -> matérias compatíveis (EM13)
    'CHS': {'História', 'Geografia', 'Sociologia', 'Filosofia', 'Conhecimentos Gerais'},
    'CNT': {'Química', 'Física', 'Biologia', 'Conhecimentos Gerais'},
    'MAT': {'Matemática'},
    'LGG': {'Português', 'Inglês', 'Literatura', 'Conhecimentos Gerais'},
    'LP': {'Português', 'Literatura'},
}
EF_COMPONENTE = {'MA': 'Matemática', 'LP': 'Português', 'LI': 'Inglês',
                 'CI': 'Biologia', 'HI': 'História', 'GE': 'Geografia'}


def _slug_materia(materia):
    s = unicodedata.normalize('NFD', str(materia)).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')


def _norm(texto):
    s = unicodedata.normalize('NFKD', str(texto).lower())
    s = ''.join(c for c in s if not unicodedata.combining(c))
    return re.sub(r'\s+', ' ', re.sub(r'[^a-z0-9 ]', ' ', s)).strip()


def coletar(inputs, tmp):
    """Coleta json/pasta/zip com segurança. -> (arquivos, problemas{arquivo:motivo})"""
    arquivos, problemas = [], {}
    for i in inputs:
        p = Path(i)
        if p.is_dir():
            arquivos += sorted(p.rglob('*.json'))
        elif p.suffix == '.zip':
            try:
                with zipfile.ZipFile(p) as z:
                    total = sum(info.file_size for info in z.infolist())
                    if total > 5_000_000:
                        problemas[p.name] = f'zip grande demais descompactado ({total} bytes)'
                        continue
                    destino = tmp / f'zip{len(arquivos)}'
                    destino.mkdir(parents=True, exist_ok=True)
                    for n in z.namelist():
                        if n.endswith('/'):
                            continue
                        if '..' in Path(n).parts or Path(n).is_absolute():
                            problemas[p.name] = f'zip com caminho perigoso: {n}'
                        elif n.lower().endswith('.zip'):
                            problemas[p.name] = f'zip dentro de zip: {n}'
                        elif not n.lower().endswith('.json'):
                            problemas[p.name] = f'arquivo não-JSON no zip: {n}'
                        else:
                            d = destino / Path(n).name
                            d.write_bytes(z.read(n))
                            arquivos.append(d)
            except zipfile.BadZipFile:
                problemas[p.name] = 'zip ilegível'
        elif p.suffix == '.json':
            arquivos.append(p)
    return arquivos, problemas


def embaralhar(d):
    """Corrige vício de gabarito: alternativas balanceadas, resposta preservada.

    Posições-alvo balanceadas (máx. 4/10 iguais), ordem determinística pelo
    slug. -> True se alguma questão mudou de posição."""
    questoes = [q for et in d.get('etapas', []) if isinstance(et, dict)
                for q in et.get('questoes', []) if isinstance(q, dict)
                and isinstance(q.get('opcoes'), list) and q.get('resposta') in q['opcoes']]
    if not questoes:
        return False
    rng = random.Random(hashlib.sha256(str(d.get('slug', '')).encode()).hexdigest())
    alvos = [i % 3 for i in range(len(questoes))]
    rng.shuffle(alvos)
    mudou = False
    for q, alvo in zip(questoes, alvos):
        ops = list(q['opcoes'])
        if ops.index(q['resposta']) == alvo and len(questoes) > 3:
            continue
        outras = [o for o in ops if o != q['resposta']]
        rng.shuffle(outras)
        novas = outras[:alvo] + [q['resposta']] + outras[alvo:]
        if novas != ops:
            q['opcoes'] = novas
            mudou = True
    return mudou


def conferir_completo(d, locs):
    """Verificações além do publicador. -> (erros, avisos) listas de motivos."""
    erros, avisos = [], []
    if not isinstance(d, dict):
        return ['JSON raiz deve ser objeto'], avisos
    slug, titulo = str(d.get('slug', '')), str(d.get('titulo', ''))
    descricao, materia = str(d.get('descricao', '')), str(d.get('materia', ''))
    if not (8 <= len(slug) <= 100):
        erros.append(f'slug tamanho fora de 8-100: {len(slug)}')
    if slug.startswith('trilha-'):
        erros.append('slug começa com trilha- (slug cru de trilha proibido)')
    if not (30 <= len(titulo) <= 115):
        erros.append(f'titulo tamanho fora de 30-115: {len(titulo)}')
    if 'ENEM' not in titulo:
        erros.append('titulo sem ENEM')
    if _norm(descricao) == _norm(titulo.replace('| Matemático 10', '')):
        erros.append('descricao igual ao titulo')
    if len(str(d.get('introducao', ''))) < 80:
        erros.append('introducao curta demais (<80 caracteres)')
    elif len(str(d.get('introducao', ''))) < 150:
        avisos.append('introducao curta (<150 caracteres)')
    ident = d.get('identificacao') if isinstance(d.get('identificacao'), dict) else {}
    if ident.get('email_equipe') and ident['email_equipe'] not in EQUIPE:
        erros.append(f"email_equipe fora da equipe: {ident['email_equipe']}")
    if len(str(ident.get('fonte', ''))) < 10:
        erros.append('identificacao.fonte curta demais (<10 caracteres)')
    for c in d.get('bncc', []) if isinstance(d.get('bncc'), list) else []:
        c = str(c)
        m = re.match(r'EM13([A-Z]{2,3})\d{2,3}$', c)
        if m:
            area = m.group(1)
            if area not in BNCC_AREA:
                erros.append(f'BNCC área inválida: {c}')
            elif materia not in BNCC_AREA[area] and materia != 'Informática':
                erros.append(f'BNCC {c} incompatível com matéria {materia}')
        else:
            m2 = re.match(r'EF(\d{2})([A-Z]{2})\d{2}$', c)
            if m2 and not (1 <= int(m2.group(1)) <= 9):
                erros.append(f'BNCC ano EF inválido: {c}')
    cta = d.get('cta') if isinstance(d.get('cta'), dict) else {}
    host = urlparse(str(cta.get('url', ''))).netloc
    if host and host not in CTA_HOSTS:
        erros.append(f'cta.url domínio não reconhecido: {host}')
    if len(str(cta.get('texto', ''))) < 5:
        erros.append('cta.texto curto demais')
    # CTA pela matéria da página (Paulo, 2026-12-19): nunca outra disciplina
    for m in ("Matemática", "Português", "Inglês", "Química", "Física",
              "História", "Geografia", "Biologia", "Filosofia", "Sociologia",
              "Literatura", "Conhecimentos Gerais", "Informática"):
        if m != materia and re.search(rf'\b{re.escape(m)}\b',
                                      str(cta.get('texto', '')), re.I):
            erros.append(f'cta.texto cita {m}, mas a matéria da página é {materia}')
    # Rota 10 é SÓ Matemática (Paulo, 2026-12-19)
    if materia == 'Matemática':
        if not re.search(r'\bMatemática\b', str(cta.get('texto', '')), re.I):
            erros.append('cta.texto de Matemática deve citar Matemática (Rota 10 é só Matemática)')
    elif 'rota 10' in str(cta.get('texto', '')).lower() or host == 'go.hotmart.com':
        avisos.append('cta Rota 10/Hotmart fora de Matemática: gerador descarta e põe índice da matéria')
    for t in d.get('trilhas', []) if isinstance(d.get('trilhas'), list) else []:
        if not isinstance(t, dict):
            continue
        u = str(t.get('url', '')).rstrip('/')
        if u and u not in locs and u + '/' not in locs:
            erros.append(f"trilhas.url não existe no sitemap (link quebrado): {t.get('url')}")
    indice = f"https://www.matematico10.com.br/projetos/B/trilhas-{_slug_materia(materia)}"
    if materia and indice not in locs:
        erros.append(f'índice da matéria não existe no sitemap: {indice}')
    # repetição dentro da página + conteúdo mínimo
    qs = [q for et in d.get('etapas', []) if isinstance(et, dict)
          for q in et.get('questoes', []) if isinstance(q, dict)]
    textos_q = [_norm(q.get('q', '')) for q in qs]
    if len(textos_q) != len(set(textos_q)):
        erros.append('questão repetida dentro da página')
    tit_etapas = [_norm(et.get('titulo', '')) for et in d.get('etapas', [])
                  if isinstance(et, dict)]
    if len(tit_etapas) != len(set(tit_etapas)):
        erros.append('título de etapa repetido')
    tit_ex = [_norm(e.get('titulo', '')) for e in d.get('exemplos', [])
              if isinstance(e, dict)]
    if len(tit_ex) != len(set(tit_ex)):
        erros.append('exemplo repetido (mesmo título)')
    for i, et in enumerate(d.get('etapas', []), 1):
        if not isinstance(et, dict):
            continue
        if len(str(et.get('texto', ''))) < 60:
            erros.append(f'etapas[{i}].texto curto demais (<60 caracteres)')
        elif len(str(et.get('texto', ''))) < 150:
            avisos.append(f'etapas[{i}].texto raso (<150 caracteres)')
    for q in qs:
        if len(str(q.get('porque', ''))) < 5:
            erros.append('porque curto demais (<5 caracteres)')
            break
    if qs and min(len(str(q.get('porque', ''))) for q in qs) < 25:
        avisos.append('porque curto em alguma questão (<25 caracteres)')
    if qs:
        mais_longa = sum(1 for q in qs if isinstance(q.get('opcoes'), list)
                         and len(str(q.get('resposta', '')))
                         == max(len(str(o)) for o in q['opcoes']))
        if mais_longa >= 8:
            avisos.append(f'resposta é a alternativa mais longa em {mais_longa}/10 (vício)')
    if isinstance(d.get('erros_comuns'), list) and len(d['erros_comuns']) < 3:
        avisos.append('erros_comuns com menos de 3 itens')
    bruto = json.dumps(d, ensure_ascii=False)
    if re.search(r'Ã[©£§ªº]|â€|�', bruto):
        erros.append('texto com mojibake (acentuação quebrada)')
    if re.search(r'<\s*(script|iframe|img|a)\b', bruto, re.I):
        erros.append('HTML cru dentro do JSON (script/iframe/img/link)')
    return erros, avisos


def conferir_html_extra(h, d, locs):
    """HTML gerado: além do conferir_html do gerador. -> lista de erros."""
    erros = []
    slug = str(d.get('slug', ''))
    checks = {
        'lang pt-BR': '<html lang="pt-BR">' in h,
        'viewport': 'name="viewport"' in h,
        'meta description': f'name="description" content="{html_mod.escape(str(d.get("descricao", "")))}"' in h,
        'og:title/description/type': all(x in h for x in
                                         ['og:title', 'og:description', 'og:type']),
        'chave progresso com slug': f'central-{slug}-v1' in h,
        'sem undefined/None': not re.search(r'\b(undefined|None|\[object Object\])\b', h),
        'sem mojibake': not re.search(r'Ã[©£§ªº]|â€|�', h),
        'sem script injetado': '&lt;script' not in h.lower(),
        'tamanho são (5-200KB)': 5_000 <= len(h.encode()) <= 200_000,
    }
    for nome, ok in checks.items():
        if not ok:
            erros.append(f'HTML pré-teste reprovado: {nome}')
    base_url = f'https://www.matematico10.com.br/projetos/B/{slug}'
    for href in re.findall(r'href="([^"]*)"', h):
        if not href:
            erros.append('HTML com href vazio')
            continue
        if href.startswith(('#', 'mailto:')):
            continue
        alvo = urljoin(base_url, href).split('#')[0].split('?')[0].rstrip('/')
        if 'matematico10.com.br' not in alvo:
            continue  # CTA externo já conferido
        if alvo.endswith(('/assets/k10.css',)) or alvo in (
                'https://www.matematico10.com.br',
                'https://www.matematico10.com.br/projetos/B',
                'https://www.matematico10.com.br/projetos/B/trilhas',
                'https://www.matematico10.com.br/projetos/B/organograma',
                'https://www.matematico10.com.br/V%C3%ADdeosK10',
                f'https://www.matematico10.com.br/projetos/B/{slug}'):  # canonical, entra no sitemap ao publicar
            continue
        if alvo not in locs and alvo + '/' not in locs:
            erros.append(f'HTML link interno quebrado: {href} -> {alvo}')
    return erros


def _hash_conteudo(d):
    base = ' '.join(_norm(et.get('texto', '')) + ' ' +
                    ' '.join(_norm(q.get('q', '')) for q in et.get('questoes', [])
                             if isinstance(q, dict))
                    for et in d.get('etapas', []) if isinstance(et, dict))
    return hashlib.sha256(base.encode()).hexdigest()


def testar(inputs, sitemap, aguardando):
    """Pré-teste completo. Aprovado -> aguardando; barrado -> motivo. Não publica."""
    aguardando = Path(aguardando)
    aguardando.mkdir(parents=True, exist_ok=True)
    sitemap_xml = Path(sitemap).read_text(encoding='utf-8')
    locs = {u.rstrip('/') for u in re.findall(r'<loc>([^<]+)</loc>', sitemap_xml)}
    locs |= {u + '/' for u in list(locs)}
    # conteúdo/descrição de quem já aguarda: duplicado contra eles barra
    hashes_vistos, desc_vistas = {}, {}
    for p in sorted(aguardando.glob('*.json')):
        try:
            d0 = json.loads(p.read_text(encoding='utf-8'))
            hashes_vistos[_hash_conteudo(d0)] = p.name
            desc_vistas[_norm(d0.get('descricao', ''))] = p.name
        except Exception:
            pass
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        arquivos, problemas = coletar(inputs, tmp)
        barrados = [{'arquivo': n, 'motivo': m} for n, m in problemas.items()]
        if not arquivos:
            return {'aprovados': [], 'barrados': barrados, 'avisos': [],
                    'aguardando': str(aguardando)}
        # 1) conferência completa + embaralhar gabarito, arquivo a arquivo
        preparados, extras, avisos_todos, corrigidos = [], {}, [], []
        por_slug = {}
        for idx, f in enumerate(arquivos):
            nome = f.name
            if f.stat().st_size > 200_000:
                extras.setdefault(nome, []).append('arquivo JSON grande demais (>200KB)')
                continue
            try:
                d = json.loads(f.read_bytes())
            except Exception as e:
                extras.setdefault(nome, []).append(f'JSON ilegível: {e}')
                continue
            erros, avisos = conferir_completo(d, locs)
            h = _hash_conteudo(d)
            if h in hashes_vistos and hashes_vistos[h] != nome:
                erros.append(f'conteúdo duplicado de {hashes_vistos[h]}')
            else:
                hashes_vistos[h] = nome
            nd = _norm(d.get('descricao', ''))
            if nd and nd in desc_vistas and desc_vistas[nd] != nome:
                erros.append(f'descricao duplicada de {desc_vistas[nd]}')
            elif nd:
                desc_vistas[nd] = nome
            if erros:
                extras.setdefault(nome, []).extend(erros)
            avisos_todos += [{'arquivo': nome, 'aviso': a} for a in avisos]
            if embaralhar(d):
                corrigidos.append(nome)
            destino = tmp / 'pre' / f'{idx}-{nome}'
            destino.parent.mkdir(exist_ok=True)
            destino.write_text(json.dumps(d, ensure_ascii=False), encoding='utf-8')
            preparados.append((nome, destino, d))
            slug = str(d.get('slug', ''))
            if slug and slug not in por_slug:
                por_slug[slug] = (nome, destino, d)
        # 2) mesmo teste da postagem, em seco
        out = tmp / 'publish'
        r = subprocess.run(
            [sys.executable, str(BASE / 'publicar_lote.py'),
             '--sitemap', str(sitemap), '--out', str(out),
             *[str(p) for _, p, _ in preparados]],
            capture_output=True, text=True)
        if r.returncode != 0:
            raise RuntimeError(f'publicar_lote falhou no pré-teste: '
                               f'{(r.stdout + r.stderr)[-500:]}')
        rel = json.loads(Path(str(out) + '.relatorio.json').read_text(encoding='utf-8'))
        nome_por_preparado = {p.name: nome for nome, p, _ in preparados}
        motivos = {}
        for nome, errs in extras.items():
            motivos.setdefault(nome, []).extend(errs)
        for b in rel.get('reprovados_ou_duplicados', []):
            nome = nome_por_preparado.get(b['arquivo'], b['arquivo'])
            motivos.setdefault(nome, []).append(b['motivo'])
        # 3) HTML gerado + sitemap simulado, só dos aprovados no lote
        sitemap_sim = (out / 'sitemap.xml').read_text(encoding='utf-8')
        try:
            ET.fromstring(sitemap_sim)
            xml_ok = True
        except ET.ParseError:
            xml_ok = False
        aprovados = []
        for ap in rel.get('aprovados', []):
            nome, origem, d = por_slug[ap['slug']]
            erros_html = []
            pagina = out / 'projetos' / 'B' / f"{ap['slug']}.html"
            if pagina.exists():
                erros_html += conferir_html_extra(
                    pagina.read_text(encoding='utf-8'), d, locs)
            else:
                erros_html.append('HTML não gerado no pré-teste')
            if not xml_ok:
                erros_html.append('sitemap simulado com XML inválido')
            if sitemap_sim.count(f"/projetos/B/{ap['slug']}</loc>") != 1:
                erros_html.append('slug não entrou exatamente 1x no sitemap simulado')
            # posição do gabarito depois de embaralhar
            pos = Counter(q['opcoes'].index(q['resposta'])
                          for et in d.get('etapas', []) for q in et.get('questoes', [])
                          if isinstance(q, dict) and q.get('resposta') in q.get('opcoes', []))
            if pos and max(pos.values()) > 4:
                erros_html.append(f'vício de gabarito: {max(pos.values())}/10 na mesma posição')
            if erros_html or nome in motivos:
                motivos.setdefault(nome, []).extend(erros_html)
                continue
            destino = aguardando / f"{ap['slug']}.json"
            shutil.copy2(origem, destino)
            aprovados.append({**ap, 'aguardando': str(destino),
                              'embaralhado': nome in corrigidos})
        barrados += [{'arquivo': n, 'motivo': ' | '.join(dict.fromkeys(ms))}
                     for n, ms in motivos.items()]
    return {'aprovados': aprovados, 'barrados': barrados, 'avisos': avisos_todos,
            'corrigidos_embaralhados': corrigidos,
            'aguardando': str(aguardando), 'sitemap_antes': rel.get('sitemap_antes')}


def autoteste():
    """Bateria sem rede: completo barra o que o publicador deixaria passar."""
    exemplo = json.loads((BASE / 'exemplos' / 'probabilidade.json').read_text(encoding='utf-8'))
    casos = []

    def caso(nome, ok, detalhe=''):
        casos.append((nome, bool(ok), detalhe))

    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        sitemap = tmp / 'sitemap.xml'
        sitemap.write_text(
            '<?xml version="1.0"?><urlset>'
            '<url><loc>https://www.matematico10.com.br/projetos/B/probabilidade-no-enem</loc></url>'
            '<url><loc>https://www.matematico10.com.br/projetos/B/trilhas-matematica</loc></url>'
            '<url><loc>https://www.matematico10.com.br/projetos/B/</loc></url>'
            '</urlset>', encoding='utf-8')
        aguardando = tmp / 'aguardando'

        def gravar(nome, **mud):
            d = json.loads(json.dumps(exemplo))
            d.update(mud)
            p = tmp / nome
            p.write_text(json.dumps(d, ensure_ascii=False), encoding='utf-8')
            return p

        bom = gravar('bom.json', slug='tema-novo-pre-teste-no-enem',
                     titulo='Tema Novo Pré-Teste no ENEM: passo a passo | Matemático 10')
        repetido = gravar('repetido.json')
        ruim = gravar('ruim.json', slug='filosofia-antiga-grega-no-enem',
                      titulo='Filosofia Antiga Grega no ENEM: passo a passo | Matemático 10',
                      descricao='curta')
        rel = testar([bom, repetido, ruim], sitemap, aguardando)
        caso('bom aprova e aguarda relógio',
             [a['slug'] for a in rel['aprovados']] == ['tema-novo-pre-teste-no-enem']
             and (aguardando / 'tema-novo-pre-teste-no-enem.json').exists())
        motivos = {b['arquivo']: b['motivo'] for b in rel['barrados']}
        caso('tema repetido barra com motivo', 'repetido.json' in motivos)
        caso('schema ruim barra com motivo', 'descricao' in motivos.get('ruim.json', ''))
        caso('barrado não entra no aguardando',
             not (aguardando / 'probabilidade-no-enem.json').exists())
        # vício de gabarito: resposta sempre 1ª -> corrigido embaralhando
        d_ag = json.loads((aguardando / 'tema-novo-pre-teste-no-enem.json').read_text())
        pos = Counter(q['opcoes'].index(q['resposta'])
                      for et in d_ag['etapas'] for q in et['questoes'])
        caso('gabarito embaralhado balanceado (máx 4/10 mesma posição)',
             max(pos.values()) <= 4 and len(pos) == 3, str(dict(pos)))
        # mais completo que o publicador: cada um destes passaria no lote
        extra_casos = [
            ('link trilha quebrado barra',
             {'trilhas': [{'titulo': 'Trilha Inexistente Qualquer',
                           'url': 'https://www.matematico10.com.br/projetos/B/nao-existe-isso'}]}),
            ('BNCC incompatível com matéria barra', {'bncc': ['EM13CHS101']}),
            ('BNCC área inválida barra', {'bncc': ['EM13XXX101']}),
            ('e-mail fora da equipe barra',
             {'identificacao': {**exemplo['identificacao'], 'email_equipe': 'estranho@exemplo.com'}}),
            ('CTA domínio estranho barra',
             {'cta': {'texto': 'Comprar agora mesmo',
                      'url': 'https://site-estranho.example/x?utm_source=a&utm_medium=b&utm_campaign=c'}}),
            ('título sem ENEM barra',
             {'titulo': 'Tema Novo Pré-Teste: passo a passo completo | Matemático 10'}),
            ('HTML cru no JSON barra', {'introducao': exemplo['introducao'] + ' <script>alert(1)</script>'}),
            ('mojibake barra', {'introducao': exemplo['introducao'] + ' atenÃ§Ã£o'}),
        ]
        for i, (nome_caso, mud) in enumerate(extra_casos):
            slug_i = f'tema-extra-{i}-pre-teste-no-enem'
            f = gravar(f'extra{i}.json', **{'slug': slug_i,
                       'titulo': f'Tema Extra {i} Pré-Teste no ENEM: passo a passo | Matemático 10',
                       **mud})
            r_i = testar([f], sitemap, aguardando)
            caso(nome_caso, len(r_i['aprovados']) == 0 and len(r_i['barrados']) >= 1,
                 r_i['barrados'][0]['motivo'][:90] if r_i['barrados'] else 'aprovou!')
        # conteúdo duplicado com slug diferente barra
        dup_cont = gravar('dupconteudo.json', slug='outro-slug-mesmo-conteudo-no-enem',
                          titulo='Outro Slug Mesmo Conteúdo no ENEM: passo a passo | Matemático 10',
                          descricao='Descricao diferente para o mesmo conteudo repetido no ENEM, '
                                    'com texto suficiente para passar no tamanho do SEO.')
        r_dup = testar([dup_cont], sitemap, aguardando)
        caso('conteúdo duplicado (slug diferente) barra',
             any('conteúdo duplicado' in b['motivo'] for b in r_dup['barrados']))
        # zip: bom + duplicado; zip com não-JSON barra
        bom2 = gravar('bom2.json', slug='outro-tema-pre-teste-no-enem',
                      titulo='Outro Tema Pré-Teste no ENEM: passo a passo | Matemático 10',
                      descricao='Outro tema de pre-teste para o ENEM, com descricao propria '
                                'e tamanho suficiente para o SEO da pagina gerada.')
        # conteúdo diferente do bom para não cair no duplicado
        d2 = json.loads(bom2.read_text())
        for et in d2['etapas']:
            et['texto'] += ' Exemplo adicional próprio deste tema.'
        bom2.write_text(json.dumps(d2, ensure_ascii=False), encoding='utf-8')
        pacote = tmp / 'pacote.zip'
        with zipfile.ZipFile(pacote, 'w') as z:
            z.write(bom2, 'bom2.json'); z.write(bom2, 'copia.json')
        rel2 = testar([pacote], sitemap, aguardando)
        caso('zip: 1 aprova, duplicado barra',
             len(rel2['aprovados']) == 1 and len(rel2['barrados']) == 1)
        pacote_ruim = tmp / 'pacote-ruim.zip'
        with zipfile.ZipFile(pacote_ruim, 'w') as z:
            z.writestr('leia.txt', 'oi'); z.writestr('../fora.json', '{}')
        rel3 = testar([pacote_ruim], sitemap, aguardando)
        caso('zip com não-JSON/caminho perigoso barra', len(rel3['barrados']) >= 1)
        caso('pré-teste não publica (sem HTML no aguardando)',
             not list(aguardando.glob('*.html')))
    falhas = [c for c in casos if not c[1]]
    for nome, ok, det in casos:
        print(('OK  ' if ok else 'FALHA'), nome, ('-> ' + det) if det else '')
    print(f"AUTOTESTE {len(casos) - len(falhas)}/{len(casos)}")
    return 1 if falhas else 0


def main(argv):
    if '--autoteste' in argv:
        return autoteste()
    a = argparse.ArgumentParser()
    a.add_argument('--sitemap', required=True)
    a.add_argument('--aguardando', default=str(AGUARDANDO_PADRAO))
    a.add_argument('inputs', nargs='+')
    x = a.parse_args(argv)
    rel = testar(x.inputs, x.sitemap, x.aguardando)
    RELATORIO.write_text(json.dumps(rel, ensure_ascii=False, indent=1), encoding='utf-8')
    print(f"PRETESTE COMPLETO: {len(rel['aprovados'])} aprovados aguardando relógio, "
          f"{len(rel['barrados'])} barrados, {len(rel['avisos'])} avisos")
    for ap in rel['aprovados']:
        print('AGUARDANDO', ap['slug'], '(gabarito embaralhado)' if ap.get('embaralhado') else '')
    for b in rel['barrados']:
        print('BARRADO', b['arquivo'], b['motivo'])
    for av in rel['avisos']:
        print('AVISO', av['arquivo'], av['aviso'])
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
