# Indexador Dragonfly não ativou — Literatura 44

Data/horário: 2026-12-22 20:20 America/Sao_Paulo

## Entrada
- Literatura publish #14, 2026-12-22 19:42, approved=44, rejected=3 (run 51189347607).
- Literatura publish #15, 20:00, approved=0, rejected=0 (run 51192560156); os 44 já estavam publicados.
- Central sync-central ativo; última rodada antes da correção: #55, 19:43, sucesso. Check-central ativo (#17, 20:01, falha do verificador, sem relação com o disparo).

## Saída / erro exato
- #14: passo `Verify codes are valid` falhou: `Process completed with exit code 1.`
- Passo seguinte `Notify central index` foi pulado (skipped), sem HTTP: no workflow publish-articles.yml ele tem `if: success() && steps.publish.outputs.approved != '0'`.
- #15: Notify rodou e imprimiu `APPROVED=0; NAO CHAMOU O INDEXADOR`, sem HTTP, porque approved era 0 naquela rodada.
- Logo, nenhuma rodada nova de sync-central nasceu a partir da publicação dos 44.

## Ação (sem alterar programa)
- Disparo manual único de sync-central #56, 20:15-20:16, sucesso (run 51195428241).
- Total indexado: 6390 -> 6713 (+323; inclui backlog de outras disciplinas além dos 44 de Literatura).
- Commit central: 1a5b399 `Dragonfly central sync: register new papers and codes`.

## Pendência sugerida (não aplicada)
- Revisar a ordem/condição: Notify após Verify com `if: success()` faz falha de verificação bloquear o aviso mesmo com artigos já commitados/publicados; e rodada posterior com approved=0 não reavisa. Correção de programa não foi feita nesta rodada, conforme instrução de não alterar sem provar causa — causa provada acima, aguardando decisão.
