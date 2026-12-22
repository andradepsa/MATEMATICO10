# MATEMÁTICO 10 — README GERAL DE TODOS OS PROJETOS

> **REGRA OBRIGATÓRIA DE PAULO: nada se faz sem atualizar o README.**
> Qualquer IA/pessoa que criar, alterar, mover, apagar, publicar ou corrigir
> qualquer parte de qualquer projeto abaixo atualiza, na mesma leva, este
> README geral e o README do repo mexido: o que mudou, onde, quando, como é
> ativado, passo a passo, erros possíveis e como conferir ao vivo. Se não
> tiver certeza, escrever **não confirmado** — nunca inventar. Levantamento
> completo primeiro; só depois registrar/ajustar. Não mexer no que funciona
> sem ordem; documentação não autoriza mudar código.

Levantamento conferido em **22/12/2026** no código real dos repos públicos de
`andradepsa` (29 repos na lista do GitHub), em https://d-fly.pages.dev/start-here
(parte já cadastrada), no README de `andradepsa/dragonfly` (mapa de 22/12/2026),
na home ao vivo https://www.matematico10.com.br/ e em https://dgfly.pages.dev/.
Contagens de arquivos/artigos mudam todo dia: as citadas são retrato da data.

## 1. Quem é quem — Paulo e as outras IAs

- **Paulo Sérgio de Andrade** (`andradepsa`): dono, decide, aprova, publica.
- **Muse** (esta IA, via navegador): levantamento, conferência ao vivo,
  documentação/README, ajustes pedidos por Paulo.
- Equipe registrada em `PROJETOS-MATEMATICO10/documentacao-equipe/`
  (arquivos `00`–`08`, `PROMPT-MESTRE.md`, `INVENTARIO-COMPLETO.md`):
  1. **Muse (Anthropic)** — conta 1: coordenação, arquitetura, revisão,
     qualidade; não produz os temas em massa.
  2. **ChatGPT (OpenAI)** — conta 2: produção de temas/lotes e revisão.
  3. **Gemini (Google)** — conta 3: produção de temas/lotes e revisão.
  4. **GLM (Zhipu)** — conta 4 na documentação da Central; **divergência:**
     o README do Dragonfly registra GLM cancelado em 21/12/2026 por não
     entregar. Vale para a Central? **não confirmado** — Paulo decide.
  5. **Grok (xAI)** — conta 5: produção de temas/lotes e revisão.
  6. **Manus** — conta 6: produção de temas/lotes e revisão.
  Regras da equipe (doc. `00`): cada tema tem dono único; ninguém mexe no
  tema de outra conta sem autorização; lotes da fila são públicos; quem
  pega avisa; `MUSE.md`/`AGENTS.md`/`GEMINI.md` na raiz de
  `PROJETOS-MATEMATICO10` são as instruções por IA (conferidos na raiz).
- **start-here (Dragonfly)** registra ainda: Claude = construtor, Paulo =
  dono, **Codex = revisor** (revisão de código). Função atual do Codex fora
  do Dragonfly: **não confirmado**.
- IA nova: ler este README + README do repo + start-here antes de agir.

## 2. Mapa de todos os repositórios (29, conferidos na lista)

