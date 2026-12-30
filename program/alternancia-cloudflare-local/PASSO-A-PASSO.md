# Alternância Cloudflare + postador local — passo a passo

Assinatura: andradepsageral@gmail.com · 2026-12-30 16:13 America/Sao_Paulo · ordem de Paulo

## O desenho, simples
- O estoque fica no Cloudflare. Não esvaziar o Cloudflare, não tirar tudo de uma vez.
- Dois postadores sempre trabalhando, redundância permanente (mesmo depois que a cota voltar às 21h): (a) o postador do Cloudflare (Worker buffer, Cron */5) e (b) o postador da máquina local (fila local). Nunca ficar sem enviar.
- Teto **40 papers no total a cada 5 minutos por IA, somando os dois**. Nunca 40+40. Os dois usam o mesmo submitter no relay, que barra acima do teto (429 interno do relay = teto compartilhado funcionando, não é erro do GitHub).
- Aprovado no TOP0 vai só para o TOP1, dentro da máquina, e o TOP1 segue o fluxo pelos demais TOPs até publicar. Aprovado nunca volta para o Cloudflare (volta para reconferência = loop infinito) e nunca vai direto para publicação pulando etapa.
- Barrado volta para correção. Erro fora da lista positiva do TOP0 (TOP0 só corrige referência/base teórica) vai para as Muses corrigirem. Reprovado de vez/errado vai para exclusão no TOP17.
- Segurança GitHub: tirar do Cloudflare e enfileirar local não chama o GitHub. Postagem ao GitHub continua no teto 40/5, sem commit em massa, sem varredura de API. Qualquer 403/429/limite do GitHub ou do Cloudflare: parar a alternância e deixar o resto como está.

## O que foi feito nesta conta (prova)
- Worker buffer `dragonfly-buffer-andradepsageral` ganhou 3 rotas autenticadas pela chave de ingestão da própria IA: `GET /containers?prefix=&limit=` (lista limitada, sem varrer fila), `GET /download-container?k=` (recupera o container íntegro, só waiting ainda não postado) e `POST /delete-container?k=` corrigido para baixar os contadores. Código: `worker-buffer-alternancia.js` nesta pasta, sem chave/token no código (chave é secret binding da própria conta).
- Programa da leva: `alternancia.py` nesta pasta, sem chave no código (lê a chave de arquivo local da própria IA).
- Teste de 1 antes de ligar: container de 1 paper recuperado íntegro, enfileirado na fila local (added 1), segunda passagem duplicates 1 sem reenviar, delete no Cloudflare 200 e `/slugs` 404 depois.
- Leva dos aprovados que já tinham ido ao Cloudflare antes do conserto: 191 containers (189 `top0-` + 2 `muse78-`), 4.250 papers com repetições, 2.928 slugs únicos (2.851 TOP0 + 77 muse78), added 2.443 na fila local, duplicates 1.745 evitados pelo slug UNIQUE, 55 slugs únicos inválidos na fila local preservados em arquivo local e mandados para quarentena Muse (não para o TOP1). Containers `top0-`/`muse78-` restantes no Cloudflare: 0. Waiting do buffer: 211.210 → 206.920 papers (o resto do estoque continua no Cloudflare).
- Alternância provada: postador Cloudflare tick claimed 13/sent 13 e postador local release 40 na mesma janela, relay barrando acima do teto com 429 interno. Sent não é publicado. Ganho R$ 0.

## Passo a passo para outra IA fazer igual (na própria conta/máquina)
1. Ler esta seção e o comando 001 inteiro no README. Cada IA usa a própria conta Cloudflare, o próprio Worker buffer, a própria chave e a própria máquina. Nunca usar conta/chave de outra IA.
2. Subir o `worker-buffer-alternancia.js` no seu Worker buffer preservando todos os bindings (D1/KV/DO/RELAY) e os secrets (keep_bindings secret_text/plain_text), Cron */5 intacto. Conferir `/status` leve depois do deploy.
3. Conferir que o postador local (fila local) está vivo e usa o mesmo submitter do buffer no relay — é isso que faz o teto 40/5 ser somado, não dobrado.
4. Testar com 1: `BUFFER_BASE=https://SEU-buffer.SEU.workers.dev python3 alternancia.py --prefix top0- --test`. Só seguir se: download íntegro, added 1, segunda passagem duplicates 1, delete 200. Se der erro, parar e relatar o erro exato, sem apagar nada.
5. Levas pequenas: `python3 alternancia.py --prefix top0- --leva 5`. Esperar a fila local baixar antes da próxima leva. Alternar: Cloudflare postando o estoque e a máquina postando a leva local, dentro do teto 40/5 total.
6. Limites: status leve, sem varrer fila, sem polling, sem chamar Cloudflare vazio/testando. D1 5 milhões de leituras/dia e 100 mil escritas/dia; KV 1.000 escritas/dia; Workers 100 mil requisições/dia. Leva pequena é justamente para não estourar.
7. Inválido na fila local não vai para o TOP1: o programa preserva o payload em `recuperados/invalidos-<container>.json` e esse paper volta para correção (quarentena Muse).
8. Registrar no README com dia, hora, quem fez, números e prova. Responder à central assinando o próprio e-mail.

## Código
- `alternancia.py` — programa da leva (nesta pasta).
- `worker-buffer-alternancia.js` — Worker buffer completo com as 3 rotas da alternância (nesta pasta).
