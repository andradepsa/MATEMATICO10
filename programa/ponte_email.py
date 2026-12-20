#!/usr/bin/env python3
"""Ponte e-mail -> pré-teste -> aguardando relógio -> publicação (sem IA).

Ordem de Paulo (2026-12-19 21:14): programa de teste ANTES do publicador,
fazendo o mesmo teste que o programa de postagem faz, sem atrapalhar o que
já está feito — teste antes E depois.

Fluxo:
1. Chegou anexo .zip/.json da equipe no Gmail: baixa e roda o PRÉ-TESTE
   (pre_teste.py = publicar_lote.py em seco: schema/padrão/SEO + tema
   semelhante/duplicado contra sitemap ao vivo + aprovados já aguardando).
   Roda na hora, mesmo com postagem pausada ou relógio segurado.
2. BARRADO no pré-teste: volta o motivo exato por e-mail (reply na mesma
   conversa) para a IA dona corrigir/substituir. Não entra na fila.
3. APROVADO no pré-teste: JSON fica em aguardando-relogio/ esperando o
   relógio (12min entre postagens juntando lote máximo + limite GitHub
   Pages 10/h, segura em 8) e a pausa, se houver.
4. Liberou o relógio (e sem pausa): publicador (automatico.py) RETESTA
   tudo (teste depois também), gera aprovados em ponte-teste/ e quem
   chama faz 1 push do lote + confere ao vivo. Zip nunca vai ao GitHub.

Saída: NADA (sem novidade) · PAUSADO/SEGURADO (fila aguardando, com
resumo do pré-teste se chegou algo) · NOVO + PUBLICAR <url> por página.
Estado em ponte-estado.json: pretestados (não retesta nem responde 2x),
processados (já publicados), resultados do pré-teste por mensagem."""
import fcntl, json, shutil, subprocess, sys
from pathlib import Path

BASE = Path(__file__).resolve().parent
ESTADO = BASE / 'ponte-estado.json'
REPO = BASE / 'ponte-teste'
AGUARDANDO = BASE / 'aguardando-relogio'
ENTRADA_PRE = BASE / 'pre-teste-entrada'
GMAIL = '/opt/hatch/bin/hatch_gws_cli'
EQUIPE = {'andradepsageral@gmail.com', 'andradepsageral3@gmail.com',
          '10matematico10@gmail.com', 'ccbuirapuru@gmail.com', 'a78247431@gmail.com'}
sys.path.insert(0, str(BASE))


def run(*args):
    r = subprocess.run(args, capture_output=True, text=True)
    if r.returncode != 0:
        print('PONTE ERRO', ' '.join(args), r.stderr[-500:], file=sys.stderr)
        sys.exit(r.returncode)
    return r.stdout


def gravar_estado(estado):
    ESTADO.write_text(json.dumps(estado, ensure_ascii=False, indent=1))


def sitemap_aumentado(destino):
    """Sitemap ao vivo + slugs já aprovados aguardando relógio (para o
    pré-teste barrar duplicado/semelhante contra quem ainda não publicou)."""
    run('curl', '-fsSL', '-A', 'Mozilla/5.0', '-o', str(destino),
        'https://www.matematico10.com.br/sitemap.xml')
    aguardando = sorted(AGUARDANDO.glob('*.json')) if AGUARDANDO.exists() else []
    if aguardando:
        xml = destino.read_text(encoding='utf-8')
        novos = ''.join(
            f'<url><loc>https://www.matematico10.com.br/projetos/B/{p.stem}</loc></url>\n'
            for p in aguardando)
        destino.write_text(xml.replace('</urlset>', novos + '</urlset>'), encoding='utf-8')
    return destino