| Repo | Função | Estado/observação |
|---|---|---|
| `MATEMATICO10` | Site Matemático 10 + Central de Estudos (este repo) | Ativo, publica na main |
| `PROJETOS-MATEMATICO10` | Projetos, chat/tools antigos, fila, doc. da equipe, `MUSE.md`/`AGENTS.md`/`GEMINI.md` | Ativo |
| `dragonfly` | Central/hub Dragonfly (d-fly.pages.dev) | Ativo; README = mapa detalhado |
| `dragonfly-mathematics` | Disciplina Mathematics | Ativo |
| `dragonfly-physics` | Disciplina Physics | Ativo |
| `dragonfly-chemistry` | Disciplina Chemistry | Ativo |
| `dragonfly-biology` | Disciplina Biology | Ativo |
| `dragonfly-geography` | Disciplina Geography | Ativo |
| `dragonfly-history` | Disciplina History | Ativo |
| `dragonfly-astronomy` | Disciplina Astronomy | Ativo |
| `dragonfly-engineering` | Disciplina Engineering | Ativo |
| `dragonfly-medicine` | Disciplina Medicine | Ativo |
| `dragonfly-technology` | Disciplina Technology | Ativo |
| `dragonfly-arts` | Disciplina Arts | Ativo |
| `dragonfly-humanities` | Disciplina Humanities | Ativo |
| `dragonfly-business` | Disciplina Business | Ativo |
| `dragonfly-education` | Disciplina Education | Ativo |
| `dragonfly-portuguese` | Disciplina Portuguese (criada 22/12/2026) | Novo |
| `dragonfly-english` | Disciplina English (criada 22/12/2026) | Novo |
| `dragonfly-resolver` | Resolver: 1 código p/ cada URL, app Microsoft Store | Ativo |
| `dragonfly-resolver-data-0002` | Pasta de dados 0002 do Resolver (só código+URL) | Só README na raiz conferida |
| `dragonfly-resolver-test-01` | Teste do Resolver | Teste |
| `dragonfly-resolver-test-02` | Teste do Resolver | Teste |
| `dragonfly-test` | Teste Dragonfly | Teste |
| `chat` | Chat K10: mensagens, voz e vídeo entre pessoas | Ativo (ver §7) |
| `filas-papers-questoes` | Fila pública de papers/questões | Só `index.html`, sem README |
| `SENAC` | Material SENAC (pastas por curso/UC) | Sem README; finalidade detalhada não confirmada |
| `w3id` | Fork de w3id.org (IDs permanentes) | Fork; uso atual não confirmado |

São **14 disciplinas** Dragonfly (12 antigas + Portuguese + English).
Disciplina conferida a fundo como amostra: `dragonfly-mathematics`
(estrutura igual nas demais segundo start-here/README central; cada uma
individualmente além da lista: **não confirmado**).

## 3. Matemático 10 + Central de Estudos (este repo)

Site gratuito de Paulo: https://www.matematico10.com.br (Cloudflare Pages,
branch `main`; push na main publica). Home ao vivo conferida: Central de
Estudos, cursos grátis, livros, ENEM, videoteca, busca de tema, Chat K10.

```
MATEMATICO10/
├── index.html        ← home (modelo atual sem rádio)
├── assets/           ← capa da home, k10.css/k10.js da Central/trilhas
├── livros/           ← fontes dos livros (fora do sitemap)
├── entrada-json/     ← entrada de temas em JSON (conferida na raiz)
├── programa/         ← verificador_tema.py + testes (ver §3.2)
├── projetos/
│   ├── B/            ← Central de Estudos e trilhas guiadas
│   ├── enem/         ← guia ENEM
│   └── VídeosK10.html ← Videoteca
├── .github/          ← automações (conteúdo detalhado: não confirmado)
├── .nojekyll  404.html  _redirects  _headers  robots.txt  sitemap.xml
└── README.md         ← este README geral
```

Endereços antigos de cursos → `/#cursos`; `/enem/` → `/projetos/enem/`;
chat e tools → `PROJETOS-MATEMATICO10`. Ao mover/apagar página, atualizar na
mesma leva: links internos, canonical, sitemap, `_redirects`, mapa do
`404.html` **e este README**.

### 3.1 Central de Estudos (`projetos/B/`)
- **O que é:** trilhas/temas de estudo (ex.: `B/01/`), com questões,
  gabarito comentado, vídeos e busca; produção em massa pelas IAs da equipe.
- **Como é ativada:** aluno abre a Central/busca na home → página estática
  do tema carrega (HTML/CSS/JS) → questões corrigidas no navegador.
- **Passo a passo da produção:** tema sai da fila (§8) → IA dona produz o
  lote (JSON/HTML) → verificador (§3.2) → revisão → commit na main →
  Cloudflare Pages publica → conferir ao vivo.
- **Erros possíveis:** tema duplicado ou de outra conta (dono único);
  gabarito errado; link/ canonical quebrado ao mover; sitemap desatualizado;
  **pasta enchendo:** não há criação automática de pasta nova confirmada na
  Central — volume novo (ex.: novo `B/NN/`) é decisão manual de Paulo/
  coordenação (**não confirmado** se algum script cria sozinho).

### 3.2 Verificador de tema (`programa/verificador_tema.py`)
- **Onde fica:** neste repo, `programa/` (o start-here dizia que não estava
  no repo Dragonfly — certo: está aqui). Tem testes em `programa/`.
- **Como é ativado:** manualmente/CI antes de publicar lote de temas
  (gatilho exato de CI: **não confirmado**).
