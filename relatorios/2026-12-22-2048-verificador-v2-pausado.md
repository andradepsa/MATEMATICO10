# Verificador v2 + pausa — 2026-12-22 20:48 America/Sao_Paulo

## Entrada
Ordem de Paulo: remodelar verificador segunda versão com relatório de erros em arquivo em program/, completo/rigoroso (página, JSON, PDF, LaTeX, indexador), testar local primeiro em lotes de 10, depois nuvem; indexador primeiro, verificador só depois da página indexada; primeira rodada verifica tudo, depois só novo/alterado/falho; pausar check-central agora, indexador continua ativo.

## Saída
- Teste local (Python no navegador, lote sintético de 10): LOCAL_OK, relatório JSON/MD gerado.
- check_central.py v2 commit 5c749d2 + workflow d4ae2e7: gera program/check_central_relatorio.json e program/check_central_relatorio.md com data/hora America/Sao_Paulo, entrada, saída/resumo, prova, erro exato por página e categorias pagina/json/pdf/latex/indexador no JSON. Workflow salva estado+relatório.
- Rodada nuvem lote 10 (#18, 20:44, self-test, sem auto-fix): 0/10 passaram, 10 falharam, restantes 3878; relatório commitado em program/ (07db2d9). Erro dominante: página caindo na home (title mismatch, canonical home, sem Abstract/References, sem PDF/LaTeX) — rota descartada por Paulo, não retomada.
- Correção url vazia no relatório commitada depois, sem reativar verificador.

## Prova / pausa
- check-central PAUSADO 20:47: página do workflow mostra 'This workflow is disabled manually.' e botão Enable workflow. https://github.com/andradepsa/dragonfly/actions/workflows/check-central.yml
- Indexador sync-central ATIVO: botão Run workflow, última #56 20:15 sucesso. https://github.com/andradepsa/dragonfly/actions/workflows/sync-central.yml
- Relatório: https://github.com/andradepsa/dragonfly/blob/main/program/check_central_relatorio.md

## Erro / pendência
Páginas conferidas caem na home; verificador fica pausado até ordem de Paulo. Primeira rodada completa segue em lotes de 10 pela fila de restantes; depois só novo/alterado/falho/velho, conforme estado.
