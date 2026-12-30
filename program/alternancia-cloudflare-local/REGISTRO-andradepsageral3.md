# Alternância aplicada — andradepsageral3@gmail.com

2026-12-30 16:21 America/Sao_Paulo · ordem direta de Paulo (aplica alternância central, passo a064ee62)

- Worker `dragonfly-buffer-geral3` ganhou rotas autenticadas `/containers`, `/download-container`, `/delete-container`, restritas a packs `top0g3-` no KV, sem tocar D1 (cota leitura estourada até 21h) nem estoque waiting indexado. Deploy 200, cron */5 200.
- Teste 1 container: `top0g3-0001`, 28 papers íntegros, added 28 (reativados de `transfer` com payload corrigido), segunda passagem duplicates 28, delete 200, download após delete 404.
- Leva 5: `top0g3-0002` a `0006`, 250 papers, added 250, delete 200 (0002 download pós-delete ainda 200 por consistência eventual KV, lista já aponta 0007).
- Spool novo aprovado TOP0 vai só TOP1 local (`top1_spool.py`), nunca Cloudflare: 6 packs, 261 papers, added 261, invalid 0. Vigias religados chamando TOP1 + leva 5 quando fila local < 200.
- Fila local waiting 539, sent 17.016. Postador local tentou janela: relay HTTP 503 "banco do limite indisponivel (contador)" — D1 desta conta estourado, volta 21h -03, nada duplicado. Buffer Cloudflare idem até 21h. Teto 40/5 total: mesmo submitter nos dois.
- Correção parte geral3 rodando 36 frentes: feitos 14.916/23.744, corrigidos 11.169, falhas 3.747 p/ 2º passe.
- Restam no KV packs top0g3 aguardando leva: 233-6=227 packs (10.774-278=10.496 papers). Sent não é publicado. Ganho R$ 0.

Assinatura: andradepsageral3@gmail.com
