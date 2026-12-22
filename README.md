# MATEMÁTICO 10 — README GERAL

> **REGRA OBRIGATÓRIA DE PAULO: toda correção atualiza o README.**
> Qualquer IA/pessoa que criar, alterar, mover, apagar, publicar ou corrigir qualquer programa de qualquer repositório do Paulo **deve atualizar este README geral** ([`andradepsa/MATEMATICO10`](https://github.com/andradepsa/MATEMATICO10)) no mesmo trabalho.

Revisão de **22/12/2026**, conferida no código e na árvore atual da branch `main`. As correções que antes ficavam nas seções finais 13–16 foram **fundidas no corpo** e o texto errado/duplicado do começo foi apagado. O que não foi confirmado no código está marcado como **(não confirmado)**.

**O que conta como programa aqui:** script Python, workflow do GitHub Actions, JavaScript de site/worker e página HTML com lógica própria. HTML/CSS puro de conteúdo não é listado como programa.

## Links diretos

- Site: <https://www.matematico10.com.br/> · sem `www`: <https://matematico10.com.br/>
- Repositório geral: <https://github.com/andradepsa/MATEMATICO10>
- Entrada de conteúdo: [`entrada-json/`](https://github.com/andradepsa/MATEMATICO10/tree/main/entrada-json) · [guia](https://github.com/andradepsa/MATEMATICO10/blob/main/entrada-json/README.md) · [ritmo/agendamento](https://github.com/andradepsa/MATEMATICO10/blob/main/entrada-json/ritmo.md) · [reservas](https://github.com/andradepsa/MATEMATICO10/blob/main/entrada-json/reservas.md)
- Programas: [`programa/`](https://github.com/andradepsa/MATEMATICO10/tree/main/programa)
- Workflow: [`.github/workflows/publicar-json.yml`](https://github.com/andradepsa/MATEMATICO10/blob/main/.github/workflows/publicar-json.yml)
- Registro central: [`registro-central.json`](https://github.com/andradepsa/MATEMATICO10/blob/main/registro-central.json)
- Sitemap: <https://www.matematico10.com.br/sitemap.xml> · Robots: <https://www.matematico10.com.br/robots.txt>

## 1. Os 29 repositórios públicos

Conferido em 22/12/2026 via API do GitHub: **29 repositórios públicos** de `andradepsa`. Só `MATEMATICO10` declara homepage no GitHub (`https://www.matematico10.com.br/`); os demais estão com homepage vazia — domínio próprio deles, se houver, é **(não confirmado)** por essa via.

| Repositório | Link direto |
|---|---|
| MATEMATICO10 | https://github.com/andradepsa/MATEMATICO10 |
| agente-hibrido | https://github.com/andradepsa/agente-hibrido |
| chat | https://github.com/andradepsa/chat |
| chat-k10 | https://github.com/andradepsa/chat-k10 |
| chat-local | https://github.com/andradepsa/chat-local |
| COFRE | https://github.com/andradepsa/COFRE |
| CONTROLE | https://github.com/andradepsa/CONTROLE |
| conversas | https://github.com/andradepsa/conversas |
| diario | https://github.com/andradepsa/diario |
| diario-k10 | https://github.com/andradepsa/diario-k10 |
| ENEM | https://github.com/andradepsa/ENEM |
| ENEM2 | https://github.com/andradepsa/ENEM2 |
| EQUIPES | https://github.com/andradepsa/EQUIPES |
| ESTUDOS | https://github.com/andradepsa/ESTUDOS |
| ESTUDOS2 | https://github.com/andradepsa/ESTUDOS2 |
| ESTUDOS3 | https://github.com/andradepsa/ESTUDOS3 |
| ESTUDOS4 | https://github.com/andradepsa/ESTUDOS4 |
| ESTUDOS5 | https://github.com/andradepsa/ESTUDOS5 |
| ferramenta-k10 | https://github.com/andradepsa/ferramenta-k10 |
| LIVROS | https://github.com/andradepsa/LIVROS |
| MATEMATICO10-2 | https://github.com/andradepsa/MATEMATICO10-2 |
| MATEMATICO10-3 | https://github.com/andradepsa/MATEMATICO10-3 |
| matematico10-4 | https://github.com/andradepsa/matematico10-4 |
| matematico10-5 | https://github.com/andradepsa/matematico10-5 |
| matematico10-6 | https://github.com/andradepsa/matematico10-6 |
| PUBLICA | https://github.com/andradepsa/PUBLICA |
| PUBLICA2 | https://github.com/andradepsa/PUBLICA2 |
| PUBLICA3 | https://github.com/andradepsa/PUBLICA3 |
| PUBLICA4 | https://github.com/andradepsa/PUBLICA4 |

> **(não confirmado)** O papel detalhado de cada um dos outros 28 repositórios não foi reaberto nesta revisão; não inventar função a partir do nome. Ao mexer num deles, conferir o código dele e atualizar esta tabela com o papel real.

## 2. Este repositório (MATEMATICO10)

Site estático + automação de publicação de conteúdo (trilhas/páginas), servido em `matematico10.com.br` (canônico com `www`, conforme `robots.txt`, `sitemap.xml` e homepage do repositório).

### 2.1 Inventário da raiz (conferido em 22/12/2026)

18 itens na raiz da `main`:

```text
.github/                 workflows do GitHub Actions
.nojekyll                desliga o Jekyll (GitHub Pages)
404.html                 página de erro
README.md                este arquivo
_headers                 cabeçalhos HTTP (formato Cloudflare Pages/Netlify)
_redirects               redirecionamentos (formato Cloudflare Pages/Netlify)
assets/                  k10.css, k10.js, videos.css
entrada-json/            entrada de conteúdo (seção 4)
entrar.html              página de entrada/login
formacao.html            página de formação
index.html               página inicial
livros/                  livros/páginas de livros
programa/                scripts Python (seção 3)
projetos/                B/, enem/, temas/, VídeosK10.html
registro-central.json    registro central (JSON)
robots.txt               aponta o sitemap em www.matematico10.com.br
sitemap.xml              URLs em www.matematico10.com.br
teste-impeccable.html    página de teste
```

**Não existem na raiz atual** (citados em versão anterior, removidos desta lista): `.gitignore`, `CNAME`, `LICENSE`, `k10.js` na raiz (fica em `assets/k10.js`), `manifest.json`, `og.png`, `registro.json`, `sw.js`.

### 2.2 Pastas principais

- `assets/`: apenas `k10.css`, `k10.js`, `videos.css`.
- `entrada-json/`: `README.md` (guia), `reservas.md` (reservas de tema anti-repetição), `ritmo.md` (ritmo/janelas de publicação), `processados/` e `reprovados/`.
- `programa/`: 7 scripts — `automatico.py`, `cronometro_github.py`, `gerar_pagina.py`, `ponte_email.py`, `pre_teste.py`, `publicar_lote.py`, `verificador_tema.py`.
- `projetos/`: `B/` (destino das páginas geradas), `enem/`, `temas/`, `VídeosK10.html`. Não há `projetos/index.html`, `manifest.json` nem `sw.js` na revisão atual.
- `.github/workflows/`: um único workflow, `publicar-json.yml`.

## 3. Como rodar (comandos)

Pré-requisito conferido no workflow: **Python 3.12**. A partir da raiz do repositório clonado:

```bash
git clone https://github.com/andradepsa/MATEMATICO10.git
cd MATEMATICO10

# Publicação automática da entrada (o mesmo comando do workflow)
python3 programa/automatico.py --repo .

# Publicar lote / gerar página: ver argumentos exatos da versão atual
python3 programa/publicar_lote.py --help
python3 programa/gerar_pagina.py --help

# Ponte de e-mail, cronômetro, pré-teste, verificador de tema
python3 programa/ponte_email.py
python3 programa/cronometro_github.py
python3 programa/pre_teste.py
python3 programa/verificador_tema.py

# Site estático local
python3 -m http.server 8000   # abrir http://localhost:8000/
```

- Não chute nomes de flags: use `--help` nos scripts com `argparse`.
- **(não confirmado)** Variáveis de ambiente/segredos que `ponte_email.py` e `cronometro_github.py` exigem em produção: não estão documentados no repositório. Nunca commitar segredo.

## 4. Formatos de entrada

Fonte: [`entrada-json/README.md`](https://github.com/andradepsa/MATEMATICO10/blob/main/entrada-json/README.md), `programa/automatico.py` e o workflow.

- **Onde:** arquivos em `entrada-json/`. O workflow dispara em push que toque `entrada-json/**` (não só `.json`) e também manualmente (`workflow_dispatch`).
- **Formatos aceitos:** `.json` e `.zip` (o zip é descompactado na entrada pelo workflow). Arquivo fora de `entrada-json/` não é processado; HTML solto na entrada não é publicado como página.
- **Conteúdo do JSON:** descreve a trilha/página a publicar, nos campos do guia de `entrada-json/` (título, slug, conteúdo/blocos). Slug repetido ou tema sem reserva em `reservas.md` não deve ser produzido (regra anti-repetição de 20/12/2026).
- **Saída:** páginas em `projetos/B/`, `sitemap.xml` atualizado, entrada movida para `entrada-json/processados/` (aceita) ou `entrada-json/reprovados/` (rejeitada). O workflow commita de volta só se houver mudança: `git add projetos/B sitemap.xml entrada-json`, mensagem `publica conteúdo da entrada-json [skip ci]`.
- **(não confirmado)** Exemplo mínimo válido além do guia: não há arquivo de exemplo em `entrada-json/` na revisão atual. Criar um exemplo é pendência (seção 7).

## 5. Agendamento (horários)

Fontes: [`entrada-json/ritmo.md`](https://github.com/andradepsa/MATEMATICO10/blob/main/entrada-json/ritmo.md), workflow e `programa/ponte_email.py`. Fuso: **America/Sao_Paulo (UTC−3)**.

- **Janelas fixas de publicação (ritmo):** toda hora, nos minutos **:00, :10, :20, :30, :40 e :50** (uma janela por IA, conforme a tabela de `ritmo.md` — conferir lá qual janela é de quem antes de postar).
- **Espaçamento mínimo:** **12 min** entre postagens (regra no código da ponte de e-mail e no ritmo).
- **Workflow `publicar-json.yml`: sem `schedule`/cron.** Roda por push em `entrada-json/**` e por `workflow_dispatch` (manual). Ou seja: quem agenda é o ritmo/ponte, não o Actions.
- **Cronômetro (`cronometro_github.py`):** relógio/intervalo interno próprio; sem cron do Actions.
- **(não confirmado)** Agendador externo (cron de servidor/tarefa do sistema) que dispare ponte/cronômetro: não está neste repositório. Se existir, registrar aqui horário + fuso. Horários de cron do GitHub Actions, se um for criado, são em UTC — anotar também em America/Sao_Paulo.

## 6. Deploy por domínio

| Domínio/endereço | O que serve | Evidência no repo |
|---|---|---|
| `https://www.matematico10.com.br/` | Site principal (canônico) | homepage do repo, `robots.txt`, `sitemap.xml` |
| `https://matematico10.com.br/` | Mesmo site, sem `www` | redirecionamento ao canônico **(não confirmado)** no código |
| GitHub Pages | Possível espelho estático | `.nojekyll`; **sem `CNAME`** na raiz, domínio customizado via Pages **(não confirmado)** |
| Cloudflare Pages / Netlify | Headers e redirects | `_headers`/`_redirects` na raiz; qual está ativa **(não confirmado)** |

- `_redirects`: rotas antigas → destinos novos definidos no arquivo. `_headers`: segurança/cache definidos no arquivo. Conferir ambos antes de mudar URL pública.
- Publicar = push na `main`; o workflow de conteúdo commita sozinho ao publicar a entrada. Sem build de front-end (sem `package.json` na raiz).
- **(não confirmado)** Hospedagem do DNS de `matematico10.com.br` e plataforma que responde de fato pelo domínio: confirmar no painel do provedor e registrar aqui. Não afirmar Cloudflare/Netlify/GitHub Pages como produção só pela presença dos arquivos.

## 7. Pendências e não confirmados

1. Criar exemplo mínimo válido em `entrada-json/` (ex.: `exemplo-trilha.json`) e citá-lo no guia.
2. Confirmar plataforma de produção, DNS e redirecionamento sem-`www` → `www` (seção 6).
3. Documentar variáveis de ambiente/segredos de `ponte_email.py` e `cronometro_github.py` (sem valores).
4. Confirmar agendador externo, se houver, com horário + fuso (seção 5); manter as janelas de `ritmo.md` espelhadas aqui quando mudarem.
5. Reabrir os outros 28 repositórios e preencher o papel real de cada um (seção 1).

## 8. Regras de manutenção deste README

- Toda correção em qualquer repositório do Paulo atualiza este README no mesmo trabalho.
- Inventário, comandos, formatos, horários e deploy só entram **conferidos no código**; o resto vai marcado **(não confirmado)**.
- Ao fundir correções, apagar o texto errado antigo — não empilhar seções de "correção" no fim.
- Não commitar segredos, tokens ou senhas neste arquivo.