def responder_barrados(estado):
    """Barrado volta motivo: reply à IA dona, 1x por mensagem (retenta se falhar)."""
    for mid, res in estado.get('preteste_resultados', {}).items():
        if res.get('respondido') or not res.get('barrados'):
            continue
        linhas = [f"Pré-teste (mesmo teste da postagem, antes do publicador): "
                  f"{len(res['aprovados'])} aprovado(s) aguardando o relógio de "
                  f"12min para publicar junto no lote; "
                  f"{len(res['barrados'])} barrado(s), motivo exato:"]
        linhas += [f"- {b['arquivo']}: {b['motivo']}" for b in res['barrados']]
        if res.get('avisos'):
            linhas.append('Avisos de qualidade (não barram):')
            linhas += [f"- {a['arquivo']}: {a['aviso']}" for a in res['avisos']]
        linhas.append('Corrigir/substituir só os barrados (tema repetido/semelhante '
                      'não corrige: trocar o tema) e reenviar. '
                      '[andradepsageral2@gmail.com]')
        r = subprocess.run([GMAIL, 'gmail', '+reply', '--message-id', mid,
                            '--body', '\n'.join(linhas)],
                           capture_output=True, text=True)
        if r.returncode == 0:
            res['respondido'] = True
            gravar_estado(estado)
            print('BARRADO-RESPONDIDO', mid, res.get('de', ''))
        else:
            print('PONTE: reply de barrado falhou, retenta no próximo ciclo',
                  r.stderr[-300:], file=sys.stderr)


def pretestar_novas(msgs, estado):
    """Baixa anexos novos e pré-testa mensagem a mensagem. -> resumo linhas."""
    import pre_teste
    resumo = []
    for m in msgs:
        pasta = ENTRADA_PRE / m['id']
        if pasta.exists():
            shutil.rmtree(pasta)
        pasta.mkdir(parents=True)
        detalhe = json.loads(run(GMAIL, 'gmail', '+read', '--id', m['id'], '--format', 'json'))
        msg0 = detalhe['messages'][0] if 'messages' in detalhe else detalhe
        refs = [a['download_reference'] for a in msg0.get('attachments', [])
                if a['filename'].lower().endswith(('.zip', '.json'))]
        for i in range(0, len(refs), 20):  # gmail aceita no max. 20 refs/chamada
            run(GMAIL, 'gmail', '+save-attachment', '--dir', str(pasta),
                *[x for r in refs[i:i + 20] for x in ('--ref', r)])
        arquivos = sorted([*pasta.glob('*.zip'), *pasta.glob('*.json')])
        # sitemap aumentado a cada mensagem: aprovado da anterior já conta
        sitemap = sitemap_aumentado(BASE / 'pre-teste-sitemap.xml')
        rel = pre_teste.testar(arquivos, sitemap, AGUARDANDO)
        estado.setdefault('preteste_resultados', {})[m['id']] = {
            'de': m['from'], 'assunto': m.get('subject', ''),
            'aprovados': [a['slug'] for a in rel['aprovados']],
            'barrados': rel['barrados'], 'avisos': rel.get('avisos', []),
            'respondido': not rel['barrados']}
        estado['pretestados'] = sorted(set(estado.get('pretestados', [])) | {m['id']})
        gravar_estado(estado)
        shutil.rmtree(pasta, ignore_errors=True)
        resumo.append(f"PRETESTE {m['from']}: {len(rel['aprovados'])} aprovados "
                      f"aguardando relógio, {len(rel['barrados'])} barrados")
        resumo += [f"AGUARDANDO {a['slug']}" for a in rel['aprovados']]
        resumo += [f"BARRADO {b['arquivo']} {b['motivo']}" for b in rel['barrados']]
        resumo += [f"AVISO {a['arquivo']} {a['aviso']}" for a in rel.get('avisos', [])]
    return resumo