- **Passo a passo:** recebe o tema/lote → confere estrutura, campos e
  regras do padrão → aponta erros → só publica sem erro.
- **Erros possíveis:** rodar versão velha; tema passar no verificador e
  mesmo assim ter erro de conteúdo (revisão humana/IA continua obrigatória).

## 4. Dragonfly — central + 14 disciplinas

Base cadastrada: https://d-fly.pages.dev/start-here (handover p/ qualquer
IA) + README de `andradepsa/dragonfly`. **Conferência:** o start-here está
certo na arquitetura, mas **desatualizado** em: contagens (falava 12
artigos em 20/12), GLM (cancelado 21/12), Portuguese/English (22/12),
Resolver novo (dgfly.pages.dev) e verificador (fica no MATEMATICO10).
Falta acrescentar lá o que este README registra — só com ordem de Paulo.

- **Central (`dragonfly`):** hub que reúne as disciplinas, busca e páginas
  institucionais (start-here, about, privacy, terms — conforme README
  central). Publica em d-fly.pages.dev (Cloudflare Pages).
- **Cada disciplina:** repo próprio, site próprio `*.pages.dev`, artigos
  com identificador permanente (§5), inbox de entrada e gerador de páginas.
- **Amostra conferida (`dragonfly-mathematics`):** `inbox/` com ~500 itens
  aguardando (retrato 22/12), `scripts/`, `config.json`, README próprio.
- **Como um artigo entra (passo a passo):** 1) artigo chega na `inbox/` da
  disciplina; 2) script processa/valida; 3) recebe identificador (§5);
  4) gera a página HTML; 5) commit na main; 6) Cloudflare publica;
  7) conferir ao vivo e atualizar README/contagens.
- **Erros possíveis:** inbox acumulando sem processar; artigo duplicado;
  identificador repetido/colisão; página gerada sem entrar no índice/busca
  da central; disciplina nova sem cadastro na central.
- **Pasta enchendo:** pelo README central, ao aproximar de ~1 GB o repo da
  disciplina ganha volume novo **manual**: ajustar `config.json` e rodar
  `generate_projects` — **não é automático**; se ninguém fizer, a pasta
  enche e o push/publicação pode falhar. Quem monitora o tamanho:
  **não confirmado**.

## 5. Identificador permanente (Dragonfly/Resolver)

- **O que é:** código curto e permanente de cada artigo/URL (ex.: padrão
  de código do Resolver, §6), para citar sem depender do endereço.
- **Quando/como é ativado:** na entrada/publicação do artigo ou no cadastro
  de uma URL no Resolver — nunca muda depois de emitido.
- **Passo a passo:** 1) item novo entra; 2) sistema gera o próximo código
  livre; 3) código + URL/artigo são gravados juntos; 4) quem recebe o
  código resolve (§6) e cai no endereço atual, mesmo se a página mudar.
- **Erros possíveis:** código duplicado (dois itens, mesmo código) quebra a
  confiança — conferir unicidade antes de publicar; código emitido e
  depois apagado = link morto; trocar URL sem atualizar o cadastro =
  código apontando p/ lugar errado. Formato exato/contador por disciplina:
  seguir o README de cada repo; divergência aqui = **não confirmado**.

## 6. Dragonfly Resolver (`dragonfly-resolver` + dados + testes)

- **O que é:** "One Code for Every URL" — cada URL ganha 1 código curto;
  digitar o código abre a URL. Ao vivo: https://dgfly.pages.dev/
  (conferido: campo de código, botão Resolve, exemplos). App p/ Microsoft
  Store (descrição do repo; status na loja: **não confirmado**).
- **Como é ativado:** visitante digita/cola o código → Resolver procura o
  código nos dados → redireciona p/ a URL cadastrada. Cadastro de URL nova
  gera código novo (§5).
- **Dados:** repos `dragonfly-resolver-data-0002` (só código+URL; raiz
  conferida tinha só README) e testes `...-test-01/02`, `dragonfly-test`.
- **Pasta enchendo:** existe pasta 0002, ou seja, a numeração de pastas de
  dados já foi prevista; **se a virada p/ 0003 é automática ou manual:
  não confirmado** — não assumir; quando encher, Paulo/coordenação cria a
  próxima e registra aqui. Erro típico: código cadastrado numa pasta e o
  Resolver lendo outra = "código não encontrado".
- **Outros erros:** URL de destino fora do ar; código com erro de digitação;
  exemplo da home desatualizado.

