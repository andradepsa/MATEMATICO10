#!/usr/bin/env python3
"""Refaz os HTMLs gêmeos de O Eterno Aprendiz a partir do LaTeX.

Uso:
    python3 scripts/parse_latex.py O_Eterno_Aprendiz-V110.tex --out-dir .

Gera, no formato registrado no cabeçalho do LaTeX:
  - NAIPES.html
      NAIPE_DATA.chapters[] = {ch_idx, part_idx, verse_count,
                               naipe_counts{spade, club, heart, diamond}}
      NAIPE_DATA.parts[]    = nomes das 10 partes
      Capítulos 1-60 + apêndice 61 (61 cap., sem o Prólogo cap. 0).
  - REFERENCIAS_CRUZADAS.html
      CD[k] = {num, title, part, verse_count}   (capítulos 0-61)
      ED    = [{src, tgt, count}, ...]          (arestas capítulo×capítulo;
                                                 auto-ref do mesmo capítulo
                                                 NÃO entra em ED)
      PN = nomes das partes, PC = cores das partes, CP = capítulo -> parte.

O LaTeX é a fonte da verdade. Nenhum dado é digitado à mão aqui:
versículos, naipes, destinos \\crref, capítulos e partes são extraídos
do .tex. Páginas autossuficientes (sem CDN), para link perene.
"""
import argparse
import html
import collections
import json
import math
import pathlib
import re
import sys

NAIPE = {"♠": "spade", "♣": "club", "♥": "heart", "♦": "diamond"}
# Cores registradas nos metadados NAIPES-Cores do LaTeX.
NAIPE_CORES = {"heart": "#e05a7a", "club": "#3a8fd4",
               "diamond": "#f0a030", "spade": "#4dbe8a"}
PARTE_CORES = ["#b8860b", "#3a8fd4", "#e05a7a", "#4dbe8a", "#8e6cc8",
               "#d46a3a", "#2aa198", "#c0392b", "#7a8a2a", "#555f6e"]


