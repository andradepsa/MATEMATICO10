# Correcao Dragonfly: publicar sobre a main mais recente

Data e horario: 22/12/2026, 21:52 America/Sao_Paulo.

## Entrada (causa provada)
Philosophy: push bcab7d0 (Add 26 lote7, 21:36) fez nascer a rodada Publish #49. Ela publicou sobre o SHA do evento enquanto a main avancou com 111f39b publicando artigos sobrepostos; o passo Commit published articles falhou com conflito add/add e exit 1, deixando 56 arquivos em article-inbox sem rodada nova (sem schedule nem retry).

## Teste local (antes de subir)
TESTE LOCAL APROVADO. Base velha do evento 198d7d7; base usada com ref main 3cf8914; paper-a ja publicado na main atual, fora da entrada, nao duplicou; publicados novos: paper-b; reprovados mantidos: paper-rejected; articles finais: paper-a, paper-b; inbox final: paper-rejected.json; conflito: nenhum; duplicado: nenhum.

## Saida (correcao subida)
Commit e39c94a em andradepsa/dragonfly, arquivo .github/workflows/publish-articles.yml, uma linha: primeiro checkout do job publish com ref: main. Workflow central reutilizavel; as 14 disciplinas nao mudaram. Nada publicado por conta propria, nenhuma publicacao disparada manualmente, nenhum reprovado excluido.

## Ainda falta provar
Prova real e a proxima rodada natural: rodada que esperou na fila publicar sobre a main mais recente sem conflito add/add. Philosophy segue parada com 56 arquivos ate um push novo ou chamada natural; nao foi disparada manualmente para provar.
