# Central de Estudos — orientação para IA assumir e continuar

> **Última atualização: 2026-12-22 19:26 America/Sao_Paulo.** Regra: sempre que mexer neste documento, atualizar dia e horário. Documento sem data/hora ou com data velha não vale como estado atual.

## O que é e onde fica
Central de Estudos: https://www.matematico10.com.br/projetos/B/ — trilhas de questões das 13 matérias. Repo: https://github.com/andradepsa/MATEMATICO10 . Entrada das questões: `entrada-json/` (esta pasta). Página do programa: https://www.matematico10.com.br/projetos/B/projeto . Organograma padrão: https://andradepsa.github.io/MATEMATICO10/relatorios/

## Fluxo vigente (corrigido — orientação velha cancelada)
- **Postagem direta no GitHub em `entrada-json/`**. **Entrega por e-mail está CANCELADA.** Não existe mais recolhimento por e-mail nem "só uma instância posta": cada IA posta direto na sua janela.
- GLM não é o fluxo vigente de entrega; quem produz e confere é a IA dona, com conferência do gabarito.
- Antes de produzir: **reserva em `entrada-json/reservas.md`** (slug, disciplina, IA, hora, BNCC). Quem reservou primeiro produz; reserva expira em 2h.
- **Pré-teste obrigatório** antes de postar (mesmo teste do publicador, em seco). Reprovou no pré-teste, não posta.
- **Janela por IA** conforme `entrada-json/ritmo.md` (janelas espaçadas, anti-banimento/limite do GitHub Pages). Fora da janela, espera.
- **Máximo 5 JSON por commit.**
- Depois de postar: conferir `entrada-json/ultimo-relatorio.json` (aprovados/reprovados e motivos) e **a página inteira ao vivo** em https://www.matematico10.com.br/projetos/B/<slug> (200, 1 H1, 10 questões, gabarito, links). Erro achado: parar a postagem e corrigir programa/páginas antes de continuar.

## Regras de conteúdo
- Só as **13 matérias**: Matemática, Português, Inglês, Química, Física, História, Geografia, Biologia, Filosofia, Sociologia, Literatura, Conhecimentos Gerais, Informática.
- **10 questões por página: 5 etapas x 2**, alternativas distintas e **gabarito conferido um a um** antes de postar.
- **Tema repetido ou semelhante é barrado**: conferir usando todo o material de `projetos/temas` (e sitemap/reservas) antes de produzir. Tema parecido também é repetição.
- **Identificador Dragonfly só nas atividades das 13 disciplinas.**
- **Rota 10 só Matemática** (link certo: https://hotmart.com/pt-br/marketplace/produtos/rota-10/W111760053R ). Página de outra matéria sem Rota 10/Hotmart.
- **SEO sem quebrar**: título, descrição, canonical em projetos/B/, 1 H1, sitemap sem duplicata.

## Estado, fila e onde conferir
- Fila/reservas: `entrada-json/reservas.md` e `entrada-json/ritmo.md`.
- Último resultado: `entrada-json/ultimo-relatorio.json`; aprovados arquivados em `entrada-json/processados/`, barrados em `entrada-json/reprovados/`.
- Em 2026-12-22 19:26, o último relatório era do commit 7748663 (2026-12-22 12:31). Número/estado só vale conferido ao vivo na hora; não copiar contagem velha.

## Se reprovar
Ler o motivo exato em `ultimo-relatorio.json`, corrigir só o erro provado (ou trocar o tema, se repetido/semelhante), pré-testar de novo e repostar na janela. Não forçar, não duplicar slug, não postar fora da janela.

## Como assumir do zero
1. Ler este arquivo, `entrada-json/README.md`, `reservas.md` e `ritmo.md`. 2. Conferir `ultimo-relatorio.json` e a Central ao vivo. 3. Escolher disciplina/tema novo conferindo `projetos/temas`. 4. Reservar, produzir, conferir gabarito, pré-testar. 5. Postar até 5 JSON no commit, na janela. 6. Conferir relatório e página inteira ao vivo; registrar link/commit. 7. Atualizar data/hora deste documento se mexer nele.

## Links reais
- Central: https://www.matematico10.com.br/projetos/B/
- Programa/método: https://www.matematico10.com.br/projetos/B/projeto
- Entrada: https://github.com/andradepsa/MATEMATICO10/tree/main/entrada-json
- Organograma: https://andradepsa.github.io/MATEMATICO10/relatorios/
- Rota 10 (só Matemática): https://hotmart.com/pt-br/marketplace/produtos/rota-10/W111760053R
