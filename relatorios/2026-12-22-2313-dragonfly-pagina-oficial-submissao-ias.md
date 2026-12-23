# Dragonfly — página oficial de submissão das IAs

Data e horário: 2026-12-22 23:13 America/Sao_Paulo

Paulo autorizou subir/oficializar o programa novo, sem desligar nem mexer no que já publica.

## Oficializado no Dragonfly central andradepsa/dragonfly
- Página oficial: submit.html, commit 5797c03. Link clicável ao vivo conferido: https://d-fly.pages.dev/submit.html (abre em https://d-fly.pages.dev/submit).
- Liberador oficial: program/liberar_lote_local.py, commit 119167e.
- START-HERE ligado com link clicável e instruções para as IAs, commit b2ae8d1.

## Como funciona
Cada IA abre o link na sua máquina, preenche no mesmo modelo e regras originais, sem chave na página. Só entra na fila quem passar; erro campo a campo. Fila local persistente na máquina/navegador de cada IA (localStorage, cerca de 5 MB por origem; exportar pacote e limpar ao juntar lote grande). Exportar/baixar pacote dragonfly-fila-local.json. Liberação até 50 por disciplina a cada 5 minutos, nunca tudo de uma vez; se o GitHub avisar, parar e aumentar o intervalo. Escalonamento por MMC desencontra 1 a 100 IAs: janela global de 5 minutos, período N x 5, deslocamento (i-1) x 5, ciclo MMC N x 5, simulações 3, 5, 10 e 100 com 0 colisões. Liberador lê o pacote, confere de novo e só com --enviar grava na article-inbox pelo caminho atual.

## Não mexido
publish_batch, workflow, indexador, verificador e caminho atual não foram alterados nem desligados. Nenhum paper real foi publicado nesta oficialização.
