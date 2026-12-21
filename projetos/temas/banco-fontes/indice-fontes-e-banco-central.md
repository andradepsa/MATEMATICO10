# Índice de fontes e do banco da Central

Uma página só para outra IA achar tudo rápido, sem duplicar arquivo grande que fica velho. Conferido em 2026-12-21.

## Nesta pasta (projetos/temas)

- `../catalogo-internacional-13-disciplinas.json` — catálogo de temas das 13 disciplinas mapeado à BNCC.
- `../catalogo-internacional-13-disciplinas-ampliado-20261221.json` — catálogo ampliado: 130 entradas, **977 variantes** (Física e Química 256 cada uma).
- `../gerar_temas_bncc.py` — programa gerador de temas a partir dos códigos BNCC.
- `../historico-temas-gerados.json` — histórico obrigatório: produziu, entra no histórico e não volta.
- `../verificador_tema.py` — verificador de tema repetido/parecido, **à parte, separado do programa de publicação**. Uso: `python3 verificador_tema.py sitemap.xml --slug meu-slug --titulo "Meu título"` (sai 1 se barrar, 0 se passar) ou com arquivo JSON de slug/titulo.
- `internacionais-com-codigo.md` — currículos internacionais com código tipo BNCC e como o código funciona.
- `cadernos-estaduais.md` — currículos/cadernos dos 26 estados + DF, com link oficial ou "não achei público verificado".
- `avaliacoes-nacionais-e-internacionais.md` — ENEM, SAEB, Encceja, ENADE, OBMEP, PISA, TIMSS, PIRLS, ICILS, TALIS, Cambridge, IB.
- `referencias-fortes.md` — só sites potentes: Google Acadêmico, SciELO, ERIC, PubMed, Crossref, OpenAlex e outros.

## Banco vivo da Central (apontar, não copiar)

Cópia dentro da pasta ficaria velha e geraria tema repetido. Usar sempre o original:

- Central de Estudos: https://www.matematico10.com.br/projetos/B/
- Sitemap (temas já publicados, entrada do verificador): https://www.matematico10.com.br/sitemap.xml
- Repositório: https://github.com/andradepsa/MATEMATICO10
- Pasta de entrada de questões: `entrada-json/` no repositório, com `reservas.md` (reservar antes) e `ultimo-relatorio.json` (conferir resultado).
- Página do programa: https://www.matematico10.com.br/projetos/B/projeto

## Regra de uso

1. Escolher habilidade BNCC (código) antes de produzir.
2. Pegar tema do catálogo ou gerar com o programa; conferir no histórico.
3. Rodar o verificador à parte contra o sitemap atual; igual/parecido não produz.
4. Fonte forte de `referencias-fortes.md`; copiar texto só com licença aberta provada, senão questão própria citando a fonte.
5. Registrar código BNCC no JSON/página.