def parse(tex_path):
    text = pathlib.Path(tex_path).read_text(encoding="utf-8", errors="replace")
    body = "\n".join(l for l in text.splitlines()
                     if not l.lstrip().startswith("%"))

    parts, titles, part_of = [], {}, {}
    part_idx, chapter_num = -1, 0
    # Cap. 0 = Prólogo (versículos v:0:* no Prefácio/Introdução);
    # caps. 1-60 = \chapter numerados; cap. 61 = apêndice.
    titles[0], part_of[0] = "Prólogo", -1
    for m in re.finditer(r"\\part\{([^}]*)\}|\\chapter\{([^}]*)\}", body):
        if m.group(1) is not None:
            parts.append(m.group(1).strip())
            part_idx += 1
        else:
            chapter_num += 1
            titles[chapter_num] = m.group(2).strip()
            part_of[chapter_num] = part_idx
    if chapter_num != 60 or len(parts) != 10:
        sys.exit(f"estrutura inesperada: {chapter_num} capítulos numerados, "
                 f"{len(parts)} partes (esperado 60 e 10)")
    titles[61] = "A Biblioteca do Interior: Leituras para o Aprendiz de si Mesmo"
    part_of[61] = 9

    verses = {}          # "cap.vers" -> naipe
    verse_count = collections.Counter()
    naipe_counts = {c: collections.Counter() for c in range(62)}
    for m in re.finditer(
            r"\\label\{v:(\d+):(\d+)\}%?\s*\\versnum\{([^}]*)\}", body):
        cap, vers, naipe = int(m.group(1)), int(m.group(2)), m.group(3).strip()
        if naipe not in NAIPE:
            sys.exit(f"naipe desconhecido em {cap}.{vers}: {naipe!r}")
        key = f"{cap}.{vers}"
        if key in verses:
            sys.exit(f"versículo duplicado: {key}")
        verses[key] = NAIPE[naipe]
        verse_count[cap] += 1
        naipe_counts[cap][NAIPE[naipe]] += 1

    edges, total, auto = collections.Counter(), 0, 0
    cur = None
    for m in re.finditer(r"\\label\{v:(\d+):(\d+)\}|\\crref\{([^}]*)\}", body):
        if m.group(3) is None:
            cur = f"{m.group(1)}.{m.group(2)}"
            continue
        targets = [t.strip() for t in m.group(3).split(";") if t.strip()]
        if len(targets) != len(set(targets)):
            sys.exit(f"destino duplicado no crref de {cur}")
        for t in targets:
            total += 1
            if t not in verses:
                sys.exit(f"destino inexistente: {cur} -> {t}")
            if t == cur:
                sys.exit(f"auto-referência circular: {cur}")
            src, tgt = int(cur.split(".")[0]), int(t.split(".")[0])
            if src == tgt:
                auto += 1          # auto-ref: só metadata, fora de ED
            else:
                edges[(src, tgt)] += 1

    naipe_data = {
        "parts": parts,
        "chapters": [
            {"ch_idx": cap - 1, "part_idx": part_of[cap],
             "verse_count": verse_count[cap],
             "naipe_counts": {k: naipe_counts[cap][k]
                              for k in ("spade", "club", "heart", "diamond")}}
            for cap in range(1, 62)],
    }
    cd = {str(cap): {"num": cap, "title": titles[cap],
                     "part": parts[part_of[cap]] if part_of[cap] >= 0 else "Prólogo",
                     "verse_count": verse_count[cap]}
          for cap in range(62)}
    ed = [{"src": s, "tgt": t, "count": c}
          for (s, t), c in sorted(edges.items())]
    cp = {str(cap): part_of[cap] for cap in range(62)}
    stats = {"versiculos": len(verses), "destinos": total, "auto_refs": auto,
             "arestas": len(ed), "soma_arestas": sum(edges.values())}
    # Sequência dos versículos caps. 1-61 na ordem do livro (ordem de
    # aparição no LaTeX, sem o Prólogo cap. 0): um símbolo por versículo
    # sobre a circunferência em NAIPES.html (Paulo, 2027-01-01).
    sequencia = [(key, naipe) for key, naipe in verses.items()
                 if int(key.split(".")[0]) >= 1]
    return naipe_data, cd, ed, parts, cp, stats, sequencia


CSS = """
:root{--fundo:#14100c;--painel:#1e1913;--texto:#f3ead9;--suave:#c9b995;
--ouro:#c9a227;--linha:#3a2f1f}
*{box-sizing:border-box}body{margin:0;background:var(--fundo);color:var(--texto);
font-family:Georgia,'DejaVu Serif',serif}
header{padding:2rem 1.2rem .6rem;text-align:center}
h1{margin:.2rem 0;font-size:clamp(1.5rem,4vw,2.4rem)}
.sub{color:var(--suave);max-width:56rem;margin:.4rem auto}
main{max-width:76rem;margin:0 auto;padding:1rem 1.2rem 3rem}
a{color:var(--ouro)}
.cartoes{display:flex;flex-wrap:wrap;gap:.8rem;justify-content:center;margin:1rem 0}
.cartao{background:var(--painel);border:1px solid var(--linha);border-radius:.7rem;
padding:.8rem 1.1rem;text-align:center;min-width:9rem}
.cartao b{font-size:1.5rem;color:var(--ouro);display:block}
.legenda{display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;margin:.8rem 0}
.legenda span::before{content:"";display:inline-block;width:.8rem;height:.8rem;
border-radius:.2rem;margin-right:.35rem;background:var(--c)}
button,select,input{font:inherit;background:var(--painel);color:var(--texto);
border:1px solid var(--linha);border-radius:.45rem;padding:.35rem .6rem}
button{cursor:pointer}button.ativo{border-color:var(--ouro);color:var(--ouro)}
#detalhe{background:var(--painel);border:1px solid var(--linha);
border-radius:.7rem;padding:1rem;margin-top:1rem;min-height:4rem}
table{border-collapse:collapse;width:100%}th,td{padding:.3rem .5rem;
border-bottom:1px solid var(--linha);text-align:left}
footer{text-align:center;color:var(--suave);padding:1.5rem}
html,body{max-width:100%;overflow-x:hidden}svg,img{max-width:100%}
th,td{overflow-wrap:anywhere}select{max-width:100%}
@media(max-width:44rem){header{padding:1.2rem .8rem .4rem}
main{padding:.8rem .8rem 2rem}.cartao{min-width:7rem;flex:1 1 7rem;
padding:.6rem .5rem}footer{padding:1rem .8rem}}
"""


