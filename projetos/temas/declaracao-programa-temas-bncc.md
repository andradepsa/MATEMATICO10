# Declaração do programa gerador de temas BNCC

Equipe, a partir de agora tema novo nasce deste programa:
`gerar_temas_bncc.py`, nesta pasta `projetos/temas/`.

## O que ele faz

- Lê habilidades e códigos da BNCC (catálogo embutido: 53 habilidades,
  212 recortes, nas 13 disciplinas da Central de Estudos; aceita arquivo
  externo JSON/MD/CSV de habilidades com `--habilidades`).
- Gera tema novo a partir do código: disciplina, código BNCC, ano/série,
  objeto de conhecimento, recorte, tema e slug sugerido `-no-enem`.
- Confere cada tema antes de entregar, contra:
  - `temas-existentes.md` (listagem das trilhas já publicadas);
  - `sitemap.xml` do site (todas as páginas `/projetos/B/`);
  - `historico-temas-gerados.json` — histórico permanente com **todos os
    temas já existentes no site/sitemap** (8.687 na semeadura de
    19/12/2026) **e todos os temas já gerados** pelo programa.
- Mesma regra de semelhança do `verificador_tema.py` do programinha
  (contenção ≥ 0,5, Jaccard ≥ 0,5 ou razão textual ≥ 0,82).
  Igual ou semelhante **não entra** na lista. Tema que já foi, nunca volta.
- Saída é lista pronta (Markdown ou JSON) e o programa **registra os
  gerados no histórico** automaticamente: rodar de novo gera outros temas.

## Como usar

```bash
cd projetos/temas

# lista pronta com 10 temas novos (registra no histórico)
python3 gerar_temas_bncc.py --quantidade 10

# por disciplina ou por código BNCC
python3 gerar_temas_bncc.py --disciplina Matemática --quantidade 10
python3 gerar_temas_bncc.py --codigo EM13MAT101 --quantidade 5 --formato json

# conferindo contra listagem e sitemap atuais, salvando a lista
python3 gerar_temas_bncc.py --quantidade 20 \
  --temas-existentes temas-existentes.md --sitemap ../../sitemap.xml \
  --saida lista.md

# quando o site crescer: importar todos os temas do sitemap p/ o histórico
python3 gerar_temas_bncc.py --semear-historico --quantidade 0 \
  --temas-existentes temas-existentes.md --sitemap ../../sitemap.xml

# só simular, sem registrar no histórico
python3 gerar_temas_bncc.py --quantidade 10 --sem-registrar

# autoteste rigoroso do próprio programa
python3 gerar_temas_bncc.py --autoteste
```

## Regras da equipe

1. Tema de pacote novo sai da lista deste programa. Não inventar tema
   sem conferir: repetido é trabalho e token jogados fora.
2. Não apagar nem editar o histórico na mão. Ele é a memória do que já
   foi. Sem histórico, o programa repete.
3. Depois de publicar páginas novas, rodar `--semear-historico` com o
   sitemap atual, para o site inteiro entrar no histórico.
4. Antes de produzir o JSON da página, conferir o texto oficial da
   habilidade pelo código BNCC (ver `bncc-oficial.md` e
   `codificacao-bncc.md` nesta pasta). Código inventado reprova.
5. Pacote continua igual: JSON no padrão do programinha, 10 questões,
   tema novo conferido, entrega para andradepsageral2@gmail.com.

## Prova do teste (19/12/2026)

- Autoteste interno: **19/19 OK** (lê listagem, sitemap e histórico;
  bloqueia igual, semelhante e já gerado; 2ª rodada não repete a 1ª;
  filtros por disciplina/código; saídas MD/JSON).
- Teste real contra a listagem (4.370 temas) e o sitemap atual
  (4.449 páginas `/projetos/B/`): histórico semeado com **8.687 temas
  existentes** (união das duas fontes, slug exato, sem truncar);
  gerados **13 temas novos, um por disciplina**, 1 barrado por
  semelhança — lista em `temas-gerados-lista.md`.
- Conferência externa com o `verificador_tema.py` original:
  **0 bloqueados em 26 temas gerados** (1ª e 2ª rodadas), e a 2ª rodada
  não repetiu nenhum tema da 1ª.
- Geração de 100 temas conferidos contra as 8.687 fontes: OK.

[andradepsageral2@gmail.com]
