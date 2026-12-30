# Subir tudo os 5GB — ccbuirapuru@gmail.com — 2026-12-30 00:26 -03

Ordem Paulo: SUBIR TUDO OS 5 GB guardado compactado Cloudflare repartido KV 950MB + 9 shards D1 450MB, sem duplicar, sem gastar, limites D1 5M read/100k written dia, KV writes 1000/dia, Workers 100k/dia, teto 40/5.

- Guardado: KV ~817,6MB gzip (~87 mil papers): fila ~782,6MB + spool corrigido 91 containers/4.306 papers/35,0MB, falha 0, lista KV conferida.
- Shards D1 9x450MB vazios hoje: D1 bloqueado ate reset 2026-12-30 21:00 -03 (read 5,98M/5M, written 273k/100k). KV writes ~599/1000, Workers ~853/100k.
- Falta paper aprovado p/ 5.000MB: ~4.182MB (~442 mil papers). Parte local restante 17.473 p/ corrigir (~165MB) leva a ~983MB; ainda faltam ~4.017MB (~425 mil) de producao nova/outras contas.
- Automatico: corretor 36 frentes religado, loop 15min guarda spool novo no KV ritmado 4 PUT/ciclo + vigia; pos-reset drena/indexa D1 UNIQUE sem duplicar, /store shards sob guardas, tick 40/5 pega guardado.
- Waiting 80.927 sent 1.864 (ultimo status). Sent != publicado. Ganho painel R$ 0.
