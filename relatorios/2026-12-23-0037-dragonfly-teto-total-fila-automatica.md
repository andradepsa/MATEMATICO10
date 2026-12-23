# Dragonfly: teto total de 50 papers e fila automática

Data e horário: 2026-12-23 00:37 a 00:49 America/Sao_Paulo.

## Entrada

Correções de Paulo em 2026-12-23 00:28, 00:33 e 00:34 America/Sao_Paulo. São 50 papers NO TOTAL a cada 5 minutos por IA, somando todas as disciplinas e dividindo os 50 entre elas. Se forem 2 disciplinas, dividir os 50 entre elas, por exemplo 25 e 25. Se forem 14 disciplinas, também dividir os 50 entre elas. Nunca 50 de cada disciplina, nunca 700 em cinco minutos, porque pode travar o GitHub. Usar programa novo com MMC e liberar aos poucos. Pessoal posta quanto quiser, o programa segura e cria a fila, sem a IA administrar a fila nem gastar token esperando. Enquanto a página estiver aberta no navegador, liberar automaticamente aos poucos, sem botão de confirmar e sem botão visível de atualizar, com gatilho escondido. Se fechar a página, para de liberar, porque funciona no navegador. Fazer local, testar, depois subir. Não subir código novo antes do teste local passar.

## Saída

- `andradepsa/dragonfly`, arquivo `submit.html`, commit `2f1fc7e`: cabeçalho, botão e liberador da página com teto de 50 papers no total a cada 5 minutos por IA, dividindo entre disciplinas, sem travessão no texto novo.
- `andradepsa/dragonfly`, arquivo `submit.html`, commit `9569cbf`: fila automática com gatilho escondido a cada 5 segundos enquanto a página estiver aberta, no máximo uma rodada por intervalo nunca menor que 5 minutos, botões de liberar e de calcular escalonamento escondidos, MMC recalcula ao digitar, liberados guardados no navegador para exportar, pacote exportado com artigos liberados e fila restante.
- `andradepsa/dragonfly`, arquivo `program/liberar_lote_local.py`, commit `c6c3a53`: liberador local com teto total, argumento `--total` com `--por-disciplina` como nome antigo do mesmo teto total, intervalo mínimo de 5 minutos.
- `andradepsa/MATEMATICO10`, `relatorios/README-COMPLETO.md`, commit `f381178`.
- `andradepsa/MATEMATICO10`, `relatorios/index.html` organograma geral, commit `21cb071`.
- `andradepsa/MATEMATICO10`, `relatorios/arvore-publicacao-dragonfly.html`, commit `074d329`.
- Página ao vivo: https://d-fly.pages.dev/submit.html

## Prova

Teste local antes de subir o código novo, em 2026-12-23 00:34 America/Sao_Paulo, passou: fila grande de 14 disciplinas com 100 papers cada, total 1400, uma janela libera 50 no total, com 8 disciplinas recebendo 4 e 6 recebendo 3, restando 1350, nunca 700. Com 2 disciplinas, 25 e 25. Com 1 disciplina, 50. Fila vazia, 0. Primeira janela libera, janela com 4 minutos bloqueia, janela com 5 minutos libera, intervalo menor que 5 minutos não fura o teto. MMC de intervalos 15, 20 e 30 minutos: base 15, efetivos 15, 30 e 30, ciclo 30. Mesmo teste repetido para a lógica do liberador local antes do commit dele, com o mesmo resultado.

Conferência ao vivo em 2026-12-23 00:35 a 00:49 America/Sao_Paulo: o cabeçalho novo do commit `2f1fc7e` já aparece em https://d-fly.pages.dev/submit.html com o texto 50 papers NO TOTAL a cada 5 minutos por IA, somando todas as disciplinas, 2 disciplinas 25 e 25, 14 disciplinas também dividir os 50, nunca 700. Erros campo a campo conferidos ao vivo com formulário vazio: slug, title, bncc, classification, abstract, keywords, sections, declarations, figures, tables, equations e references apontados um a um. A renovação da fila automática do commit `9569cbf` estava no repositório e aguardando o deploy aparecer na página ao vivo na última conferência das 00:49, com deploys concorrentes na fila do repositório. Não declarar a fila automática ao vivo antes de ver o texto de renovação e o botão de liberar escondido na página.

## Limite honesto

Fechou a página, para de liberar, porque a fila automática funciona no navegador aberto. A fila local tem limite de armazenamento do navegador, cerca de 5 MB por origem, então exportar o pacote e limpar a fila ao juntar lote grande. Sem chave na página. Publicador atual intacto. Nenhum paper real publicado. Nenhum workflow disparado por esta tarefa. Se o GitHub avisar, parar e aumentar o intervalo.
