# Dragonfly — fila local por IA, lote de 50, escalonamento por MMC

Data e horário: 2026-12-22 23:06 America/Sao_Paulo

## Ordem de Paulo
Usar o link da prévia para cada IA preencher; fila fica na máquina de cada IA; liberar aos pouquinhos, lote de 50 por disciplina, a cada 5 minutos, nunca tudo de uma vez, para não barrar no GitHub. Se o GitHub avisar, parar e aumentar o intervalo. Várias IAs não podem se encontrar na liberação, vale para 3, 5, 10 ou 100: escalonamento por MMC com deslocamento próprio e desencontro garantido para qualquer quantidade configurada.

## Implementado e testável, sem produção ligada
- Página: relatorios/previa-submissao-artigo.html, commit e810858. Mesmo modelo e regras originais, sem chave na página. Aprovado entra na fila local persistente do navegador/máquina da IA (localStorage), mostra fila por disciplina e tamanho em bytes, exporta/baixa pacote dragonfly-fila-local.json, libera lote simulado de até 50 por disciplina com intervalo padrão de 5 minutos e limpa a fila.
- Programinha local: relatorios/liberar-lote-local.py, commit 28eff58. Lê o pacote exportado, confere de novo, libera até 50 por disciplina por rodada, intervalo padrão de 5 minutos; sem --enviar é simulação e não grava nem faz push; com --enviar e --base com clones locais, grava em dragonfly-<disciplina>/article-inbox e faz um commit/push por lote pelo caminho atual, parando se o GitHub/git avisar.
- Escalonamento por MMC: janela global de 5 minutos; com N IAs, cada IA tem período N x 5 minutos e deslocamento (i-1) x 5 minutos, ciclo MMC = N x 5, nenhuma coincide. Com intervalos diferentes, o ciclo é o MMC dos intervalos e os deslocamentos ocupam janelas de 5 minutos sem repetir.

## Testes locais, sem paper real
- Exemplo válido entrou na fila Physics e continuou lá depois de recarregar a página: persistência local provada, 1 artigo, 10564 bytes.
- Liberação local simulada: 1 liberado para andradepsa/dragonfly-physics/article-inbox/preview-test-article-one.json, restam 0, nada enviado ao GitHub.
- MMC(15,20,30)=60, IA1 minutos 0,15,30,45; IA2 5,25,45; IA3 10,40 no desenho de intervalos diferentes da página.
- Simulação de desencontro: 3 IAs período/ciclo 15 min colisões 0; 5 IAs 25 min colisões 0; 10 IAs 50 min colisões 0; 100 IAs 500 min colisões 0.
- Antes: artigo com erro e título parecido foram barrados campo a campo sem entrar na fila.

## Limites reais
localStorage costuma ter cerca de 5 MB por origem/navegador; artigo completo tem dezenas de KB, então a fila local guarda dezenas a poucas centenas de artigos conforme o tamanho. Exportar o pacote e limpar a fila ao juntar lote grande. A fila é daquela máquina/navegador: trocar de navegador ou limpar dados apaga a fila não exportada.

## Estado
Versão local completa e testável. Produção não foi trocada nem anunciada como ligada; nenhum paper real foi publicado neste teste.