def naipes_html(naipe_data, stats, versao, sequencia):
    # Tudo pré-renderizado e interação só HTML/CSS (rádios + :has()):
    # funciona onde JavaScript não roda (prévia de arquivo).
    dados = json.dumps(naipe_data, ensure_ascii=False)
    cores = json.dumps(NAIPE_CORES)
    simb = {"heart": "♥ Coração", "club": "♣ Paus",
            "diamond": "♦ Ouros", "spade": "♠ Espadas"}
    tot = {k: sum(c["naipe_counts"][k] for c in naipe_data["chapters"])
           for k in simb}
    versos = sum(c["verse_count"] for c in naipe_data["chapters"])
    cartoes = (f'<div class="cartao"><b>61 cap.</b>capítulos</div>'
               f'<div class="cartao"><b>{versos}</b>versículos (1–61)</div>'
               + "".join(f'<div class="cartao"><b style="color:{NAIPE_CORES[k]}">'
                         f'{tot[k]}</b>{simb[k]}</div>' for k in simb))
    # Rosca dos naipes (Paulo, 2027-01-01: voltar à porcentagem, estava
    # melhor; sem pontinhos). Fatias proporcionais com símbolo + % em
    # cada fatia, total no centro e lista ao lado. SVG pré-renderizado.
    cx = cy = 500.0
    r_ext, r_int = 460.0, 275.0
    def ponto(r, graus):
        a = math.radians(graus)
        return f"{cx + r * math.cos(a):.1f} {cy + r * math.sin(a):.1f}"
    fatias, rotulos, ang = "", "", -90.0
    for k in simb:
        pct = 100.0 * tot[k] / versos
        varredura = 360.0 * tot[k] / versos
        fim = ang + varredura
        grande = 1 if varredura > 180 else 0
        pct_txt = f"{pct:.1f}".replace(".", ",") + "%"
        fatias += (
            f'<path class="fatia" data-naipe="{k}" fill="{NAIPE_CORES[k]}" '
            f'd="M {ponto(r_ext, ang)} A {r_ext:.0f} {r_ext:.0f} 0 {grande} 1 '
            f'{ponto(r_ext, fim)} L {ponto(r_int, fim)} '
            f'A {r_int:.0f} {r_int:.0f} 0 {grande} 0 {ponto(r_int, ang)} Z">'
            f'<title>{simb[k]} — {tot[k]} versículos '
            f'({pct_txt})</title></path>')
        meio = ang + varredura / 2
        lx = cx + 368 * math.cos(math.radians(meio))
        ly = cy + 368 * math.sin(math.radians(meio))
        rotulos += (
            f'<text x="{lx:.1f}" y="{ly - 6:.1f}" text-anchor="middle" '
            f'fill="#14100c" font-size="54" font-weight="bold">'
            f'{simb[k].split()[0]}</text>'
            f'<text x="{lx:.1f}" y="{ly + 42:.1f}" text-anchor="middle" '
            f'fill="#14100c" font-size="42" font-weight="bold">'
            f'{pct_txt}</text>')
        ang = fim
    lista = "".join(
        f'<li><span style="color:{NAIPE_CORES[k]}">{simb[k]}</span>'
        f' — {tot[k]} versículos '
        f'({f"{100.0 * tot[k] / versos:.1f}".replace(".", ",")}%)</li>'
        for k in simb)
    circulo = (
        f'<section class="circulo-wrap" '
        f'aria-label="Distribuição dos naipes">'
        f'<svg class="circulo" viewBox="0 0 1000 1000" role="img" '
        f'aria-label="Rosca da distribuição dos naipes em {versos} '
        f'versículos dos capítulos 1 a 61: ' +
        ", ".join(f"{simb[k]} {tot[k]}" for k in simb) + f'">'
        f'{fatias}{rotulos}'
        f'<text x="500" y="492" text-anchor="middle" fill="#f3ead9" '
        f'font-size="72" font-weight="bold">{versos}</text>'
        f'<text x="500" y="540" text-anchor="middle" fill="#c9b995" '
        f'font-size="34">versículos · caps. 1–61</text>'
        f'</svg><ul class="circulo-lista">{lista}</ul></section>')
    max_v = max(c["verse_count"] for c in naipe_data["chapters"])
    radios, partes_html, regras = "", "", ""
    for pi, nome_parte in enumerate(naipe_data["parts"]):
        caps = [c for c in naipe_data["chapters"] if c["part_idx"] == pi]
        if not caps:
            continue
        barras = ""
        for c in caps:
            n = c["ch_idx"] + 1
            radios += (f'<input class="radio-oculto" type="radio" '
                       f'name="naipe" id="n{n}">')
            seg = "".join(
                f'<i style="height:{100 * c["naipe_counts"][k] / max_v:.1f}%;'
                f'background:{NAIPE_CORES[k]}"></i>'
                for k in ("heart", "club", "diamond", "spade"))
            barras += (f'<label class="col col-{n}" for="n{n}" '
                       f'title="Capítulo {n} — {c["verse_count"]} versículos">'
                       f'{seg}<small>{n}</small></label>')
            regras += (f'body:has(#n{n}:checked) .det-{n}{{display:block}}'
                       f'body:has(#n{n}:checked) .col-{n}'
                       f'{{outline:2px solid var(--ouro)}}')
        partes_html += (f'<section class="parte"><h2>{pi + 1}. '
                        f'{html.escape(nome_parte)}</h2>'
                        f'<div class="barras">{barras}</div></section>')
    detalhes = ""
    for c in naipe_data["chapters"]:
        n = c["ch_idx"] + 1
        nome_parte = naipe_data["parts"][c["part_idx"]]
        conta = " · ".join(
            f'<span style="color:{NAIPE_CORES[k]}">{simb[k]}: '
            f'{c["naipe_counts"][k]}</span>' for k in simb)
        detalhes += (f'<div class="det det-{n}"><b>Capítulo {n}</b> · '
                     f'{html.escape(nome_parte)} · {c["verse_count"]} '
                     f'versículos<br>{conta}</div>')
    return f"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>O Eterno Aprendiz — Naipes (61 cap.)</title><style>{CSS}
