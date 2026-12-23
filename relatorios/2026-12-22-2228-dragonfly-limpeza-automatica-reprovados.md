# Dragonfly — limpeza automática de reprovados

Data e horário: 2026-12-22 22:28 America/Sao_Paulo

## Ordem de Paulo
Não é IA apagando na mão. Criar sisteminha automático que apaga os que dão erro. Exclusão manual cancelada antes de começar; nada foi apagado manualmente.

## Causa provada
No programa central andradepsa/dragonfly/program/publish_batch.py, só os aprovados saíam da article-inbox no fim da rodada. Reprovado entrava no latest-report.json com o erro exato, mas o JSON ficava na pasta e acumulava (ex.: Literature #17 reprovou 63 e eles ficaram entre mais de 200 arquivos).

## Teste local primeiro
Teste local aprovado antes de subir: deleted 1; remaining approved.json, deferred.json, latest-report.json, new.json, sobra.json. Só o reprovado some; aprovado, deferred, paper novo não processado e sobra sem prova no relatório ficam; relatório fica.

## Correção mínima, só no central
Arquivo: andradepsa/dragonfly/program/publish_batch.py
Commit: b6dbd2b (2026-12-22 22:28 America/Sao_Paulo)
Depois que latest-report.json com o erro exato é gravado e das travas de erro, o mesmo programa apaga automaticamente só o JSON confirmado reprovado neste relatório, que não esteja entre os aprovados e que exista na article-inbox, e imprime quantos apagou. A gravação da rodada usa git add -A, então a exclusão entra no commit automático. Nenhuma das 14 disciplinas foi mexida.

## Estado separado
- Código corrigido: sim.
- Código subido: sim, commit b6dbd2b no central.
- Verificação: pendente. Falta rodada natural depois das 22:28 provando reprovado apagado automaticamente, relatório mantido, aprovado/deferred/novo intactos. Não disparar publicação manualmente para provar.
