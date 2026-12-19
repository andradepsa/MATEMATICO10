# Codificação BNCC — o “CID” da educação

Código identifica etapa, ano, componente/área, competência e habilidade. É a chave anti-repetição: mesmo código + mesmo recorte = tema repetido.

## Ensino Fundamental: EF + ano + componente + número
Exemplo `EF07MA18`: EF=Ensino Fundamental, 07=7º ano, MA=Matemática, 18=habilidade.
Blocos: EF15 (1º–5º), EF69 (6º–9º), EF67, EF89 etc. quando habilidade vale para bloco.

Siglas EF: LP Língua Portuguesa, AR Arte, EF Educação Física, LI Língua Inglesa (6º–9º), MA Matemática, CI Ciências, GE Geografia, HI História, ER Ensino Religioso.

## Ensino Médio: EM13 + área + competência + habilidade
Exemplo `EM13MAT101`: EM=Ensino Médio, 13=1ª à 3ª série, MAT=Matemática e suas Tecnologias, 1=competência específica 1, 01=habilidade.
Áreas: LGG Linguagens, MAT Matemática, CNT Ciências da Natureza, CHS Ciências Humanas e Sociais Aplicadas. LP = Língua Portuguesa (ex.: EM13LP01).

## Educação Infantil: EI + faixa + campo + número
Exemplo `EI03EO01`: EI, 03=crianças pequenas, EO=escuta/fala/pensamento/imaginação.

## Regras de uso
- Conferir código no documento oficial antes de usar; código inventado reprova.
- Um tema por habilidade+recorte; variar recorte só se objeto/contexto for realmente novo.
- Registrar código, disciplina, ano/série e objeto de conhecimento no JSON.
- Currículo estadual pode acrescentar marcas próprias ao código; manter código BNCC como chave principal.
