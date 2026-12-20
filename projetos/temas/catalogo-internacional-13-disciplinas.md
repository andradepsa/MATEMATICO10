# Catálogo internacional ampliado — 13 disciplinas (BNCC + internacionais)

Arquivo: `catalogo-internacional-13-disciplinas.json` (catálogo externo do gerador).
593 variantes novas válidas após anti-repetição rigorosa contra sitemap (4.624 URLs),
histórico (8.700 slugs), reservas e entre catálogos: 63 semelhantes foram removidas, 0 barradas na conferência final.

## Contagem válida por disciplina
Física 64 · Química 64 · Português 46 · Sociologia 46 · Matemática 45 · Inglês 43 ·
Filosofia 43 · Literatura 42 · Geografia 41 · Biologia 41 · Informática 41 ·
Conhecimentos Gerais 40 · História 37. Total: 593 temas (5.930 questões em páginas de 10).

## Catálogos internacionais que entraram (sempre mapeados a código BNCC real)
- UNESCO ODS 4 (meta 4.7 educação para desenvolvimento sustentável e cidadania global) e ODS temáticos (3, 6, 7, 12, 13, 14, 15).
- OCDE PISA: Ciências, Matemática, Leitura e Competência Global; OCDE Learning Compass 2030.
- TIMSS: Matemática e Ciências.
- PIRLS: Leitura (Português, Literatura, Inglês).
- CEFR/QECR: Inglês, níveis A2/B1/B2 por variante.
- ICDL: Computer Essentials, Online Essentials, Word Processing, Spreadsheets, Presentation, IT Security, Online Collaboration (Informática).
- DigComp 2.2: áreas 1–5 numeradas (Informática).
- ISCED (UNESCO): nível 3 = Ensino Médio (todas); nível 2 quando EF anos finais.
Internacional é complemento: tema só entra com habilidade BNCC correspondente. Código inventado reprova.

## Como usar (histórico obrigatório — produzido não volta)
1. Semear o histórico com o site atual antes de gerar:
   `python3 gerar_temas_bncc.py --semear-historico --sitemap ../../sitemap.xml --quantidade 0`
2. Gerar com o catálogo ampliado (exemplo Física, 10 temas):
   `python3 gerar_temas_bncc.py --habilidades catalogo-internacional-13-disciplinas.json --disciplina Física --quantidade 10`
3. NUNCA usar `--sem-registrar` em produção: sem essa flag, todo tema gerado é
   gravado em `historico-temas-gerados.json` e bloqueado nas rodadas seguintes
   (slug, semelhança e chave disciplina+código+objeto+recorte).
4. Depois de gerar/produzir, commitar `historico-temas-gerados.json` atualizado
   junto, para nenhuma IA repetir tema já produzido. Tema publicado também entra
   pelo `--semear-historico` (sitemap) — dupla trava.
5. Reserva em `entrada-json/reservas.md` continua obrigatória antes de produzir;
   tema reservado/publicado não se produz de novo.
