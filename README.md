# MATEMÁTICO 10

Site educacional gratuito de Paulo Sérgio de Andrade, publicado em
https://www.matematico10.com.br (Cloudflare Pages, branch `main`).

## Estrutura atual

```
MATEMATICO10/
├── index.html          ← página inicial, modelo atual sem rádio
├── assets/             ← capa da home e k10.css/k10.js da Central/trilhas
├── livros/             ← fontes dos livros (fora do sitemap)
├── projetos/
│   ├── B/              ← Central de Estudos e trilhas guiadas
│   ├── enem/           ← guia ENEM
│   └── VídeosK10.html  ← Videoteca
├── .nojekyll
├── 404.html
├── _redirects
├── _headers
├── robots.txt
└── sitemap.xml
```

Endereços antigos de cursos redirecionam para `/#cursos`; `/enem/` para
`/projetos/enem/`; chat e tools para PROJETOS-MATEMATICO10.

Push na `main` publica. Ao mover/apagar página, atualizar na mesma leva
links internos, canonical, sitemap, `_redirects` e mapa do `404.html`.
