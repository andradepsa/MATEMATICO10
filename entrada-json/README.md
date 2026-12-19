# Entrada automática de questões (JSON)

Ordem de Paulo (2026-12-19): questão chegou, vai direto para o programa e já
posta, sem passar por IA, gastando o mínimo de token possível.

## Como entregar
Colocar o pacote aqui, nesta pasta, e dar push na `main`:
- `entrada-json/<nome>.json` (um JSON no schema do programa), ou
- `entrada-json/pacote-X-100.zip` (pacote de 10 JSON, o padrão da equipe).

Só isso. Ninguém precisa avisar, conferir nem postar na mão.

## O que o programa faz sozinho (GitHub Actions)
1. Valida cada JSON: schema completo, 5 etapas × 2 questões, 3 alternativas,
   resposta nas opções, BNCC, autor, SEO, CTA com UTM, padrão trilhas-v2.
2. Anti-repetição: slug/hash/título e **tema igual ou semelhante** a trilha
   existente = barrado, não publica.
3. Aprovado vira `projetos/B/<slug>.html`, entra no `sitemap.xml` e o commit
   publica o site.
4. Entrada arquivada em `processados/` (teve aprovado) ou `reprovados/`
   (só barrado), com motivos em `ultimo-relatorio.json`.

Tema conferido na listagem **antes** de produzir continua obrigatório:
pacote barrado é token jogado fora.
