# Correcao Dragonfly: verificar codigo depois de avisar indexador e Resolver

Data e horario: 22/12/2026, 22:03 America/Sao_Paulo.

## Causa provada (Physics #54)
Aprovou 49, reprovou 1, gravou sem conflito, mas Verify Dragonfly codes resolve live falhou HTTP 503, registered false, varios codigos nao resolvendo, e Notify resolver sync foi pulado. Ordem antiga no central: Publish -> Commit -> Verify -> Notify central indexer -> Notify resolver sync if success(). Verificava antes de avisar o Resolver para sincronizar/cadastrar; se a verificacao falhava, o aviso era pulado: impasse. Conferencia ao vivo 22:00: resolvedor no ar, codigo antigo Dragonfly-OXNbbej56OdZ resolve; codigo novo Dragonfly-I1mwqV6OU43B retorna code not found. Nao era resolvedor fora do ar; era codigo nao cadastrado no Resolver.

## Teste local (antes de subir)
TESTE LOCAL APROVADO. Ordem antiga: verify False, sync False, resolve_final False. Ordem nova: indexer True, sync True, verify True, tentativa 1. Approved zero: sync False, resolve False.

## Correcao subida
Commit bf57a88 em andradepsa/dragonfly, arquivo .github/workflows/publish-articles.yml: Verify movido para depois de Notify central indexer e Notify resolver sync; aviso ao Resolver com !cancelled() em vez de success(); retries mantidos. So no central; disciplinas nao mudaram. Nada publicado por conta propria, nenhuma publicacao disparada manualmente, nenhum reprovado excluido.

## Codigo corrigido nao e correcao verificada
Falta provar em rodada natural depois das 22:03: entrada, publicacao, gravacao sem conflito, aviso ao indexador, indexacao, pagina, PDF, LaTeX, JSON, identificador cadastrado e resolvendo e verificador final.