.circulo-wrap{{display:flex;flex-wrap:wrap;gap:1.5rem;align-items:center;
justify-content:center;margin:1.2rem 0}}
.circulo{{width:min(36rem,92vw);height:auto}}
.circulo-lista{{list-style:none;margin:0;padding:0;text-align:left;
font-size:1.1rem;line-height:1.9}}
.parte{{margin-top:1.6rem}}.parte h2{{color:var(--ouro);font-size:1.15rem}}
.barras{{display:flex;align-items:flex-end;gap:3px;height:11rem;
border-bottom:1px solid var(--linha);overflow-x:auto;padding-top:.5rem}}
.col{{flex:1 0 1.5rem;display:flex;flex-direction:column;justify-content:flex-end;
height:100%;cursor:pointer}}
.col i{{display:block;width:100%}}
.col small{{color:var(--suave);font-size:.62rem;margin-top:.2rem;text-align:center}}
.radio-oculto{{position:absolute;opacity:0;pointer-events:none}}
.det{{display:none}}
body:has(input[name=naipe]:checked) #detalhe-prompt{{display:none}}
{regras}
</style></head><body>
{radios}
<header><p class="sub">O Eterno Aprendiz · Paulo Sérgio de Andrade · {versao}</p>
<h1>Os Naipes — 61 cap.</h1>
<p class="sub">Distribuição dos naipes ♠♣♥♦ por capítulo: quatro livros dentro
de um só. Capítulos 1–60 + apêndice 61 (sem o Prólogo, capítulo 0).
Clique num capítulo para ver a conta dele.</p>
<div class="cartoes">{cartoes}</div>
{circulo}
<div class="legenda">
<span style="--c:{NAIPE_CORES['heart']}">♥ Coração — Jornada Interior</span>
<span style="--c:{NAIPE_CORES['club']}">♣ Paus — Pedagogia Prática</span>
<span style="--c:{NAIPE_CORES['diamond']}">♦ Ouros — Filosofia / Sabedoria Perene</span>
<span style="--c:{NAIPE_CORES['spade']}">♠ Espadas — Neurociência / Ciência Cognitiva</span>
</div>
<p><a href="REFERENCIAS_CRUZADAS.html">Ver o mapa das referências cruzadas →</a></p>
</header><main>
<div id="detalhe"><p id="detalhe-prompt">Clique num capítulo.</p>{detalhes}</div>
{partes_html}</main>
<footer>Gerado de {versao} por scripts/parse_latex.py — o LaTeX é a fonte da verdade.</footer>
<script>
const NAIPE_DATA = {dados};
const CORES = {cores};
</script></body></html>
"""


def referencias_html(cd, ed, parts, cp, stats, versao):
    # Filtro só HTML/CSS (rádios + :has()), sem depender de JavaScript:
    # a prévia de arquivo não roda JS. Mostrar tudo = mapa inteiro e lista
    # de capítulos; selecionar um capítulo esconde o resto do mapa e mostra
    # só a tabela Sai de | Aponta para dele, logo abaixo dos controles.
    # Lista suspensa, sem botões de capítulo (Paulo, 2027-01-01).
    caps = sorted(cd.values(), key=lambda c: c["num"])
    esc = html.escape
    nome = lambda k: f"{k}. {esc(cd[str(k)]['title'])}"
    ligados = {c["num"]: {c["num"]} for c in caps}
    for e in ed:
        ligados[e["src"]].add(e["tgt"])
        ligados[e["tgt"]].add(e["src"])
    # capítulo n aparece no mapa filtrado de todo capítulo ligado a ele
    aparece_em = {c["num"]: sorted(k for k in ligados if c["num"] in ligados[k])
                  for c in caps}
    # lista suspensa (modelo aprovado por Paulo), filtro só CSS via
    # :has(option:checked) — funciona na prévia sem JS
    opcoes = '<option value="todos" selected>Mostrar tudo</option>'
    for c in caps:
        opcoes += (f'<option class="cap" value="{c["num"]}">'
                   f'{c["num"]}. {esc(c["title"])}</option>')
    regras = ""
    for c in caps:
        n = c["num"]
        regras += (
            f'body:has(#filtro option[value="{n}"]:checked) '
            f'.aresta:not(.a{n}),'
            f'body:has(#filtro option[value="{n}"]:checked) '
            f'.no:not(.c{n}){{display:none}}'
            f'body:has(#filtro option[value="{n}"]:checked) '
            f'.aresta.a{n}{{opacity:.85}}'
            f'body:has(#filtro option[value="{n}"]:checked) '
            f'.sec-{n}{{display:block}}')
    W, passo, topo = 1100, 24, 30
    H = topo + len(caps) * passo + 10
    y = lambda n: topo + n * passo
    max_v = max(c["verse_count"] for c in caps)
    cor = lambda n: PARTE_CORES[cp[str(n)]] if cp[str(n)] >= 0 else "#c9a227"
    caminhos = "".join(
        f'<path class="aresta a{e["src"]} a{e["tgt"]}" '
        f'stroke-width="{min(1 + e["count"] / 3, 4):.2f}" '
        f'd="M300 {y(e["src"])} C {W//2} {y(e["src"])}, {W//2} {y(e["tgt"])}, '
        f'{W-300} {y(e["tgt"])}"/>' for e in ed)
    nos = ""
    for c in caps:
        n = c["num"]
        larg = 14 + 90 * c["verse_count"] / max_v
        curto = c["title"][:29] + "…" if len(c["title"]) > 30 else c["title"]
        classes = " ".join(f"c{k}" for k in aparece_em[n])
        for lado in ("esq", "dir"):
            x = 300 - larg if lado == "esq" else W - 300
            tx = x - 6 if lado == "esq" else x + larg + 6
            anc = "end" if lado == "esq" else "start"
            nos += (f'<g class="no {classes}">'
                    f'<title>{n}. {esc(c["title"])}</title>'
                    f'<rect x="{x:.1f}" y="{y(n)-8}" width="{larg:.1f}" '
                    f'height="16" rx="3" fill="{cor(n)}"/>'
                    f'<text x="{tx:.1f}" y="{y(n)+4}" '
                    f'text-anchor="{anc}">{n}. {esc(curto)} '
                    f'({c["verse_count"]})</text></g>')
    secoes = ""
    for c in caps:
        n = c["num"]
        sai = sorted((e for e in ed if e["src"] == n),
                     key=lambda e: -e["count"])
        entra = sorted((e for e in ed if e["tgt"] == n),
                       key=lambda e: -e["count"])
        # Tabela única (Paulo, 2027-01-01): só mostrar de onde está
        # saindo para onde está indo, uma vez cada ligação — sem dois
        # grupos separados repetindo a mesma informação.
        ligacoes = sorted(sai + entra, key=lambda e: -e["count"])
        linhas = "".join(
            f'<tr><td>{nome(e["src"])}</td><td>{nome(e["tgt"])}</td>'
            f'<td>{e["count"]}</td></tr>' for e in ligacoes)
        secoes += (
            f'<section class="sec sec-{n}"><h3>'
            f'{n}. {esc(c["title"])} — '
            f'sai para {len(sai)} capítulos ({sum(e["count"] for e in sai)} '
            f'elos) · {len(entra)} apontam para cá '
            f'({sum(e["count"] for e in entra)} elos)</h3>'
            f'<table><tr><th>Sai de</th><th>Aponta para</th>'
            f'<th>Elos</th></tr>{linhas}</table></section>')
    return f"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>O Eterno Aprendiz — Referências Cruzadas ({stats['arestas']} arestas)</title>
<style>{CSS}
#mapa{{width:100%;height:auto;background:var(--painel);
border:1px solid var(--linha);border-radius:.7rem}}
.no text{{fill:var(--texto);font-size:11px;font-family:Georgia,serif}}
.aresta{{fill:none;stroke:var(--ouro);opacity:.13}}
.controles{{display:flex;flex-wrap:wrap;gap:.6rem;justify-content:center;
align-items:center;margin:1rem 0}}
.controles select{{max-width:min(26rem,80vw)}}
#secoes{{display:grid;grid-template-columns:1fr 1fr;gap:.2rem 1.4rem}}
@media(max-width:44rem){{#secoes{{grid-template-columns:1fr}}}}
.sec h3{{font-size:.92rem;font-weight:normal;margin:.35rem 0;color:var(--suave)}}
.sec table{{display:none}}
body:has(#filtro option.cap:checked) #secoes{{display:block}}
body:has(#filtro option.cap:checked) .sec{{display:none}}
body:has(#filtro option.cap:checked) .sec table{{display:table}}
body:has(#filtro option.cap:checked) .sec h3{{font-size:1.15rem;color:var(--texto)}}
body:has(#filtro option.cap:checked) #prompt{{display:none}}
{regras}
</style></head><body>
<header><p class="sub">O Eterno Aprendiz · Paulo Sérgio de Andrade · {versao}</p>
<h1>Referências Cruzadas — {stats['arestas']} arestas</h1>
<p class="sub">Mapa capítulo×capítulo: cada linha é um capítulo
apontando para outro pelas letras douradas dos versículos
({stats['destinos']} destinos; {stats['auto_refs']} dentro do mesmo capítulo
não entram no mapa; soma das arestas: {stats['soma_arestas']}).
Escolha <b>Mostrar tudo</b> ou selecione um capítulo/tópico: aí só aparecem
as referências dele — na tabela e no mapa, o resto some.</p>
<div class="cartoes">
<div class="cartao"><b>{stats['versiculos']}</b>versículos</div>
<div class="cartao"><b>{stats['destinos']}</b>destinos</div>
<div class="cartao"><b>{stats['arestas']}</b>arestas</div>
<div class="cartao"><b>{stats['soma_arestas']}</b>soma das arestas</div>
</div>
<p><a href="NAIPES.html">← Ver a distribuição dos naipes</a></p>
<form class="controles"><label>Mostrar:
<select id="filtro">{opcoes}</select></label>
<button type="reset">Mostrar tudo</button></form>
</header><main>
<p class="sub" id="prompt">Mostrando tudo. Selecione um capítulo/tópico acima
para ver só as referências dele, abaixo do gráfico.</p>
<svg id="mapa" viewBox="0 0 1100 {H}" role="img" aria-label="Mapa de referências cruzadas entre capítulos"><g>{caminhos}</g><g>{nos}</g></svg>
<div id="secoes">{secoes}</div>
</main>
<footer>Gerado de {versao} por scripts/parse_latex.py — o LaTeX é a fonte da verdade.</footer>
<script>
const CD = {json.dumps(cd, ensure_ascii=False)};
const ED = {json.dumps(ed)};
const PN = {json.dumps(parts, ensure_ascii=False)};
const PC = {json.dumps(PARTE_CORES)};
const CP = {json.dumps(cp)};
const META = {{destinos:{stats['destinos']}, auto_refs:{stats['auto_refs']},
  arestas:{stats['arestas']}, soma:{stats['soma_arestas']}}};
</script></body></html>
"""


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("tex", help="arquivo .tex do livro")
    ap.add_argument("--out-dir", default=".", help="pasta de saída dos HTMLs")
    args = ap.parse_args()
    naipe_data, cd, ed, parts, cp, stats, sequencia = parse(args.tex)
    versao = pathlib.Path(args.tex).stem.replace("O_Eterno_Aprendiz-", "")
    out = pathlib.Path(args.out_dir)
    out.mkdir(parents=True, exist_ok=True)
    (out / "NAIPES.html").write_text(
        naipes_html(naipe_data, stats, versao, sequencia), encoding="utf-8")
    (out / "REFERENCIAS_CRUZADAS.html").write_text(
        referencias_html(cd, ed, parts, cp, stats, versao), encoding="utf-8")
    print(f"versículos: {stats['versiculos']}  destinos: {stats['destinos']}  "
          f"auto-refs: {stats['auto_refs']}")
    print(f"NAIPES.html: {len(naipe_data['chapters'])} capítulos, "
          f"{sum(c['verse_count'] for c in naipe_data['chapters'])} versículos")
    print(f"REFERENCIAS_CRUZADAS.html: {stats['arestas']} arestas, "
          f"soma {stats['soma_arestas']}")
    print("RESULTADO: OK")


if __name__ == "__main__":
    main()
