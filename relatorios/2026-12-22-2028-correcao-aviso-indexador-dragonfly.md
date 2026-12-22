# Correção do aviso ao indexador Dragonfly

Data/horário: 2026-12-22 20:28 America/Sao_Paulo

Ordem de Paulo: NÃO indexar manualmente, NÃO disparar sync-central, NÃO publicar lote para testar. Só arrumar o aviso; próximo documento que cair testa sozinho.

## Causa (provada antes)
Literatura publish #14 aprovou 44, `Verify codes are valid` falhou (exit code 1) e `Notify central index` com `if: success()` foi pulado, sem HTTP. Rodada seguinte approved=0 não reavisou (script não chama quando approved=0).

## Correção pontual (1 linha)
Arquivo: `andradepsa/dragonfly/.github/workflows/publish-articles.yml`, passo `Notify central indexer (article published)`, linha 124.

Antes: `if: success()`
Depois: `if: ${{ !cancelled() }} # 2026-12-22 20:25 America/Sao_Paulo: aviso mesmo se Verify falhar (approved!=0)`

O script do passo já lê approved de `reports/latest-report.json` e não chama o indexador quando approved=0; com `!cancelled()`, falha posterior do Verify não pula mais o aviso quando approved != 0. Resto do workflow intacto (inclusive Notify Resolver). Diff conferido no editor: 1 linha alterada, sem erro de sintaxe apontado.

Commit central: `5a095af` — `fix: Notify central indexer roda mesmo se Verify falhar - 2026-12-22 20:25 America/Sao_Paulo`.

## Prova / não-disparo
- Arquivo no main, linha 124 com `!cancelled()`: https://github.com/andradepsa/dragonfly/blob/main/.github/workflows/publish-articles.yml
- Sync-central segue com 56 rodadas (última #56 anterior); nenhum disparo novo nesta correção.
- Nenhum lote publicado para testar.