def publicar_lote_aguardando(estado):
    """Relógio liberado: publicador retesta o lote aguardando e gera páginas."""
    lote = sorted(AGUARDANDO.glob('*.json'))
    if REPO.exists():
        shutil.rmtree(REPO)
    (REPO / 'entrada-json').mkdir(parents=True)
    (REPO / 'programa').mkdir()
    (REPO / 'projetos' / 'B').mkdir(parents=True)
    for f in ('automatico.py', 'publicar_lote.py', 'gerar_pagina.py',
              'verificador_tema.py', 'cronometro_github.py', 'pre_teste.py'):
        shutil.copy2(BASE / f, REPO / 'programa' / f)
    run('curl', '-fsSL', '-A', 'Mozilla/5.0', '-o', str(REPO / 'sitemap.xml'),
        'https://www.matematico10.com.br/sitemap.xml')
    for f in lote:
        shutil.copy2(f, REPO / 'entrada-json' / f.name)
    r = subprocess.run([sys.executable, str(REPO / 'programa' / 'automatico.py'),
                        '--repo', str(REPO)], capture_output=True, text=True)
    print(r.stdout, end='')
    print(r.stderr, end='', file=sys.stderr)
    if r.returncode != 0:
        print('PONTE: automatico falhou, lote continua aguardando')
        return r.returncode
    rel = json.loads((REPO / 'entrada-json' / 'ultimo-relatorio.json').read_text())
    rel['mensagens'] = [{'id': mid, 'de': res.get('de', ''), 'assunto': res.get('assunto', '')}
                        for mid, res in estado.get('preteste_resultados', {}).items()]
    (BASE / 'ponte-ultimo.json').write_text(json.dumps(rel, ensure_ascii=False, indent=1))
    # lote saiu do aguardando (publicado ou barrado no reteste, motivo no relatório)
    for f in lote:
        f.unlink(missing_ok=True)
    estado['processados'] = sorted(set(estado.get('processados', []))
                                    | set(estado.get('pretestados', [])))
    gravar_estado(estado)
    print('NOVO', len(lote), 'arquivos do lote,', len(rel.get('aprovados', [])),
          'aprovados,', len(rel.get('reprovados_ou_duplicados', [])), 'barrados')
    for ap in rel.get('aprovados', []):
        print('PUBLICAR', ap['url'])
    return 0


def main():
    estado = json.loads(ESTADO.read_text()) if ESTADO.exists() else {'processados': []}
    conhecidos = set(estado.get('processados', [])) | set(estado.get('pretestados', []))
    # Gmail no limite não pode travar a publicação do lote já aguardando
    r = subprocess.run([GMAIL, 'gmail', '+triage', '--query',
                        'has:attachment (filename:zip OR filename:json) after:2026/12/19',
                        '--max', '50', '--format', 'json'],
                       capture_output=True, text=True)
    if r.returncode != 0:
        print('PONTE AVISO: Gmail indisponível nesta rodada, segue com a fila aguardando')
        out = '{"messages": []}'
    else:
        out = r.stdout
    msgs = [m for m in json.loads(out)['messages']
            if m['id'] not in conhecidos
            and m['from'].split('<')[-1].strip('> ') in EQUIPE]
    # 1) pré-teste na chegada, mesmo pausado/segurado; barrado volta motivo
    resumo = pretestar_novas(msgs, estado) if msgs else []
    responder_barrados(estado)
    aguardando = sorted(AGUARDANDO.glob('*.json')) if AGUARDANDO.exists() else []
    # 2) publicação só sem pausa e com relógio liberado; aprovado espera
    pausa = BASE / 'PAUSADO-POSTAGEM.txt'
    if pausa.exists():
        print('PAUSADO', pausa.read_text().strip().splitlines()[0])
        for linha in resumo:
            print(linha)
        if aguardando:
            print('AGUARDANDO-RELOGIO', len(aguardando), 'aprovados no pré-teste')
        return 0
    if not aguardando:
        for linha in resumo:
            print(linha)
        if not resumo:
            print('NADA')
        return 0
    import cronometro_github
    cro = cronometro_github.status()
    print(cronometro_github._fmt(cro))
    for linha in resumo:
        print(linha)
    if cro['estado'] != 'LIBERADO':
        print('SEGURADO', len(aguardando),
              'aprovados no pré-teste aguardando relógio (12min/limite), juntando lote máximo')
        return 0
    return publicar_lote_aguardando(estado)


if __name__ == '__main__':
    # trava: hook (30s) + cron de seguranca nunca rodam juntos nem apagam a fila
    # um do outro; quem chega depois espera a vez e drena o que tiver chegado.
    _lock = open(BASE / 'ponte.lock', 'w')
    fcntl.flock(_lock, fcntl.LOCK_EX)
    sys.exit(main())