## 7. Chat K10 (`chat`)

- **O que é:** mensagens, chamadas de voz e vídeo entre pessoas
  (descrição do repo; link na home do Matemático 10). Raiz conferida:
  `index.html`, `assets/`, README próprio.
- **Como é ativado:** usuário abre o Chat K10 → entra/identifica-se →
  conversa por texto ou inicia chamada de voz/vídeo (WebRTC no navegador;
  backend/sinalização detalhados: seguir README do repo, aqui **não
  confirmado**).
- **Erros possíveis:** permissão de câmera/microfone negada; chamada não
  conecta (rede/NAT); usuário offline. Chat/tools antigos redirecionam de
  MATEMATICO10 p/ PROJETOS-MATEMATICO10 — não confundir com este repo.

## 8. Filas (`filas-papers-questoes` + fila da Central)

- **O que é:** fila pública de papers/questões aguardando produção;
  repo com só `index.html` (sem README — criar só com ordem de Paulo).
- **Como é ativada:** item entra na fila → IA da equipe pega o lote e avisa
  (regra da doc. `00`) → produz → verificador → publica → item sai da fila.
- **Erros possíveis:** duas IAs pegarem o mesmo lote; item publicado e
  continuando na fila (duplicação); fila crescendo sem dono. **Pasta
  enchendo:** fila não cria pasta nova sozinha (**não confirmado** qualquer
  automação); esvaziar é produzir/publicar.

## 9. SENAC, PROJETOS-MATEMATICO10, w3id e testes

- **`SENAC`:** pastas por curso/UC (ex.: UCs e projetos conferidos na
  raiz), sem README. Ativação: material consultado/publicado manualmente.
  Finalidade detalhada e site ao vivo: **não confirmado**.
- **`PROJETOS-MATEMATICO10`:** projetos diversos + chat/tools antigos +
  `documentacao-equipe/` + instruções por IA. É a casa da documentação da
  equipe (§1); manter sincronizado com este README.
- **`w3id`:** fork do serviço de IDs permanentes w3id.org; relação atual
  com o identificador Dragonfly: **não confirmado** — não mexer sem ordem.
- **Testes** (`dragonfly-test`, `dragonfly-resolver-test-01/02`): só teste;
  nada de produção depende deles (**não confirmado** se algum link vivo
  aponta p/ eles).

## 10. Publicação, conferência e erros gerais

1. Commit/push na `main` → Cloudflare Pages publica (Matemático 10,
   Dragonfly e disciplinas; bindings/contas Cloudflare detalhados no
   start-here, não reconferidos aqui = **não confirmado**).
2. Depois de publicar: abrir ao vivo, conferir a página alterada e um link
   antigo (redirect), e registrar no README.
3. Erros gerais: publicar sem atualizar README (proibido, §topo); mexer no
   que funciona sem ordem; apagar/mover sem redirect; contagem velha em
   página institucional; segredo/token em repo público (nunca).
4. Pasta/repo enchendo em qualquer projeto: **não há criação automática
   de pasta nova confirmada em nenhum deles** — a virada (volume da
   disciplina ~1 GB, pasta de dados 0003, novo `B/NN/`) é manual, com
   registro neste README antes/depois.

## 11. Não confirmado (resumo p/ Paulo decidir/conferir)

- GLM continua na Central ou foi cancelado também lá?
- Codex: função atual fora do Dragonfly?
- Virada de pasta de dados do Resolver (0003): automática ou manual?
- Quem monitora tamanho dos repos das disciplinas (~1 GB)?
- Status do app Resolver na Microsoft Store; backend do Chat K10;
  finalidade/site do SENAC; uso atual do fork w3id; gatilho de CI do
  verificador; conteúdo detalhado de `.github/` deste repo.
- Cada disciplina além da amostra Mathematics: estrutura igual é o padrão
  registrado, conferência individual completa pendente.

---
*Atualizado em 22/12/2026 a partir do levantamento completo pedido por
Paulo (start-here + README do Dragonfly + código real dos 29 repos + sites
ao vivo). Só este README foi alterado nesta leva.*


Raiz também conferida: `entrar.html`, `formacao.html`, `registro-central.html`, `teste-impeccable.html` e `entrada-json/publicar-json.yml` (workflow de publicação via JSON; gatilho detalhado: **não confirmado** — ler o arquivo antes de usar). Erro possível: publicar JSON fora do padrão sem passar pelo verificador.
