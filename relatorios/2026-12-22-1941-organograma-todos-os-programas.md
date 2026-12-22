# Organograma — todos os programas estão? Conferência e completamento

- Dia/horário: 2026-12-22 19:40–19:41 America/Sao_Paulo (início da conferência 19:40; commit do organograma 19:41).
- Regra dura de fechamento: só fecha com dia/horário, entrada, saída e prova ao vivo com link ?v= novo.

## Entrada
Pergunta do Paulo: todos os programas estão no organograma — programa de indexação, verificador de identificador e todos os programas? Organograma padrão: https://andradepsa.github.io/MATEMATICO10/relatorios/ conferido contra os programas reais: MATEMATICO10/programa/ + workflows; dragonfly/program/ (20 .py + vendor/json_repair) + workflows + _worker.js/game.js/reader-map.js/stats.js; disciplinas dragonfly-*/.github/workflows/publish-articles.yml (amostra conferida: dragonfly-mathematics); dragonfly-resolver/program/ + workflows.

## Resposta
NÃO estavam todos. Já estava: seções 1–13 (projetos, filas, disciplinas, Resolver, fluxo, provas) e, na seção 13, um parágrafo citando indexador e verificador — sem ficha. Faltava: ficha programa por programa de todos os programas.

## O que entrou (sem refazer o padrão)
Seção 14 em relatorios/index.html (commit 3187741, 2026-12-22 19:41 -03), 42 fichas em 5 grupos, cada uma com nome, função, entrada, saída, erro, próximo passo e dia/horário; onde fica e como ativa no cabeçalho do grupo:
- A. Matemático 10/Central: matematico10_programa.py, gerador_json.py, validar_json.py, auditoria_programa.py, importar_pacote.py, criar_repo_fila.py, publicar_tudo.py + workflows publicar-json/atualizar-questoes/gerar-exercicios.
- B. Dragonfly Central motor: sync_central.py (PROGRAMA DE INDEXAÇÃO), verify_code.py (VERIFICADOR DE IDENTIFICADOR), central_codes.py, export_codes.py, check_central.py, audit.py, common.py, generate_article.py, generate_projects.py, generate_showcase.py, github_api.py, glm_bridge.py, import_central.py, paper_template.py, pre_test_article.py, publish_batch.py, quality_check.py, tests.py, verify_publication.py, vigia_compilador.py, vendor/json_repair.
- C. Central workflows/site: sync-central.yml, check-central.yml, publish-articles.yml, central-codes.yml, audit.yml, vigia-compilador.yml, _worker.js, game.js, reader-map.js, stats.js.
- D. Disciplinas (14): publish-articles.yml chamador fino em cada uma, avisando o indexador.
- E. Resolver: resolver.py, sync-data.py, worker.js, test_resolver.py, test_adversarial.py, test_github_rollover.py, test_worker.mjs, sync-data.yml, test-rollover.yml.

## Saída
- relatorios/index.html atualizado sobre o padrão (seção 14 acrescentada; nada removido).
- relatorios/README-COMPLETO.md atualizado com esta conferência e dia/horário.
- Este relatório em relatorios/.

## Prova
Link ao vivo com ?v= novo: https://andradepsa.github.io/MATEMATICO10/relatorios/?v=20261222-1941 — abrir e buscar '14. Todos os programas', 'PROGRAMA DE INDEXAÇÃO' e 'VERIFICADOR DE IDENTIFICADOR'.

## Correção 2026-12-22 19:43 America/Sao_Paulo
Grupo A corrigido com os nomes reais de MATEMATICO10/programa/ conferidos no README-COMPLETO: automatico.py, cronometro_github.py, gerar_pagina.py, ponte_email.py, pre_teste.py, publicar_lote.py, verificador_tema.py + workflow único publicar-json.yml (commit 723491c). Vale esta lista; a lista do grupo A acima fica substituída. Prova final: https://andradepsa.github.io/MATEMATICO10/relatorios/?v=20261222-1943
