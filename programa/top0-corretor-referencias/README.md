# TOP0 — Corretor de referências (início da linha de produção)

Ordem de Paulo (2026-12-29): o corretor entra como **TOP zero**, no início da
linha, **sem quebrar o que existe**. Só corrige se estiver errado, e **só
referências**.

## Onde entra na linha

```
paper chega -> gates oficiais (pre_test + quality)
  aprovado  -> fila Cloudflare direto (corretor NÃO toca)
  barrado por referência fora do tema -> TOP0 corrige referências
       -> revalida gates -> aprovado: fila Cloudflare (pacote de 50)
                         -> barrado de novo: registrado, 2º passe só falhas
fila Cloudflare -> Worker buffer Cron */5 -> relay -> 40/5min total (intacto)
```

Nada do que já funciona muda: subidor, buffer, relay, teto 40/5min e gates
seguem os mesmos. O TOP0 é uma etapa isolada antes da fila; se ele cair,
aprovado continua postando e barrado espera retomada sem duplicar.

## O que corrige

Referência fora do tema é trocada por referência **real**, com DOI real no
tema exato do paper, buscada nas fontes grátis sem chave: Crossref, Europe
PMC, DOAJ, OpenAIRE, PubMed, ERIC, INSPIRE-HEP (Physics) e arXiv (fallback).
OpenAlex e Semantic Scholar entram com cooldown quando respondem 429 sem
chave. Nunca inventar referência; `database` é o índice/editora real onde a
referência foi achada.

## Arquivos

- `top0_corretor.py` — daemon: pega só pack já conferido pelo subidor
  (`done_packs`), corrige barrados, pacotes de 50 (gzip KV + índice D1
  `UNIQUE(slug,code)`, INSERT OR IGNORE), estado retomável, retry 600s no
  mesmo container se bater limite. Gate global Crossref embutido.
- `corretor_core.py` — núcleo `correct2` (adaptado do corretor TOP36 provado).
- `fontes_ref.py` — busca paralela nas fontes, limite por fonte, cooldown
  429, cache em disco (sqlite) por fonte+consulta, dedup por DOI/url.
- `corrigir_lote.py` — Crossref/templates usados pelo núcleo.

Dependência externa (não duplicada aqui): gates oficiais
`pre_test_article.py` + `quality_check.py` do repo `andradepsa/dragonfly`
(pasta `program/`). Aponte `TOP0_PROGRAM_DIR` para essa pasta ou copie-a
como `./program`.

## Configuração (variáveis de ambiente, nenhum segredo no código)

`TOP0_SHARED` (pasta dos lotes .tar), `TOP0_STATE`, `TOP0_KV` (namespace id),
`TOP0_INGEST_KEY`, `TOP0_BUFFER_BASE` (URL do Worker buffer da sua conta),
`TOP0_CF_ACCOUNT`, `TOP0_CF_TOKEN`, `TOP0_PROGRAM_DIR`, `TOP0_MAILTO`
(identificação nas APIs), `TOP0_PREFIX`, `TOP0_EXTRA_GLOB`.

Uso: `python3 top0_corretor.py 12`

## Prova (2026-12-29, conta ccbuirapuru)

- Antes: 4 frentes, ~13 corrigidos/min. 16 frentes sem limite: Crossref
  HTTP 429 (limite medido: 3 consultas/s, concorrência 3) — não usar.
- Provado: 12 frentes + gate global Crossref (máx. 3 simultâneas, início
  ≥0,34s, cache, retry com backoff) = pacote de 50 a cada 64–71s,
  **~45 corrigidos/min (3,4x)**, falhas novas 0.
- Fontes diversificadas integradas depois: container de 50 a cada ~66–69s,
  **~43/min**, inserted 50/50.
- Sem duplicar: reprocesso de pack parcial inseriu só 5/9/6/30 de cada 50
  (resto barrado pelo `UNIQUE(slug,code)`).
- Amostra: 5/5 corrigidos e revalidados; primeiro pacote inserted 50/50;
  buffer waiting 71.174, sent 1.212, tick claimed 40/sent 40 (teto intacto).
- Retomada provada: daemon caiu num reinício da máquina e religou do estado
  salvo (done_packs/corrigidos/inserted preservados), sem reprocessar.

## Limites

- KV writes a ~43–45/min em pacotes de 50 ≈ 1.240–1.300/dia > grátis
  1.000/dia: upload espera 600s e retenta o mesmo container, sem perder nem
  duplicar — vira teto diário de subida. Respeitar reserva de postagem.
- Sent ≠ publicado; publicado só página ao vivo HTTP 200 com
  article.json/article.pdf/article.tex 200. Ganho segue R$ 0 até venda
  provada em painel. Token/segredo nunca em chat, GitHub ou README.
