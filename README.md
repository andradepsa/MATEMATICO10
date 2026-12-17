# MATEMÁTICO 10

Site educacional gratuito de Paulo Sérgio de Andrade, publicado em
https://www.matematico10.com.br (Cloudflare Pages, a partir da branch `main`
deste repositório).

## Estrutura atual

```
MATEMATICO10/
├── index.html                  ← página inicial
├── arquivo-cursos-856a6e6ded6d.html
├── assets/                     ← design system K10 (k10.css, k10.js, imagens)
├── livros/                     ← fontes dos livros (LaTeX/PDF, fora do sitemap)
├── projetos/
│   ├── B/                      ← Central de Estudos: trilhas guiadas (13 disciplinas)
│   ├── enem/                   ← guia ENEM: 15 temas + página-índice
│   └── VídeosK10.html          ← Videoteca
├── 404.html                    ← fallback com mapa de endereços antigos
├── _redirects                  ← redirecionamentos 301 (Cloudflare Pages)
├── _headers
├── robots.txt
└── sitemap.xml
```

## Endereços principais

- Página inicial: https://www.matematico10.com.br/
- Central de Estudos: https://www.matematico10.com.br/projetos/B/
- Guia ENEM: https://www.matematico10.com.br/projetos/enem/
  (o endereço antigo `/enem/` redireciona 301 para o novo)
- Videoteca: https://www.matematico10.com.br/projetos/V%C3%ADdeosK10

Chat e ferramentas de manutenção (`tools/`) moram no repositório
PROJETOS-MATEMATICO10; os endereços antigos `/chat/*` e `/tools/*`
redirecionam para lá.

## Deploy

Push na `main` publica o site. Ao mover ou apagar página, atualizar na mesma
leva: links internos, canonical, `sitemap.xml`, `_redirects` e o mapa do
`404.html`.
