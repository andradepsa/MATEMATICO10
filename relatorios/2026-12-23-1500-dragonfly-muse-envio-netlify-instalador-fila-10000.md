# Dragonfly — envio Netlify, instalador e fila 10000

Data/hora: 2026-12-23 15:00 America/Sao_Paulo.

- So Cloudflare e Netlify. Expansao futura para mais fontes gratis anotada, nao feita.
- Netlify teste: https://d-fly-teste-envio.netlify.app/submit.html ; ping configured:true; teste seco invalido HTTP 422 campo a campo; valido HTTP 200 quality 87.5.
- Paper pronto/repetido enviado pelo teste: slug netlify-real-test-20261223, HTTP 201, article-inbox dragonfly-physics commit fa8d5dd; publicador run #77 na fila na hora do registro.
- Instalador: /instalar.html, manifest, service worker, fila IndexedDB no computador ate 10000, liberacao 50/5min; prova 10000/10000 apos fechar e reabrir, cota ~10GB neste navegador.
- Tela original producao intacta; na linha so dado da fila 1400->10000.
- Branch limpa linha-envio-20261223, PR #2, sem tocar _worker.js/_routes.json/publicador. Merge aguardando check Cloudflare Pages.
- Token nunca registrado.
