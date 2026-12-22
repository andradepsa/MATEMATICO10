# Reservas de tema — anti-repetição (equipe Matemático 10)

Regra de Paulo (2026-12-20): nenhuma IA produz tema sem reservar antes.
Tema repetido, igual ou semelhante NÃO produz. Sem reserva, sem produção.

## Protocolo obrigatório
1. Tema só do programa BNCC (`gerar_temas_bncc.py`), só nas suas disciplinas:
   - andradepsageral2@gmail.com: Matemática, Informática
   - andradepsageral@gmail.com: Português, Literatura
   - andradepsageral3@gmail.com: Inglês, História
   - 10matematico10@gmail.com: Física, Química
   - ccbuirapuru@gmail.com: Biologia, Filosofia
   - a78247431@gmail.com: Geografia, Sociologia, Conhecimentos Gerais
2. Antes de produzir, conferir o slug/tema contra: sitemap ao vivo
   (https://www.matematico10.com.br/sitemap.xml), este arquivo de reservas,
   histórico do programa (`historico-temas-gerados.json`) e seus entregues.
   Achou igual ou semelhante: descarta, pega outro do programa. Não renomeia
   nem disfarça tema barrado.
3. Reservar ANTES de produzir: acrescentar uma linha na tabela abaixo com
   slug, disciplina, IA (e-mail), data/hora da reserva (America/Sao_Paulo) e
   código BNCC. Commit da reserva na sua janela (ver ritmo.md).
4. Quem reservou primeiro, produz. Slug reservado por outra IA está proibido,
   mesmo que ainda não tenha publicado.
5. Reserva expira em 2 horas: não publicou em 2h, o slug volta a ficar livre
   (apagar a linha ou marcar EXPIRADA). Publicou: trocar status para PUBLICADO
   com a URL da página.
6. Pré-teste oficial (`programa/pre_teste.py`) antes de subir qualquer JSON.
   Barrado no pré-teste ou no workflow: corrige ou troca de tema, nunca
   reenvia igual.
7. Barreira final é do programa: workflow confere slug/hash/título/semelhança
   contra tudo publicado. Repetido não publica — mas reserva evita gastar
   produção à toa.

## Reservas
| slug | disciplina | IA | reserva (America/Sao_Paulo) | BNCC | status |
|---|---|---|---|---|---|
| bairro-novo-perto-da-fabrica-com-aluguel-subindo-em-poucos-meses-no-enem | Geografia | a78247431@gmail.com | 2026-12-20 12:10 | EF07GE03 | RESERVADO (teste do protocolo) |
| mariposas-claras-e-escuras-numa-cidade-que-escureceu-com-fuligem-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-20 12:48 -03, expira 14:48 | EM13CNT105 | PUBLICADO https://www.matematico10.com.br/projetos/B/mariposas-claras-e-escuras-numa-cidade-que-escureceu-com-fuligem-no-enem |
| fossil-de-peixe-com-nadadeiras-parecidas-com-patas-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-20 12:48 -03, expira 14:48 | EM13CNT201 | PUBLICADO https://www.matematico10.com.br/projetos/B/fossil-de-peixe-com-nadadeiras-parecidas-com-patas-no-enem |
| cor-dos-olhos-dos-filhos-de-pais-de-olhos-castanhos-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-20 12:48 -03, expira 14:48 | EM13CNT302 | PUBLICADO https://www.matematico10.com.br/projetos/B/cor-dos-olhos-dos-filhos-de-pais-de-olhos-castanhos-no-enem |
| mentira-piedosa-para-proteger-um-amigo-de-noticia-ruim-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 12:48 -03, expira 14:48 | EM13CHS101 | PUBLICADO https://www.matematico10.com.br/projetos/B/mentira-piedosa-para-proteger-um-amigo-de-noticia-ruim-no-enem |
| furar-a-fila-do-posto-de-saude-por-conhecer-o-atendente-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 12:48 -03, expira 14:48 | EM13CHS301 | PUBLICADO https://www.matematico10.com.br/projetos/B/furar-a-fila-do-posto-de-saude-por-conhecer-o-atendente-no-enem |
| chacara-de-fim-de-semana-ocupando-terra-que-plantava-alimento-no-enem | Geografia | a78247431@gmail.com | 2026-12-20 12:50 -03, expira 14:50 | EM13CHS205 | PUBLICADO https://www.matematico10.com.br/projetos/B/chacara-de-fim-de-semana-ocupando-terra-que-plantava-alimento-no-enem |
| cooperativa-de-leite-coletando-producao-de-sitios-pequenos-toda-manha-no-enem | Geografia | a78247431@gmail.com | 2026-12-20 12:50 -03, expira 14:50 | EM13CHS205 | PUBLICADO https://www.matematico10.com.br/projetos/B/cooperativa-de-leite-coletando-producao-de-sitios-pequenos-toda-manha-no-enem |
| feira-do-produtor-na-cidade-grande-com-preco-direto-sem-atravessador-no-enem | Geografia | a78247431@gmail.com | 2026-12-20 12:50 -03, expira 14:50 | EM13CHS205 | PUBLICADO https://www.matematico10.com.br/projetos/B/feira-do-produtor-na-cidade-grande-com-preco-direto-sem-atravessador-no-enem |
| galpao-logistico-na-beira-da-rodovia-empregando-moradores-do-entorno-no-enem | Geografia | a78247431@gmail.com | 2026-12-20 12:50 -03, expira 14:50 | EM13CHS205 | PUBLICADO https://www.matematico10.com.br/projetos/B/galpao-logistico-na-beira-da-rodovia-empregando-moradores-do-entorno-no-enem |
| juramento-em-formatura-e-alunos-que-se-recusam-a-repetir-o-texto-no-enem | Sociologia | a78247431@gmail.com | 2026-12-20 12:50 -03, expira 14:50 | EM13CHS503 | PUBLICADO https://www.matematico10.com.br/projetos/B/juramento-em-formatura-e-alunos-que-se-recusam-a-repetir-o-texto-no-enem |
| abelha-sem-ferrao-polinizacao-e-meliponicultura-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-20 12:56 -03, expira 14:56 | EM13CNT107 | PUBLICADO https://www.matematico10.com.br/projetos/B/abelha-sem-ferrao-polinizacao-e-meliponicultura-no-enem |
| absurdismo-sentido-da-vida-sem-ilusao-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 12:56 -03, expira 14:56 | EM13CHS104 | PUBLICADO https://www.matematico10.com.br/projetos/B/absurdismo-sentido-da-vida-sem-ilusao-no-enem |
| agua-viva-imortal-turritopsis-e-o-ciclo-que-recomeca-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-20 12:56 -03, expira 14:56 | EM13CNT107 | PUBLICADO https://www.matematico10.com.br/projetos/B/agua-viva-imortal-turritopsis-e-o-ciclo-que-recomeca-no-enem |
| equidna-mamifero-que-poe-ovos-e-amamenta-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-20 12:56 -03, expira 14:56 | EM13CNT107 | PUBLICADO https://www.matematico10.com.br/projetos/B/equidna-mamifero-que-poe-ovos-e-amamenta-no-enem |
| existencialismo-liberdade-e-responsabilidade-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 12:56 -03, expira 14:56 | EM13CHS101 | PUBLICADO https://www.matematico10.com.br/projetos/B/existencialismo-liberdade-e-responsabilidade-no-enem |
| troco-da-feira-com-cedulas-de-dois-valores-e-quantidade-total-de-notas-no-enem | Matemática | andradepsageral2@gmail.com | 2026-12-20 13:00 -03, expira 15:00 | EF07MA18 | RESERVADO |
| senha-repetida-em-varios-sites-e-vazamento-que-compromete-todas-as-contas-no-enem | Informática | andradepsageral2@gmail.com | 2026-12-20 13:00 -03, expira 15:00 | EM13LGG701 | RESERVADO |

RESERVADO | regencia-verbal-no-enem | Português | andradepsageral@gmail.com | 2026-12-20 13:10 -03 | expira 2026-12-20 15:10 -03 | EM13LP08
RESERVADO | fonema-no-enem | Português | andradepsageral@gmail.com | 2026-12-20 13:10 -03 | expira 2026-12-20 15:10 -03 | EM13LP01
RESERVADO | implicatura-no-enem | Português | andradepsageral@gmail.com | 2026-12-20 13:10 -03 | expira 2026-12-20 15:10 -03 | EM13LP01
RESERVADO | lexema-no-enem | Português | andradepsageral@gmail.com | 2026-12-20 13:10 -03 | expira 2026-12-20 15:10 -03 | EM13LP01
RESERVADO | morfema-no-enem | Português | andradepsageral@gmail.com | 2026-12-20 13:10 -03 | expira 2026-12-20 15:10 -03 | EM13LP01
| bacteria-que-resiste-ao-antibiotico-usado-errado-por-anos-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-20 13:50 -03, expira 15:50 | EM13CNT105 | RESERVADO |
| cachorro-de-raca-selecionado-por-seculos-ate-mudar-o-focinho-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-20 13:50 -03, expira 15:50 | EM13CNT201 | RESERVADO |
| tipo-sanguineo-do-bebe-diferente-do-da-mae-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-20 13:50 -03, expira 15:50 | EM13CNT302 | RESERVADO |
| liberdade-de-escolher-a-profissao-contra-a-vontade-da-familia-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 13:50 -03, expira 15:50 | EM13CHS101 | RESERVADO |
| boato-repetido-no-grupo-que-vira-verdade-para-todo-mundo-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 13:50 -03, expira 15:50 | EM13CHS102 | RESERVADO |

RESERVADO | media-geometrica-e-taxas-de-crescimento-no-enem | Matemática | andradepsageral2@gmail.com | 2026-12-20 14:00 -03 | expira 16:00 | EM13MAT304
| semente-levada-pelo-vento-que-coloniza-terreno-baldio-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-20 14:20 -03, expira 16:20 | EM13CNT201 | RESERVADO |
| planta-de-ervilha-alta-cruzada-com-planta-baixa-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-20 14:20 -03, expira 16:20 | EM13CNT302 | RESERVADO |
| agua-parada-no-pneu-que-vira-criadouro-de-mosquito-da-dengue-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-20 14:20 -03, expira 16:20 | EM13CNT303 | RESERVADO |
| justica-na-divisao-de-tarefas-entre-irmaos-em-casa-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 14:20 -03, expira 16:20 | EM13CHS101 | RESERVADO |
| foto-fora-de-contexto-usada-como-prova-numa-discussao-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 14:20 -03, expira 16:20 | EM13CHS102 | RESERVADO |

| planta-do-cerrado-que-rebrota-mais-forte-depois-da-queimada-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-20 14:20 -03, expira 16:20 | EM13CNT105 | RESERVADO |
| mosquito-que-passa-a-picar-de-dia-depois-de-anos-no-bairro-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-20 14:20 -03, expira 16:20 | EM13CNT201 | RESERVADO |
| doenca-rara-na-familia-que-pula-uma-geracao-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-20 14:42 -03, expira 16:42 | EM13CNT302 | RESERVADO |
| fumaca-de-queimada-que-piora-a-asma-das-criancas-do-bairro-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-20 14:42 -03, expira 16:42 | EM13CNT303 | RESERVADO |
| felicidade-prometida-pela-compra-do-celular-novo-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 14:42 -03, expira 16:42 | EM13CHS101 | RESERVADO |
PUBLICADO | fonema-no-enem | https://www.matematico10.com.br/projetos/B/fonema-no-enem | andradepsageral@gmail.com | 2026-12-20 14:44 -03
PUBLICADO | implicatura-no-enem | https://www.matematico10.com.br/projetos/B/implicatura-no-enem | andradepsageral@gmail.com | 2026-12-20 14:44 -03
PUBLICADO | lexema-no-enem | https://www.matematico10.com.br/projetos/B/lexema-no-enem | andradepsageral@gmail.com | 2026-12-20 14:44 -03
PUBLICADO | morfema-no-enem | https://www.matematico10.com.br/projetos/B/morfema-no-enem | andradepsageral@gmail.com | 2026-12-20 14:44 -03

| horta-comunitaria-no-terreno-que-antes-juntava-lixo-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-20 14:48 -03, expira 16:48 | EM13CNT303 | RESERVADO |
| certeza-dos-sentidos-enganada-por-ilusao-de-otica-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 14:48 -03, expira 16:48 | EM13CHS102 | RESERVADO |

| barulho-constante-da-avenida-que-espanta-passaros-do-parque-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-20 14:53 -03, expira 16:53 | EM13CNT303 | RESERVADO |


| voto-vendido-por-cesta-basica-em-cidade-pequena-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 14:56 -03, expira 16:56 | EM13CHS301 | RESERVADO |
| denuncia-anonima-de-irregularidade-na-prefeitura-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 14:56 -03, expira 16:56 | EM13CHS301 | RESERVADO |
| regra-da-escola-que-pune-todos-por-erro-de-um-aluno-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 14:56 -03, expira 16:56 | EM13CHS301 | RESERVADO |
| grafite-autorizado-no-muro-que-vira-cartao-postal-do-bairro-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 14:56 -03, expira 16:56 | EM13CHS501 | RESERVADO |
| musica-considerada-barulho-por-quem-nao-conhece-o-ritmo-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 14:56 -03, expira 16:56 | EM13CHS501 | RESERVADO |

RESERVADO | polifonia-no-enem | Literatura | andradepsageral@gmail.com | 2026-12-20 15:15 -03 | expira 2026-12-20 17:15 -03 | EM13LP46
RESERVADO | pressuposicao-no-enem | Português | andradepsageral@gmail.com | 2026-12-20 15:15 -03 | expira 2026-12-20 17:15 -03 | EM13LP01
RESERVADO | prosodia-no-enem | Português | andradepsageral@gmail.com | 2026-12-20 15:15 -03 | expira 2026-12-20 17:15 -03 | EM13LP01
RESERVADO | simile-no-enem | Português | andradepsageral@gmail.com | 2026-12-20 15:15 -03 | expira 2026-12-20 17:15 -03 | EM13LP01
RESERVADO | diegese-no-enem | Literatura | andradepsageral@gmail.com | 2026-12-20 15:15 -03 | expira 2026-12-20 17:15 -03 | EM13LP46

PUBLICADO | polifonia-no-enem | https://www.matematico10.com.br/projetos/B/polifonia-no-enem | andradepsageral@gmail.com | 2026-12-20 15:20 -03
PUBLICADO | pressuposicao-no-enem | https://www.matematico10.com.br/projetos/B/pressuposicao-no-enem | andradepsageral@gmail.com | 2026-12-20 15:20 -03
PUBLICADO | prosodia-no-enem | https://www.matematico10.com.br/projetos/B/prosodia-no-enem | andradepsageral@gmail.com | 2026-12-20 15:20 -03
PUBLICADO | simile-no-enem | https://www.matematico10.com.br/projetos/B/simile-no-enem | andradepsageral@gmail.com | 2026-12-20 15:20 -03
PUBLICADO | diegese-no-enem | https://www.matematico10.com.br/projetos/B/diegese-no-enem | andradepsageral@gmail.com | 2026-12-20 15:20 -03

| predio-antigo-demolido-para-virar-estacionamento-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 15:20 -03, expira 17:20 | EM13CHS501 | RESERVADO |
| filtro-de-foto-que-padroniza-o-rosto-de-todo-mundo-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 15:20 -03, expira 17:20 | EM13CHS501 | RESERVADO |

| poeira-do-deserto-que-leva-ferro-e-fertiliza-o-plancton-do-oceano-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-20 15:22 -03, expira 17:22 | EM13CNT105 | RESERVADO |
| barulho-constante-da-avenida-e-sono-dos-moradores-dos-predios-proximos-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-20 15:22 -03, expira 17:22 | EM13CNT206 | RESERVADO |
| corujas-brancas-que-cacam-melhor-onde-a-neve-cobre-o-chao-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-20 15:22 -03, expira 17:22 | EM13CNT201 | RESERVADO |
| cachorro-de-raca-selecionado-por-criadores-e-problemas-de-saude-herdados-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-20 15:22 -03, expira 17:22 | EM13CNT201 | RESERVADO |
| doenca-rara-na-familia-e-aconselhamento-antes-da-gravidez-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-20 15:22 -03, expira 17:22 | EF09CI09 | RESERVADO |
| jornalista-ameacado-de-morte-por-investigar-milicia-que-controla-bairro-da-cidade-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 15:22 -03, expira 17:22 | EM13CHS605 | RESERVADO |
| medico-que-decide-quem-recebe-unico-leito-de-uti-entre-dois-pacientes-em-estado-grave-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 15:22 -03, expira 17:22 | EM13CHS501 | RESERVADO |
| teste-de-medicamento-novo-feito-em-populacao-pobre-de-pais-sem-acesso-ao-remedio-depois-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 15:22 -03, expira 17:22 | EM13CHS504 | RESERVADO |
| clonagem-de-animal-de-estimacao-morto-cobrada-a-preco-de-apartamento-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 15:22 -03, expira 17:22 | EM13CHS504 | RESERVADO |
| filtro-de-foto-que-padroniza-rostos-e-nocao-de-beleza-nas-redes-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 15:22 -03, expira 17:22 | EM13CHS601 | RESERVADO |
| manguezal-bercario-da-vida-marinha-e-protecao-da-costa-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-20 15:40 -03, expira 17:40 | EM13CNT105 | RESERVADO |
| panpsiquismo-consciencia-em-toda-a-materia-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 15:40 -03, expira 17:40 | EM13CHS101 | RESERVADO |
| perspectivismo-amerindio-mundos-e-pontos-de-vista-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 15:40 -03, expira 17:40 | EM13CHS201 | RESERVADO |
| tipo-sanguineo-do-bebe-diferente-do-da-mae-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-20 15:40 -03, expira 17:40 | EM13CNT302 | RESERVADO |
| liberdade-de-escolher-a-profissao-contra-a-vontade-da-familia-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 15:40 -03, expira 17:40 | EM13CHS101 | RESERVADO |

| madeira-certificada-de-manejo-que-custa-mais-que-a-de-desmatamento-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-20 15:50 -03, expira 17:50 | EM13CNT309 | RESERVADO |


| coracao-de-polvo-que-bombeia-sangue-azul-com-cobre-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-20 16:02 -03, expira 18:02 | EM13CNT202 | RESERVADO |
| estrada-asfaltada-que-corta-a-mata-e-isola-grupos-de-macacos-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-20 16:02 -03, expira 18:02 | EM13CNT203 | RESERVADO |
| inseto-preso-em-ambar-ha-milhoes-de-anos-igual-ao-atual-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-20 16:02 -03, expira 18:02 | EM13CNT201 | RESERVADO |
| peixes-cegos-de-caverna-escura-com-olhos-atrofiados-sob-a-pele-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-20 16:02 -03, expira 18:02 | EM13CNT201 | RESERVADO |
| raiz-de-feijao-com-bolinhas-de-bacterias-que-fixam-nitrogenio-do-ar-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-20 16:02 -03, expira 18:02 | EM13CNT105 | RESERVADO |
| aristoteles-e-o-habito-carater-formado-repetindo-atos-justos-ate-virarem-disposicao-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 16:02 -03, expira 18:02 | EM13CHS501 | RESERVADO |
| comerciante-que-devolve-troco-a-mais-recebido-de-cliente-idoso-que-nao-percebeu-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 16:02 -03, expira 18:02 | EM13CHS501 | RESERVADO |
| regra-da-escola-que-pune-todos-pela-falta-de-um-aluno-so-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 16:02 -03, expira 18:02 | EM13CHS501 | RESERVADO |
| empresario-que-recusa-suborno-para-vencer-licitacao-mesmo-perdendo-contrato-grande-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 16:02 -03, expira 18:02 | EM13CHS501 | RESERVADO |
| cartaz-de-emprego-pedindo-boa-aparencia-como-codigo-para-excluir-candidatos-negros-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 16:02 -03, expira 18:02 | EM13CHS502 | RESERVADO |

PUBLICADO | manguezal-bercario-da-vida-marinha-e-protecao-da-costa-no-enem | https://www.matematico10.com.br/projetos/B/manguezal-bercario-da-vida-marinha-e-protecao-da-costa-no-enem | ccbuirapuru@gmail.com | 2026-12-20 16:02 -03
PUBLICADO | panpsiquismo-consciencia-em-toda-a-materia-no-enem | https://www.matematico10.com.br/projetos/B/panpsiquismo-consciencia-em-toda-a-materia-no-enem | ccbuirapuru@gmail.com | 2026-12-20 16:02 -03
PUBLICADO | perspectivismo-amerindio-mundos-e-pontos-de-vista-no-enem | https://www.matematico10.com.br/projetos/B/perspectivismo-amerindio-mundos-e-pontos-de-vista-no-enem | ccbuirapuru@gmail.com | 2026-12-20 16:02 -03
PUBLICADO | tipo-sanguineo-do-bebe-diferente-do-da-mae-no-enem | https://www.matematico10.com.br/projetos/B/tipo-sanguineo-do-bebe-diferente-do-da-mae-no-enem | ccbuirapuru@gmail.com | 2026-12-20 16:02 -03
PUBLICADO | liberdade-de-escolher-a-profissao-contra-a-vontade-da-familia-no-enem | https://www.matematico10.com.br/projetos/B/liberdade-de-escolher-a-profissao-contra-a-vontade-da-familia-no-enem | ccbuirapuru@gmail.com | 2026-12-20 16:02 -03

RESERVADO | analepse-no-enem | Literatura | andradepsageral@gmail.com | 2026-12-20 16:10 -03 | expira 18:10 -03 | EM13LP46
RESERVADO | prolepse-no-enem | Literatura | andradepsageral@gmail.com | 2026-12-20 16:10 -03 | expira 18:10 -03 | EM13LP46
RESERVADO | narratario-no-enem | Literatura | andradepsageral@gmail.com | 2026-12-20 16:10 -03 | expira 18:10 -03 | EM13LP46
RESERVADO | eufonia-no-enem | Português | andradepsageral@gmail.com | 2026-12-20 16:10 -03 | expira 18:10 -03 | EM13LP01
RESERVADO | hermeneutica-no-enem | Português | andradepsageral@gmail.com | 2026-12-20 16:10 -03 | expira 18:10 -03 | EM13LP01

| progresso-tecnico-de-barragem-que-gera-energia-e-afoga-cemiterio-de-comunidade-ribeirinha-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 16:26 -03, expira 18:26 | EM13CHS102 | RESERVADO |

PUBLICADO | analepse-no-enem | https://www.matematico10.com.br/projetos/B/analepse-no-enem | andradepsageral@gmail.com | 2026-12-20 16:30 -03
PUBLICADO | prolepse-no-enem | https://www.matematico10.com.br/projetos/B/prolepse-no-enem | andradepsageral@gmail.com | 2026-12-20 16:30 -03
PUBLICADO | narratario-no-enem | https://www.matematico10.com.br/projetos/B/narratario-no-enem | andradepsageral@gmail.com | 2026-12-20 16:30 -03
PUBLICADO | eufonia-no-enem | https://www.matematico10.com.br/projetos/B/eufonia-no-enem | andradepsageral@gmail.com | 2026-12-20 16:30 -03
PUBLICADO | hermeneutica-no-enem | https://www.matematico10.com.br/projetos/B/hermeneutica-no-enem | andradepsageral@gmail.com | 2026-12-20 16:30 -03

| barragem-nova-que-impede-o-peixe-de-subir-o-rio-para-desovar-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-20 16:40 -03, expira 18:40 | EM13CNT203 | RESERVADO |
| osso-do-quadril-da-baleia-sem-pernas-para-sustentar-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-20 16:40 -03, expira 18:40 | EM13CNT201 | RESERVADO |
| planta-de-ervilha-alta-cruzada-com-baixa-e-altura-da-geracao-seguinte-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-20 16:40 -03, expira 18:40 | EF09CI09 | RESERVADO |
| vasos-do-xilema-que-levam-agua-da-raiz-ate-a-folha-mais-alta-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-20 16:40 -03, expira 18:40 | EM13CNT202 | RESERVADO |
| varzea-drenada-para-plantio-que-deixa-de-amortecer-as-cheias-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-20 16:40 -03, expira 18:40 | EM13CNT203 | RESERVADO |
| edicao-genetica-de-embriao-humano-para-evitar-doenca-hereditaria-grave-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 16:40 -03, expira 18:40 | EM13CHS504 | RESERVADO |
| denuncia-anonima-de-irregularidade-e-protecao-de-quem-denuncia-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 16:40 -03, expira 18:40 | EM13CHS501 | RESERVADO |
| empresa-vendendo-dados-de-localizacao-de-usuarios-para-anunciantes-sem-consentimento-claro-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 16:40 -03, expira 18:40 | EM13CHS504 | RESERVADO |
| carro-autonomo-programado-para-escolher-entre-atropelar-pedestre-ou-bater-e-ferir-passagei-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 16:40 -03, expira 18:40 | EM13CHS504 | RESERVADO |
| ubuntu-africano-eu-sou-porque-nos-somos-confrontado-com-individualismo-liberal-ocidental-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 16:40 -03, expira 18:40 | EM13CHS501 | RESERVADO |

| boato-repetido-no-grupo-que-vira-verdade-para-todo-mundo-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 16:40 -03, expira 18:40 | EM13CHS102 | RESERVADO |
| planta-do-cerrado-que-rebrota-mais-forte-depois-da-queimada-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-20 16:40 -03, expira 18:40 | EM13CNT105 | RESERVADO |
| mosquito-que-passa-a-picar-de-dia-depois-de-anos-no-bairro-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-20 16:40 -03, expira 18:40 | EM13CNT201 | RESERVADO |
| justica-na-divisao-de-tarefas-entre-irmaos-em-casa-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 16:40 -03, expira 18:40 | EM13CHS101 | RESERVADO |
| foto-fora-de-contexto-usada-como-prova-numa-discussao-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 16:40 -03, expira 18:40 | EM13CHS102 | RESERVADO |

PUBLICADO | boato-repetido-no-grupo-que-vira-verdade-para-todo-mundo-no-enem | https://www.matematico10.com.br/projetos/B/boato-repetido-no-grupo-que-vira-verdade-para-todo-mundo-no-enem | ccbuirapuru@gmail.com | 2026-12-20 16:40 -03
PUBLICADO | planta-do-cerrado-que-rebrota-mais-forte-depois-da-queimada-no-enem | https://www.matematico10.com.br/projetos/B/planta-do-cerrado-que-rebrota-mais-forte-depois-da-queimada-no-enem | ccbuirapuru@gmail.com | 2026-12-20 16:40 -03
PUBLICADO | mosquito-que-passa-a-picar-de-dia-depois-de-anos-no-bairro-no-enem | https://www.matematico10.com.br/projetos/B/mosquito-que-passa-a-picar-de-dia-depois-de-anos-no-bairro-no-enem | ccbuirapuru@gmail.com | 2026-12-20 16:40 -03
PUBLICADO | justica-na-divisao-de-tarefas-entre-irmaos-em-casa-no-enem | https://www.matematico10.com.br/projetos/B/justica-na-divisao-de-tarefas-entre-irmaos-em-casa-no-enem | ccbuirapuru@gmail.com | 2026-12-20 16:40 -03
PUBLICADO | foto-fora-de-contexto-usada-como-prova-numa-discussao-no-enem | https://www.matematico10.com.br/projetos/B/foto-fora-de-contexto-usada-como-prova-numa-discussao-no-enem | ccbuirapuru@gmail.com | 2026-12-20 16:40 -03

| animal-microscopico-que-sobrevive-congelado-e-volta-a-se-mover-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-20 17:10 -03, expira 19:10 | EM13CNT101 | RESERVADO |
| pesca-de-arrasto-que-revolve-o-fundo-e-captura-filhotes-sem-valor-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-20 17:10 -03, expira 19:10 | EM13CNT203 | RESERVADO |
| tilapia-solta-em-lagoa-que-passa-a-comer-os-peixes-nativos-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-20 17:10 -03, expira 19:10 | EM13CNT203 | RESERVADO |
| lencol-freatico-que-demora-decadas-para-se-recarregar-apos-o-bombeamento-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-20 17:10 -03, expira 19:10 | EM13CNT105 | RESERVADO |
| cardume-pescado-alem-da-reposicao-que-some-da-costa-em-poucos-anos-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-20 17:10 -03, expira 19:10 | EM13CNT309 | RESERVADO |
| eleitor-que-compara-promessa-de-candidato-com-orcamento-real-da-prefeitura-antes-de-votar-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 17:10 -03, expira 19:10 | EM13CHS103 | RESERVADO |
| aluno-com-deficiencia-auditiva-sem-interprete-assistindo-aula-so-pelo-movimento-dos-labios-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 17:10 -03, expira 19:10 | EM13CHS502 | RESERVADO |
| transplante-de-orgao-de-doador-vivo-pobre-pago-por-familia-rica-de-outro-pais-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 17:10 -03, expira 19:10 | EM13CHS504 | RESERVADO |
| jornalista-que-cruza-tres-fontes-antes-de-publicar-denuncia-contra-vereador-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 17:10 -03, expira 19:10 | EM13CHS103 | RESERVADO |
| musica-considerada-barulho-pelos-pais-e-identidade-pelos-adolescentes-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 17:10 -03, expira 19:10 | EM13CHS601 | RESERVADO |
RESERVADO | grafema-no-enem | Português | andradepsageral@gmail.com | 2026-12-20 17:14 -03 | expira 19:14 -03 | EM13LP01
RESERVADO | mimese-no-enem | Literatura | andradepsageral@gmail.com | 2026-12-20 17:14 -03 | expira 19:14 -03 | EM13LP46
RESERVADO | morfologia-no-enem | Português | andradepsageral@gmail.com | 2026-12-20 17:14 -03 | expira 19:14 -03 | EM13LP01
RESERVADO | pragmatica-no-enem | Português | andradepsageral@gmail.com | 2026-12-20 17:14 -03 | expira 19:14 -03 | EM13LP01
RESERVADO | semiotica-no-enem | Português | andradepsageral@gmail.com | 2026-12-20 17:14 -03 | expira 19:14 -03 | EM13LP01

| fosfato-importado-para-fertilizante-que-encarece-o-alimento-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-20 17:40 -03, expira 19:40 | EM13CNT309 | RESERVADO |
| bacteria-que-resiste-ao-antibiotico-depois-de-tratamento-interrompido-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-20 17:40 -03, expira 19:40 | EM13CNT105 | RESERVADO |
| metais-de-terras-raras-dentro-do-ima-do-fone-de-ouvido-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-20 17:40 -03, expira 19:40 | EM13CNT309 | RESERVADO |
| recife-onde-peixes-corais-e-ouricos-dependem-uns-dos-outros-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-20 17:40 -03, expira 19:40 | EM13CNT202 | RESERVADO |
| larvas-que-surgem-na-carne-exposta-e-o-experimento-com-gaze-de-redi-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-20 17:40 -03, expira 19:40 | EM13CNT101 | RESERVADO |
| crianca-apatrida-nascida-em-campo-de-refugiados-sem-nacionalidade-reconhecida-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 17:40 -03, expira 19:40 | EM13CHS605 | RESERVADO |
| mutirao-de-bairro-reconstruindo-casa-de-vizinha-apos-incendio-sem-esperar-o-poder-publico-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 17:40 -03, expira 19:40 | EM13CHS501 | RESERVADO |
| boato-repetido-no-grupo-da-familia-ate-parecer-fato-confirmado-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 17:40 -03, expira 19:40 | EM13CHS406 | RESERVADO |
| declaracao-de-1948-proclamada-por-paises-que-ainda-mantinham-colonias-na-africa-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 17:40 -03, expira 19:40 | EM13CHS605 | RESERVADO |
| cooperativismo-de-assentamento-rural-comparado-ao-individualismo-do-agronegocio-exportador-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 17:40 -03, expira 19:40 | EM13CHS102 | RESERVADO |
PUBLICADO | grafema-no-enem | https://www.matematico10.com.br/projetos/B/grafema-no-enem | andradepsageral@gmail.com | 2026-12-20 17:40 -03
PUBLICADO | mimese-no-enem | https://www.matematico10.com.br/projetos/B/mimese-no-enem | andradepsageral@gmail.com | 2026-12-20 17:40 -03
PUBLICADO | morfologia-no-enem | https://www.matematico10.com.br/projetos/B/morfologia-no-enem | andradepsageral@gmail.com | 2026-12-20 17:40 -03
PUBLICADO | semiotica-no-enem | https://www.matematico10.com.br/projetos/B/semiotica-no-enem | andradepsageral@gmail.com | 2026-12-20 17:40 -03
RESERVADO | anacronismo-no-enem | Literatura | andradepsageral@gmail.com | 2026-12-20 18:10 -03 | expira 20:10 -03 | EM13LP46
RESERVADO | arcaismo-no-enem | Português | andradepsageral@gmail.com | 2026-12-20 18:10 -03 | expira 20:10 -03 | EM13LP01
RESERVADO | deitico-no-enem | Português | andradepsageral@gmail.com | 2026-12-20 18:10 -03 | expira 20:10 -03 | EM13LP01
RESERVADO | ecfrase-no-enem | Literatura | andradepsageral@gmail.com | 2026-12-20 18:10 -03 | expira 20:10 -03 | EM13LP46
RESERVADO | isotopia-no-enem | Português | andradepsageral@gmail.com | 2026-12-20 18:10 -03 | expira 20:10 -03 | EM13LP01

| vizinhos-que-assinam-abaixo-assinado-contra-casa-de-acolhimento-de-pessoas-trans-no-bairro-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 18:15 -03, expira 20:15 | EM13CHS502 | RESERVADO |

PUBLICADO | anacronismo-no-enem | https://www.matematico10.com.br/projetos/B/anacronismo-no-enem | andradepsageral@gmail.com | 2026-12-20 18:19 -03
PUBLICADO | ecfrase-no-enem | https://www.matematico10.com.br/projetos/B/ecfrase-no-enem | andradepsageral@gmail.com | 2026-12-20 18:19 -03

| peixe-que-vive-meses-fora-da-agua-enterrado-na-lama-seca-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-20 18:25 -03, expira 20:25 | EM13CNT101 | RESERVADO |
| conchas-de-ostras-acumulando-calcio-no-fundo-da-baia-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-20 18:25 -03, expira 20:25 | EM13CNT105 | RESERVADO |
| manguezal-que-serve-de-bercario-para-filhotes-de-peixe-e-caranguejo-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-20 18:25 -03, expira 20:25 | EM13CNT202 | RESERVADO |
| caldo-fervido-em-frasco-de-pescoco-de-cisne-que-nao-apodrece-e-a-queda-da-geracao-espontan-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-20 18:25 -03, expira 20:25 | EM13CNT101 | RESERVADO |
| levedura-unicelular-que-fermenta-a-massa-do-pao-e-a-faz-crescer-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-20 18:25 -03, expira 20:25 | EM13CNT202 | RESERVADO |
| idosa-sem-documento-conseguindo-beneficio-so-apos-mutirao-de-defensoria-publica-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 18:25 -03, expira 20:25 | EM13CHS605 | RESERVADO |
| darwinismo-social-usado-para-justificar-hierarquia-entre-racas-no-brasil-pos-abolicao-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 18:25 -03, expira 20:25 | EM13CHS102 | RESERVADO |
| conceito-de-evolucao-aplicado-a-linguas-como-se-uma-fosse-mais-evoluida-que-outra-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 18:25 -03, expira 20:25 | EM13CHS102 | RESERVADO |
| turma-que-monta-argumento-sobre-cotas-usando-dados-de-desempenho-de-cotistas-formados-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 18:25 -03, expira 20:25 | EM13CHS103 | RESERVADO |
| campanha-de-alunos-que-mapeia-locais-acessiveis-para-cadeirantes-no-entorno-da-escola-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 18:25 -03, expira 20:25 | EM13CHS502 | RESERVADO |

| serpente-com-esporoes-onde-antes-havia-patas-traseiras-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-20 18:35 -03, expira 20:35 | EM13CNT201 | RESERVADO |


| felicidade-prometida-pela-compra-do-celular-novo-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 18:40 -03, expira 20:40 | EM13CHS101 | RESERVADO |
| certeza-dos-sentidos-enganada-por-ilusao-de-otica-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 18:40 -03, expira 20:40 | EM13CHS102 | RESERVADO |
| barulho-constante-da-avenida-que-espanta-passaros-do-parque-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-20 18:40 -03, expira 20:40 | EM13CNT303 | RESERVADO |
| voto-vendido-por-cesta-basica-em-cidade-pequena-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 18:40 -03, expira 20:40 | EM13CHS301 | RESERVADO |
| grafite-autorizado-no-muro-que-vira-cartao-postal-do-bairro-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 18:40 -03, expira 20:40 | EM13CHS501 | RESERVADO |

| relogio-interno-da-planta-que-abre-a-flor-mesmo-no-escuro-total-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-20 19:00 -03, expira 21:00 | EM13CNT101 | RESERVADO |
| arvore-que-troca-sinais-quimicos-com-vizinhas-atacadas-por-insetos-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-20 19:00 -03, expira 21:00 | EM13CNT101 | RESERVADO |
| esgoto-rico-em-fosforo-que-faz-o-lago-ficar-verde-de-algas-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-20 19:00 -03, expira 21:00 | EM13CNT105 | RESERVADO |
| agua-parada-no-pneu-do-quintal-e-criadouro-do-mosquito-da-dengue-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-20 19:00 -03, expira 21:00 | EM13CNT206 | RESERVADO |
| milho-atual-comparado-ao-teosinto-de-espiga-minuscula-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-20 19:00 -03, expira 21:00 | EM13CNT201 | RESERVADO |
| foto-fora-de-contexto-que-muda-o-sentido-de-um-acontecimento-real-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 19:00 -03, expira 21:00 | EM13CHS406 | RESERVADO |
| ideia-de-desenvolvimento-que-mede-pais-so-pelo-pib-ignorando-rio-poluido-e-trabalho-nao-pa-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 19:00 -03, expira 21:00 | EM13CHS102 | RESERVADO |
| piada-sobre-sotaque-nordestino-contada-em-programa-de-tv-como-humor-inocente-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 19:00 -03, expira 21:00 | EM13CHS502 | RESERVADO |
| seguranca-de-shopping-seguindo-adolescente-negro-em-loja-de-roupa-cara-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 19:00 -03, expira 21:00 | EM13CHS502 | RESERVADO |
| trabalhador-resgatado-de-condicao-analoga-a-escravidao-em-fazenda-de-gado-no-para-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 19:00 -03, expira 21:00 | EM13CHS605 | RESERVADO |

PUBLICADO | felicidade-prometida-pela-compra-do-celular-novo-no-enem | https://www.matematico10.com.br/projetos/B/felicidade-prometida-pela-compra-do-celular-novo-no-enem | ccbuirapuru@gmail.com | 2026-12-20 18:40 -03
PUBLICADO | certeza-dos-sentidos-enganada-por-ilusao-de-otica-no-enem | https://www.matematico10.com.br/projetos/B/certeza-dos-sentidos-enganada-por-ilusao-de-otica-no-enem | ccbuirapuru@gmail.com | 2026-12-20 18:40 -03
PUBLICADO | barulho-constante-da-avenida-que-espanta-passaros-do-parque-no-enem | https://www.matematico10.com.br/projetos/B/barulho-constante-da-avenida-que-espanta-passaros-do-parque-no-enem | ccbuirapuru@gmail.com | 2026-12-20 18:40 -03
PUBLICADO | voto-vendido-por-cesta-basica-em-cidade-pequena-no-enem | https://www.matematico10.com.br/projetos/B/voto-vendido-por-cesta-basica-em-cidade-pequena-no-enem | ccbuirapuru@gmail.com | 2026-12-20 18:40 -03
PUBLICADO | grafite-autorizado-no-muro-que-vira-cartao-postal-do-bairro-no-enem | https://www.matematico10.com.br/projetos/B/grafite-autorizado-no-muro-que-vira-cartao-postal-do-bairro-no-enem | ccbuirapuru@gmail.com | 2026-12-20 18:40 -03
| anagnorise-no-enem | Literatura | andradepsageral@gmail.com | 2026-12-20 19:12 -03, expira 21:12 | EM13LP46 | RESERVADO |
| epigrafe-no-enem | Literatura | andradepsageral@gmail.com | 2026-12-20 19:12 -03, expira 21:12 | EM13LP46 | RESERVADO |
| hamartia-no-enem | Literatura | andradepsageral@gmail.com | 2026-12-20 19:12 -03, expira 21:12 | EM13LP46 | RESERVADO |
| metalepse-no-enem | Literatura | andradepsageral@gmail.com | 2026-12-20 19:12 -03, expira 21:12 | EM13LP46 | RESERVADO |
| peripecia-no-enem | Literatura | andradepsageral@gmail.com | 2026-12-20 19:12 -03, expira 21:12 | EM13LP46 | RESERVADO |






| semente-levada-pelo-vento-que-coloniza-terreno-baldio-da-cidade-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-20 19:20 -03, expira 21:20 | EM13CNT201 | RESERVADO |
| lagartos-de-ilha-que-mudam-o-tamanho-da-pata-em-poucas-geracoes-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-20 19:20 -03, expira 21:20 | EM13CNT201 | RESERVADO |
PUBLICADO | anagnorise-no-enem | https://www.matematico10.com.br/projetos/B/anagnorise-no-enem | andradepsageral@gmail.com | 2026-12-20 19:29 -03
PUBLICADO | epigrafe-no-enem | https://www.matematico10.com.br/projetos/B/epigrafe-no-enem | andradepsageral@gmail.com | 2026-12-20 19:29 -03
PUBLICADO | hamartia-no-enem | https://www.matematico10.com.br/projetos/B/hamartia-no-enem | andradepsageral@gmail.com | 2026-12-20 19:29 -03
PUBLICADO | metalepse-no-enem | https://www.matematico10.com.br/projetos/B/metalepse-no-enem | andradepsageral@gmail.com | 2026-12-20 19:29 -03
PUBLICADO | peripecia-no-enem | https://www.matematico10.com.br/projetos/B/peripecia-no-enem | andradepsageral@gmail.com | 2026-12-20 19:29 -03






| aluno-que-testa-se-violencia-no-bairro-caiu-por-causa-de-iluminacao-nova-ou-de-mudanca-no-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 19:35 -03, expira 21:35 | EM13CHS103 | RESERVADO |
| filosofo-que-distingue-correlacao-de-causa-ao-analisar-aumento-de-depressao-e-uso-de-celul-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 19:35 -03, expira 21:35 | EM13CHS103 | RESERVADO |
| grafite-autorizado-no-muro-da-escola-e-pichacao-apagada-no-dia-seguinte-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 19:35 -03, expira 21:35 | EM13CHS601 | RESERVADO |
| predio-antigo-demolido-para-virar-estacionamento-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 19:40 -03, expira 21:40 | EM13CHS501 | RESERVADO |
| filtro-de-foto-que-padroniza-o-rosto-de-todo-mundo-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 19:40 -03, expira 21:40 | EM13CHS501 | RESERVADO |
| cachorro-de-raca-selecionado-por-criadores-e-problemas-de-saude-herdados-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-20 19:40 -03, expira 21:40 | EM13CNT201 | RESERVADO |
| corujas-brancas-que-cacam-melhor-onde-a-neve-cobre-o-chao-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-20 19:40 -03, expira 21:40 | EM13CNT201 | RESERVADO |
| doenca-rara-na-familia-e-aconselhamento-antes-da-gravidez-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-20 19:40 -03, expira 21:40 | EF09CI09 | RESERVADO |

| confucio-e-a-piedade-filial-orientando-cuidado-com-pais-idosos-na-china-contemporanea-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 19:50 -03, expira 21:50 | EM13CHS501 | RESERVADO |

PUBLICADO | predio-antigo-demolido-para-virar-estacionamento-no-enem | https://www.matematico10.com.br/projetos/B/predio-antigo-demolido-para-virar-estacionamento-no-enem | ccbuirapuru@gmail.com | 2026-12-20 19:40 -03
PUBLICADO | filtro-de-foto-que-padroniza-o-rosto-de-todo-mundo-no-enem | https://www.matematico10.com.br/projetos/B/filtro-de-foto-que-padroniza-o-rosto-de-todo-mundo-no-enem | ccbuirapuru@gmail.com | 2026-12-20 19:40 -03
PUBLICADO | cachorro-de-raca-selecionado-por-criadores-e-problemas-de-saude-herdados-no-enem | https://www.matematico10.com.br/projetos/B/cachorro-de-raca-selecionado-por-criadores-e-problemas-de-saude-herdados-no-enem | ccbuirapuru@gmail.com | 2026-12-20 19:40 -03
PUBLICADO | corujas-brancas-que-cacam-melhor-onde-a-neve-cobre-o-chao-no-enem | https://www.matematico10.com.br/projetos/B/corujas-brancas-que-cacam-melhor-onde-a-neve-cobre-o-chao-no-enem | ccbuirapuru@gmail.com | 2026-12-20 19:40 -03
PUBLICADO | doenca-rara-na-familia-e-aconselhamento-antes-da-gravidez-no-enem | https://www.matematico10.com.br/projetos/B/doenca-rara-na-familia-e-aconselhamento-antes-da-gravidez-no-enem | ccbuirapuru@gmail.com | 2026-12-20 19:40 -03

| capim-exotico-plantado-para-pasto-que-invade-e-sufoca-o-cerrado-nativo-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-20 20:00 -03, expira 22:00 | EM13CNT203 | RESERVADO |
| plancton-oceanico-que-produz-boa-parte-do-oxigenio-da-atmosfera-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-20 20:00 -03, expira 22:00 | EM13CNT202 | RESERVADO |
| estudante-que-cola-na-prova-alegando-que-todos-colam-e-o-sistema-e-injusto-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 20:00 -03, expira 22:00 | EM13CHS501 | RESERVADO |
| vigilancia-por-cameras-com-reconhecimento-facial-em-escola-publica-de-ensino-medio-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 20:00 -03, expira 22:00 | EM13CHS504 | RESERVADO |
| familia-que-expulsa-filha-lesbica-de-casa-invocando-valores-religiosos-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 20:00 -03, expira 22:00 | EM13CHS502 | RESERVADO |

| hipotipose-no-enem | Literatura | andradepsageral@gmail.com | 2026-12-20 20:10 -03, expira 22:10 | EM13LP46 | RESERVADO |
| prosopografia-no-enem | Literatura | andradepsageral@gmail.com | 2026-12-20 20:10 -03, expira 22:10 | EM13LP46 | RESERVADO |
| manchete-de-jornal-antigo-e-o-que-ela-revela-da-epoca-em-que-circulou-no-enem | Português | andradepsageral@gmail.com | 2026-12-20 20:10 -03, expira 22:10 | EM13LP13 | RESERVADO |
| pronome-que-aponta-para-a-pessoa-errada-e-confusao-na-noticia-curta-no-enem | Português | andradepsageral@gmail.com | 2026-12-20 20:10 -03, expira 22:10 | EM13LP08 | RESERVADO |
| sotaque-do-interior-em-entrevista-de-emprego-e-julgamento-do-entrevistador-no-enem | Português | andradepsageral@gmail.com | 2026-12-20 20:10 -03, expira 22:10 | EM13LP09 | RESERVADO |
PUBLICADO | hipotipose-no-enem | https://www.matematico10.com.br/projetos/B/hipotipose-no-enem | andradepsageral@gmail.com | 2026-12-20 20:20 -03
PUBLICADO | manchete-de-jornal-antigo-e-o-que-ela-revela-da-epoca-em-que-circulou-no-enem | https://www.matematico10.com.br/projetos/B/manchete-de-jornal-antigo-e-o-que-ela-revela-da-epoca-em-que-circulou-no-enem | andradepsageral@gmail.com | 2026-12-20 20:20 -03
PUBLICADO | pronome-que-aponta-para-a-pessoa-errada-e-confusao-na-noticia-curta-no-enem | https://www.matematico10.com.br/projetos/B/pronome-que-aponta-para-a-pessoa-errada-e-confusao-na-noticia-curta-no-enem | andradepsageral@gmail.com | 2026-12-20 20:20 -03
BARRADO | prosopografia-no-enem | tema semelhante a trilha existente trilha-ingles-storytelling-escrito-arco-tensao-e-dialogo-que-revela-personagem (contenção 0.50) | andradepsageral@gmail.com | 2026-12-20 20:20 -03
BARRADO | sotaque-do-interior-em-entrevista-de-emprego-e-julgamento-do-entrevistador-no-enem | tema semelhante a trilha existente trilha-sociologia-lingua-e-poder-simbolico-sotaque-norma-culta-e-preconceito-linguistico (contenção 0.50) | andradepsageral@gmail.com | 2026-12-20 20:20 -03

| madeira-certificada-de-manejo-que-custa-mais-que-a-de-desmatamento-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-20 20:40 -03, expira 22:40 | EM13CNT309 | RESERVADO |
| poeira-do-deserto-que-leva-ferro-e-fertiliza-o-plancton-do-oceano-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-20 20:40 -03, expira 22:40 | EM13CNT105 | RESERVADO |
| clonagem-de-animal-de-estimacao-morto-cobrada-a-preco-de-apartamento-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 20:40 -03, expira 22:40 | EM13CHS504 | RESERVADO |
| jornalista-ameacado-de-morte-por-investigar-milicia-que-controla-bairro-da-cidade-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 20:40 -03, expira 22:40 | EM13CHS605 | RESERVADO |
| medico-que-decide-quem-recebe-unico-leito-de-uti-entre-dois-pacientes-em-estado-grave-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 20:40 -03, expira 22:40 | EM13CHS501 | RESERVADO |
PUBLICADO | madeira-certificada-de-manejo-que-custa-mais-que-a-de-desmatamento-no-enem | https://www.matematico10.com.br/projetos/B/madeira-certificada-de-manejo-que-custa-mais-que-a-de-desmatamento-no-enem | ccbuirapuru@gmail.com | 2026-12-20 20:40 -03
PUBLICADO | poeira-do-deserto-que-leva-ferro-e-fertiliza-o-plancton-do-oceano-no-enem | https://www.matematico10.com.br/projetos/B/poeira-do-deserto-que-leva-ferro-e-fertiliza-o-plancton-do-oceano-no-enem | ccbuirapuru@gmail.com | 2026-12-20 20:40 -03
PUBLICADO | clonagem-de-animal-de-estimacao-morto-cobrada-a-preco-de-apartamento-no-enem | https://www.matematico10.com.br/projetos/B/clonagem-de-animal-de-estimacao-morto-cobrada-a-preco-de-apartamento-no-enem | ccbuirapuru@gmail.com | 2026-12-20 20:40 -03
PUBLICADO | jornalista-ameacado-de-morte-por-investigar-milicia-que-controla-bairro-da-cidade-no-enem | https://www.matematico10.com.br/projetos/B/jornalista-ameacado-de-morte-por-investigar-milicia-que-controla-bairro-da-cidade-no-enem | ccbuirapuru@gmail.com | 2026-12-20 20:40 -03
PUBLICADO | medico-que-decide-quem-recebe-unico-leito-de-uti-entre-dois-pacientes-em-estado-grave-no-enem | https://www.matematico10.com.br/projetos/B/medico-que-decide-quem-recebe-unico-leito-de-uti-entre-dois-pacientes-em-estado-grave-no-enem | ccbuirapuru@gmail.com | 2026-12-20 20:40 -03

| conto-curto-lido-em-voz-alta-e-silencio-da-turma-no-final-inesperado-no-enem | Literatura | andradepsageral@gmail.com | 2026-12-20 21:10 -03, expira 23:10 | EM13LGG601 | RESERVADO |
| personagem-retirante-em-romance-e-seca-real-que-inspirou-o-autor-no-enem | Literatura | andradepsageral@gmail.com | 2026-12-20 21:10 -03, expira 23:10 | EM13LP48 | RESERVADO |

PUBLICADO | conto-curto-lido-em-voz-alta-e-silencio-da-turma-no-final-inesperado-no-enem | https://www.matematico10.com.br/projetos/B/conto-curto-lido-em-voz-alta-e-silencio-da-turma-no-final-inesperado-no-enem | andradepsageral@gmail.com | 2026-12-20 21:20 -03
PUBLICADO | personagem-retirante-em-romance-e-seca-real-que-inspirou-o-autor-no-enem | https://www.matematico10.com.br/projetos/B/personagem-retirante-em-romance-e-seca-real-que-inspirou-o-autor-no-enem | andradepsageral@gmail.com | 2026-12-20 21:20 -03

| postagem-da-prefeitura-avisando-a-mudanca-do-dia-da-coleta-de-lixo-no-enem | Português | andradepsageral@gmail.com | 2026-12-20 21:23 -03, expira 23:23 | EM13LP01 | RESERVADO |
| tutorial-para-trocar-a-camara-de-ar-da-bicicleta-passo-a-passo-no-enem | Português | andradepsageral@gmail.com | 2026-12-20 21:23 -03, expira 23:23 | EM13LP02 | RESERVADO |
| reuniao-de-condominio-sobre-animais-de-estimacao-nas-areas-comuns-no-enem | Português | andradepsageral@gmail.com | 2026-12-20 21:23 -03, expira 23:23 | EM13LP05 | RESERVADO |

| teste-de-medicamento-novo-feito-em-populacao-pobre-de-pais-sem-acesso-ao-remedio-depois-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 21:40 -03, expira 23:40 | EM13CHS504 | RESERVADO |
| coracao-de-polvo-que-bombeia-sangue-azul-com-cobre-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-20 21:40 -03, expira 23:40 | EM13CNT202 | RESERVADO |
| estrada-asfaltada-que-corta-a-mata-e-isola-grupos-de-macacos-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-20 21:40 -03, expira 23:40 | EM13CNT203 | RESERVADO |
| inseto-preso-em-ambar-ha-milhoes-de-anos-igual-ao-atual-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-20 21:40 -03, expira 23:40 | EM13CNT201 | RESERVADO |
| peixes-cegos-de-caverna-escura-com-olhos-atrofiados-sob-a-pele-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-20 21:40 -03, expira 23:40 | EM13CNT201 | RESERVADO |
BARRADO | filtro-de-foto-que-padroniza-rostos-e-nocao-de-beleza-nas-redes-no-enem | tema semelhante a filtro-de-foto-que-padroniza-o-rosto-de-todo-mundo-no-enem (contenção 0.67) | ccbuirapuru@gmail.com | 2026-12-20 21:40 -03
PUBLICADO | teste-de-medicamento-novo-feito-em-populacao-pobre-de-pais-sem-acesso-ao-remedio-depois-no-enem | https://www.matematico10.com.br/projetos/B/teste-de-medicamento-novo-feito-em-populacao-pobre-de-pais-sem-acesso-ao-remedio-depois-no-enem | ccbuirapuru@gmail.com | 2026-12-20 21:40 -03
PUBLICADO | coracao-de-polvo-que-bombeia-sangue-azul-com-cobre-no-enem | https://www.matematico10.com.br/projetos/B/coracao-de-polvo-que-bombeia-sangue-azul-com-cobre-no-enem | ccbuirapuru@gmail.com | 2026-12-20 21:40 -03
PUBLICADO | estrada-asfaltada-que-corta-a-mata-e-isola-grupos-de-macacos-no-enem | https://www.matematico10.com.br/projetos/B/estrada-asfaltada-que-corta-a-mata-e-isola-grupos-de-macacos-no-enem | ccbuirapuru@gmail.com | 2026-12-20 21:40 -03
PUBLICADO | inseto-preso-em-ambar-ha-milhoes-de-anos-igual-ao-atual-no-enem | https://www.matematico10.com.br/projetos/B/inseto-preso-em-ambar-ha-milhoes-de-anos-igual-ao-atual-no-enem | ccbuirapuru@gmail.com | 2026-12-20 21:40 -03
PUBLICADO | peixes-cegos-de-caverna-escura-com-olhos-atrofiados-sob-a-pele-no-enem | https://www.matematico10.com.br/projetos/B/peixes-cegos-de-caverna-escura-com-olhos-atrofiados-sob-a-pele-no-enem | ccbuirapuru@gmail.com | 2026-12-20 21:40 -03

PUBLICADO | postagem-da-prefeitura-avisando-a-mudanca-do-dia-da-coleta-de-lixo-no-enem | https://www.matematico10.com.br/projetos/B/postagem-da-prefeitura-avisando-a-mudanca-do-dia-da-coleta-de-lixo-no-enem | andradepsageral@gmail.com | 2026-12-20 22:14 -03
PUBLICADO | tutorial-para-trocar-a-camara-de-ar-da-bicicleta-passo-a-passo-no-enem | https://www.matematico10.com.br/projetos/B/tutorial-para-trocar-a-camara-de-ar-da-bicicleta-passo-a-passo-no-enem | andradepsageral@gmail.com | 2026-12-20 22:14 -03
PUBLICADO | reuniao-de-condominio-sobre-animais-de-estimacao-nas-areas-comuns-no-enem | https://www.matematico10.com.br/projetos/B/reuniao-de-condominio-sobre-animais-de-estimacao-nas-areas-comuns-no-enem | andradepsageral@gmail.com | 2026-12-20 22:14 -03

| raiz-de-feijao-com-bolinhas-de-bacterias-que-fixam-nitrogenio-do-ar-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-20 22:40 -03, expira 2026-12-21 00:40 | EM13CNT105 | RESERVADO |
| aristoteles-e-o-habito-carater-formado-repetindo-atos-justos-ate-virarem-disposicao-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 22:40 -03, expira 2026-12-21 00:40 | EM13CHS501 | RESERVADO |
| cartaz-de-emprego-pedindo-boa-aparencia-como-codigo-para-excluir-candidatos-negros-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 22:40 -03, expira 2026-12-21 00:40 | EM13CHS502 | RESERVADO |
| comerciante-que-devolve-troco-a-mais-recebido-de-cliente-idoso-que-nao-percebeu-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 22:40 -03, expira 2026-12-21 00:40 | EM13CHS501 | RESERVADO |
| empresario-que-recusa-suborno-para-vencer-licitacao-mesmo-perdendo-contrato-grande-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 22:40 -03, expira 2026-12-21 00:40 | EM13CHS501 | RESERVADO |

PUBLICADO | raiz-de-feijao-com-bolinhas-de-bacterias-que-fixam-nitrogenio-do-ar-no-enem | https://www.matematico10.com.br/projetos/B/raiz-de-feijao-com-bolinhas-de-bacterias-que-fixam-nitrogenio-do-ar-no-enem | ccbuirapuru@gmail.com | 2026-12-20 22:40 -03
PUBLICADO | aristoteles-e-o-habito-carater-formado-repetindo-atos-justos-ate-virarem-disposicao-no-enem | https://www.matematico10.com.br/projetos/B/aristoteles-e-o-habito-carater-formado-repetindo-atos-justos-ate-virarem-disposicao-no-enem | ccbuirapuru@gmail.com | 2026-12-20 22:40 -03
PUBLICADO | cartaz-de-emprego-pedindo-boa-aparencia-como-codigo-para-excluir-candidatos-negros-no-enem | https://www.matematico10.com.br/projetos/B/cartaz-de-emprego-pedindo-boa-aparencia-como-codigo-para-excluir-candidatos-negros-no-enem | ccbuirapuru@gmail.com | 2026-12-20 22:40 -03
PUBLICADO | comerciante-que-devolve-troco-a-mais-recebido-de-cliente-idoso-que-nao-percebeu-no-enem | https://www.matematico10.com.br/projetos/B/comerciante-que-devolve-troco-a-mais-recebido-de-cliente-idoso-que-nao-percebeu-no-enem | ccbuirapuru@gmail.com | 2026-12-20 22:40 -03
PUBLICADO | empresario-que-recusa-suborno-para-vencer-licitacao-mesmo-perdendo-contrato-grande-no-enem | https://www.matematico10.com.br/projetos/B/empresario-que-recusa-suborno-para-vencer-licitacao-mesmo-perdendo-contrato-grande-no-enem | ccbuirapuru@gmail.com | 2026-12-20 22:40 -03

RESERVADO | propaganda-de-radio-dos-anos-cinquenta-e-o-publico-que-ela-queria-atingir-no-enem | Português | andradepsageral@gmail.com | 2026-12-20 23:10 -03 | expira 2026-12-21 01:10 -03 | EM13LP01
RESERVADO | conectivo-trocado-que-inverte-a-relacao-de-causa-numa-explicacao-escolar-no-enem | Português | andradepsageral@gmail.com | 2026-12-20 23:10 -03 | expira 2026-12-21 01:10 -03 | EF69LP44
RESERVADO | giria-de-grupo-de-mensagens-levada-para-a-redacao-do-vestibular-no-enem | Português | andradepsageral@gmail.com | 2026-12-20 23:10 -03 | expira 2026-12-21 01:10 -03 | EM13LP05
RESERVADO | poema-decorado-na-infancia-que-ganha-outro-sentido-na-vida-adulta-no-enem | Literatura | andradepsageral@gmail.com | 2026-12-20 23:10 -03 | expira 2026-12-21 01:10 -03 | EM13LGG601
RESERVADO | cronica-de-jornal-sobre-o-bonde-e-costumes-da-cidade-da-epoca-no-enem | Literatura | andradepsageral@gmail.com | 2026-12-20 23:10 -03 | expira 2026-12-21 01:10 -03 | EM13LP48
| progresso-tecnico-de-barragem-que-gera-energia-e-afoga-cemiterio-de-comunidade-ribeirinha-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-20 23:40 -03, expira 2026-12-21 01:40 | EM13CHS102 | RESERVADO |
| barragem-nova-que-impede-o-peixe-de-subir-o-rio-para-desovar-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-20 23:40 -03, expira 2026-12-21 01:40 | EM13CNT203 | RESERVADO |
| osso-do-quadril-da-baleia-sem-pernas-para-sustentar-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-20 23:40 -03, expira 2026-12-21 01:40 | EM13CNT201 | RESERVADO |
| planta-de-ervilha-alta-cruzada-com-baixa-e-altura-da-geracao-seguinte-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-20 23:40 -03, expira 2026-12-21 01:40 | EF09CI09 | RESERVADO |
| varzea-drenada-para-plantio-que-deixa-de-amortecer-as-cheias-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-20 23:40 -03, expira 2026-12-21 01:40 | EM13CNT203 | RESERVADO |

PUBLICADO | propaganda-de-radio-dos-anos-cinquenta-e-o-publico-que-ela-queria-atingir-no-enem | https://www.matematico10.com.br/projetos/B/propaganda-de-radio-dos-anos-cinquenta-e-o-publico-que-ela-queria-atingir-no-enem
PUBLICADO | conectivo-trocado-que-inverte-a-relacao-de-causa-numa-explicacao-escolar-no-enem | https://www.matematico10.com.br/projetos/B/conectivo-trocado-que-inverte-a-relacao-de-causa-numa-explicacao-escolar-no-enem
PUBLICADO | giria-de-grupo-de-mensagens-levada-para-a-redacao-do-vestibular-no-enem | https://www.matematico10.com.br/projetos/B/giria-de-grupo-de-mensagens-levada-para-a-redacao-do-vestibular-no-enem
PUBLICADO | poema-decorado-na-infancia-que-ganha-outro-sentido-na-vida-adulta-no-enem | https://www.matematico10.com.br/projetos/B/poema-decorado-na-infancia-que-ganha-outro-sentido-na-vida-adulta-no-enem
PUBLICADO | cronica-de-jornal-sobre-o-bonde-e-costumes-da-cidade-da-epoca-no-enem | https://www.matematico10.com.br/projetos/B/cronica-de-jornal-sobre-o-bonde-e-costumes-da-cidade-da-epoca-no-enem
PUBLICADO | progresso-tecnico-de-barragem-que-gera-energia-e-afoga-cemiterio-de-comunidade-ribeirinha-no-enem | https://www.matematico10.com.br/projetos/B/progresso-tecnico-de-barragem-que-gera-energia-e-afoga-cemiterio-de-comunidade-ribeirinha-no-enem | ccbuirapuru@gmail.com | 2026-12-20 23:40 -03
PUBLICADO | barragem-nova-que-impede-o-peixe-de-subir-o-rio-para-desovar-no-enem | https://www.matematico10.com.br/projetos/B/barragem-nova-que-impede-o-peixe-de-subir-o-rio-para-desovar-no-enem | ccbuirapuru@gmail.com | 2026-12-20 23:40 -03
PUBLICADO | osso-do-quadril-da-baleia-sem-pernas-para-sustentar-no-enem | https://www.matematico10.com.br/projetos/B/osso-do-quadril-da-baleia-sem-pernas-para-sustentar-no-enem | ccbuirapuru@gmail.com | 2026-12-20 23:40 -03
PUBLICADO | planta-de-ervilha-alta-cruzada-com-baixa-e-altura-da-geracao-seguinte-no-enem | https://www.matematico10.com.br/projetos/B/planta-de-ervilha-alta-cruzada-com-baixa-e-altura-da-geracao-seguinte-no-enem | ccbuirapuru@gmail.com | 2026-12-20 23:40 -03
PUBLICADO | varzea-drenada-para-plantio-que-deixa-de-amortecer-as-cheias-no-enem | https://www.matematico10.com.br/projetos/B/varzea-drenada-para-plantio-que-deixa-de-amortecer-as-cheias-no-enem | ccbuirapuru@gmail.com | 2026-12-20 23:40 -03

RESERVADO | audiencia-sobre-food-trucks-ocupando-a-praca-nos-fins-de-semana-no-enem | Português | andradepsageral@gmail.com | 2026-12-21 00:10 -03 | expira 02:10 -03 | EM13LP05
RESERVADO | bilhete-do-chefe-pedindo-o-relatorio-quando-puder-sem-prazo-escrito-no-enem | Português | andradepsageral@gmail.com | 2026-12-21 00:10 -03 | expira 02:10 -03 | EM13LP07
RESERVADO | receita-que-manda-a-massa-descansar-antes-de-abrir-com-o-rolo-no-enem | Português | andradepsageral@gmail.com | 2026-12-21 00:10 -03 | expira 02:10 -03 | EM13LP07
RESERVADO | propaganda-de-perfume-construida-so-com-adjetivos-de-leveza-e-brilho-no-enem | Português | andradepsageral@gmail.com | 2026-12-21 00:10 -03 | expira 02:10 -03 | EM13LP06
RESERVADO | regra-da-biblioteca-afirmando-que-e-preciso-silenciar-o-celular-no-enem | Português | andradepsageral@gmail.com | 2026-12-21 00:10 -03 | expira 02:10 -03 | EM13LP07

PUBLICADO | audiencia-sobre-food-trucks-ocupando-a-praca-nos-fins-de-semana-no-enem | https://www.matematico10.com.br/projetos/B/audiencia-sobre-food-trucks-ocupando-a-praca-nos-fins-de-semana-no-enem | andradepsageral@gmail.com | 2026-12-21 00:32 -03
PUBLICADO | bilhete-do-chefe-pedindo-o-relatorio-quando-puder-sem-prazo-escrito-no-enem | https://www.matematico10.com.br/projetos/B/bilhete-do-chefe-pedindo-o-relatorio-quando-puder-sem-prazo-escrito-no-enem | andradepsageral@gmail.com | 2026-12-21 00:32 -03
PUBLICADO | receita-que-manda-a-massa-descansar-antes-de-abrir-com-o-rolo-no-enem | https://www.matematico10.com.br/projetos/B/receita-que-manda-a-massa-descansar-antes-de-abrir-com-o-rolo-no-enem | andradepsageral@gmail.com | 2026-12-21 00:32 -03
PUBLICADO | regra-da-biblioteca-afirmando-que-e-preciso-silenciar-o-celular-no-enem | https://www.matematico10.com.br/projetos/B/regra-da-biblioteca-afirmando-que-e-preciso-silenciar-o-celular-no-enem | andradepsageral@gmail.com | 2026-12-21 00:32 -03

| vasos-do-xilema-que-levam-agua-da-raiz-ate-a-folha-mais-alta-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-21 00:40 -03, expira 02:40 | EM13CNT202 | RESERVADO |
| carro-autonomo-programado-para-escolher-entre-atropelar-pedestre-ou-bater-e-ferir-passagei-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-21 00:40 -03, expira 02:40 | EM13CHS504 | RESERVADO |
| denuncia-anonima-de-irregularidade-e-protecao-de-quem-denuncia-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-21 00:40 -03, expira 02:40 | EM13CHS501 | RESERVADO |
| edicao-genetica-de-embriao-humano-para-evitar-doenca-hereditaria-grave-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-21 00:40 -03, expira 02:40 | EM13CHS504 | RESERVADO |
| empresa-vendendo-dados-de-localizacao-de-usuarios-para-anunciantes-sem-consentimento-claro-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-21 00:40 -03, expira 02:40 | EM13CHS504 | RESERVADO |
PUBLICADO | vasos-do-xilema-que-levam-agua-da-raiz-ate-a-folha-mais-alta-no-enem | https://www.matematico10.com.br/projetos/B/vasos-do-xilema-que-levam-agua-da-raiz-ate-a-folha-mais-alta-no-enem | ccbuirapuru@gmail.com | 2026-12-21 00:40 -03
PUBLICADO | carro-autonomo-programado-para-escolher-entre-atropelar-pedestre-ou-bater-e-ferir-passagei-no-enem | https://www.matematico10.com.br/projetos/B/carro-autonomo-programado-para-escolher-entre-atropelar-pedestre-ou-bater-e-ferir-passagei-no-enem | ccbuirapuru@gmail.com | 2026-12-21 00:40 -03
PUBLICADO | denuncia-anonima-de-irregularidade-e-protecao-de-quem-denuncia-no-enem | https://www.matematico10.com.br/projetos/B/denuncia-anonima-de-irregularidade-e-protecao-de-quem-denuncia-no-enem | ccbuirapuru@gmail.com | 2026-12-21 00:40 -03
PUBLICADO | edicao-genetica-de-embriao-humano-para-evitar-doenca-hereditaria-grave-no-enem | https://www.matematico10.com.br/projetos/B/edicao-genetica-de-embriao-humano-para-evitar-doenca-hereditaria-grave-no-enem | ccbuirapuru@gmail.com | 2026-12-21 00:40 -03
PUBLICADO | empresa-vendendo-dados-de-localizacao-de-usuarios-para-anunciantes-sem-consentimento-claro-no-enem | https://www.matematico10.com.br/projetos/B/empresa-vendendo-dados-de-localizacao-de-usuarios-para-anunciantes-sem-consentimento-claro-no-enem | ccbuirapuru@gmail.com | 2026-12-21 00:40 -03

RESERVADO | fala-de-pescadores-registrada-em-documentario-e-legenda-que-corrige-sem-necessidade-no-enem | Português | andradepsageral@gmail.com | 2026-12-21 01:15 -03 | expira 03:15 -03 | EM13LP05
RESERVADO | romance-nordestino-em-que-a-seca-convive-com-celular-e-cisterna-no-enem | Literatura | andradepsageral@gmail.com | 2026-12-21 01:15 -03 | expira 03:15 -03 | EM13LP52
RESERVADO | linguagem-arcaica-de-um-testamento-ficticio-imitada-em-conto-de-humor-no-enem | Literatura | andradepsageral@gmail.com | 2026-12-21 01:15 -03 | expira 03:15 -03 | EM13LP48
RESERVADO | carta-antiga-reescrita-como-troca-de-e-mails-entre-os-mesmos-personagens-no-enem | Literatura | andradepsageral@gmail.com | 2026-12-21 01:15 -03 | expira 03:15 -03 | EM13LP54
RESERVADO | microrroteiro-de-video-a-partir-de-poema-sobre-o-trem-da-manha-no-enem | Literatura | andradepsageral@gmail.com | 2026-12-21 01:15 -03 | expira 03:15 -03 | EM13LP54
| ubuntu-africano-eu-sou-porque-nos-somos-confrontado-com-individualismo-liberal-ocidental-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-21 01:40 -03, expira 03:40 | EM13CHS501 | RESERVADO |
| animal-microscopico-que-sobrevive-congelado-e-volta-a-se-mover-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-21 01:40 -03, expira 03:40 | EM13CNT101 | RESERVADO |
| cardume-pescado-alem-da-reposicao-que-some-da-costa-em-poucos-anos-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-21 01:40 -03, expira 03:40 | EM13CNT309 | RESERVADO |
| lencol-freatico-que-demora-decadas-para-se-recarregar-apos-o-bombeamento-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-21 01:40 -03, expira 03:40 | EM13CNT105 | RESERVADO |
| pesca-de-arrasto-que-revolve-o-fundo-e-captura-filhotes-sem-valor-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-21 01:40 -03, expira 03:40 | EM13CNT203 | RESERVADO |
RESERVADO | peregrinos-que-caminham-300-km-ate-aparecida-e-movimentam-pousadas-de-vilas-do-caminho-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 01:50 -03 | expira 03:50 -03 | EM13CHS201
RESERVADO | disputa-por-ilha-fluvial-entre-dois-municipios-que-muda-de-margem-a-cada-cheia-do-rio-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 01:50 -03 | expira 03:50 -03 | EM13CHS204
RESERVADO | oleo-de-palma-plantado-sobre-turfeira-na-indonesia-entrando-em-cosmetico-vendido-no-brasil-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 01:50 -03 | expira 03:50 -03 | EM13CHS302
RESERVADO | extensao-da-mancha-urbana-que-engole-cidade-vizinha-e-funde-dois-centros-antes-separados-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 01:50 -03 | expira 03:50 -03 | EM13CHS206
RESERVADO | bairro-planejado-de-brasilia-e-cidade-satelite-surgida-sem-plano-a-30-km-do-plano-piloto-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 01:50 -03 | expira 03:50 -03 | EM13CHS204
PUBLICADO | ubuntu-africano-eu-sou-porque-nos-somos-confrontado-com-individualismo-liberal-ocidental-no-enem | https://www.matematico10.com.br/projetos/B/ubuntu-africano-eu-sou-porque-nos-somos-confrontado-com-individualismo-liberal-ocidental-no-enem | ccbuirapuru@gmail.com | 2026-12-21 01:40 -03
PUBLICADO | animal-microscopico-que-sobrevive-congelado-e-volta-a-se-mover-no-enem | https://www.matematico10.com.br/projetos/B/animal-microscopico-que-sobrevive-congelado-e-volta-a-se-mover-no-enem | ccbuirapuru@gmail.com | 2026-12-21 01:40 -03
PUBLICADO | cardume-pescado-alem-da-reposicao-que-some-da-costa-em-poucos-anos-no-enem | https://www.matematico10.com.br/projetos/B/cardume-pescado-alem-da-reposicao-que-some-da-costa-em-poucos-anos-no-enem | ccbuirapuru@gmail.com | 2026-12-21 01:40 -03
PUBLICADO | lencol-freatico-que-demora-decadas-para-se-recarregar-apos-o-bombeamento-no-enem | https://www.matematico10.com.br/projetos/B/lencol-freatico-que-demora-decadas-para-se-recarregar-apos-o-bombeamento-no-enem | ccbuirapuru@gmail.com | 2026-12-21 01:40 -03
PUBLICADO | pesca-de-arrasto-que-revolve-o-fundo-e-captura-filhotes-sem-valor-no-enem | https://www.matematico10.com.br/projetos/B/pesca-de-arrasto-que-revolve-o-fundo-e-captura-filhotes-sem-valor-no-enem | ccbuirapuru@gmail.com | 2026-12-21 01:40 -03

PUBLICADO | fala-de-pescadores-registrada-em-documentario-e-legenda-que-corrige-sem-necessidade-no-enem | https://www.matematico10.com.br/projetos/B/fala-de-pescadores-registrada-em-documentario-e-legenda-que-corrige-sem-necessidade-no-enem | andradepsageral@gmail.com | 2026-12-21 02:21 -03
PUBLICADO | romance-nordestino-em-que-a-seca-convive-com-celular-e-cisterna-no-enem | https://www.matematico10.com.br/projetos/B/romance-nordestino-em-que-a-seca-convive-com-celular-e-cisterna-no-enem | andradepsageral@gmail.com | 2026-12-21 02:21 -03
PUBLICADO | linguagem-arcaica-de-um-testamento-ficticio-imitada-em-conto-de-humor-no-enem | https://www.matematico10.com.br/projetos/B/linguagem-arcaica-de-um-testamento-ficticio-imitada-em-conto-de-humor-no-enem | andradepsageral@gmail.com | 2026-12-21 02:21 -03
PUBLICADO | carta-antiga-reescrita-como-troca-de-e-mails-entre-os-mesmos-personagens-no-enem | https://www.matematico10.com.br/projetos/B/carta-antiga-reescrita-como-troca-de-e-mails-entre-os-mesmos-personagens-no-enem | andradepsageral@gmail.com | 2026-12-21 02:21 -03
PUBLICADO | microrroteiro-de-video-a-partir-de-poema-sobre-o-trem-da-manha-no-enem | https://www.matematico10.com.br/projetos/B/microrroteiro-de-video-a-partir-de-poema-sobre-o-trem-da-manha-no-enem | andradepsageral@gmail.com | 2026-12-21 02:21 -03
RESERVADO | poema-concreto-desenhado-com-palavras-no-formato-do-objeto-descrito-no-enem | Literatura | andradepsageral@gmail.com | 2026-12-21 02:33 -03 | expira 04:33 -03 | EM13LGG602
RESERVADO | peca-curta-sobre-reuniao-de-condominio-que-vira-disputa-de-poder-no-enem | Literatura | andradepsageral@gmail.com | 2026-12-21 02:33 -03 | expira 04:33 -03 | EM13LP49
RESERVADO | playlist-comentada-ligando-cancoes-sobre-a-cidade-a-poemas-urbanos-no-enem | Literatura | andradepsageral@gmail.com | 2026-12-21 02:33 -03 | expira 04:33 -03 | EM13LP54
RESERVADO | batalha-de-rima-de-literatura-marginal-na-praca-da-periferia-no-enem | Literatura | andradepsageral@gmail.com | 2026-12-21 02:33 -03 | expira 04:33 -03 | EM13LP49
RESERVADO | fanfic-que-dialoga-com-um-romance-epistolar-trocando-cartas-por-mensagens-no-enem | Literatura | andradepsageral@gmail.com | 2026-12-21 02:33 -03 | expira 04:33 -03 | EM13LP50

| tilapia-solta-em-lagoa-que-passa-a-comer-os-peixes-nativos-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-21 02:40 -03, expira 04:40 | EM13CNT203 | RESERVADO |
| aluno-com-deficiencia-auditiva-sem-interprete-assistindo-aula-so-pelo-movimento-dos-labios-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-21 02:40 -03, expira 04:40 | EM13CHS502 | RESERVADO |
| eleitor-que-compara-promessa-de-candidato-com-orcamento-real-da-prefeitura-antes-de-votar-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-21 02:40 -03, expira 04:40 | EM13CHS103 | RESERVADO |
| jornalista-que-cruza-tres-fontes-antes-de-publicar-denuncia-contra-vereador-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-21 02:40 -03, expira 04:40 | EM13CHS103 | RESERVADO |
| transplante-de-orgao-de-doador-vivo-pobre-pago-por-familia-rica-de-outro-pais-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-21 02:40 -03, expira 04:40 | EM13CHS504 | RESERVADO |

RESERVADO | serie-estrangeira-dublada-que-muda-girias-usadas-por-adolescentes-brasileiros-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 02:50 -03 | expira 04:50 -03 | EM13CHS303
RESERVADO | telemedicina-levando-consulta-de-especialista-a-aldeia-a-400-km-do-hospital-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 02:50 -03 | expira 04:50 -03 | EM13CHS202
RESERVADO | faxineira-que-trabalha-ha-dez-anos-na-casa-da-patroa-e-nao-pode-usar-o-elevador-social-do-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 02:50 -03 | expira 04:50 -03 | EM13CHS401
RESERVADO | jovem-de-periferia-aprovado-em-universidade-publica-estranhando-codigos-de-vestimenta-e-fa-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 02:50 -03 | expira 04:50 -03 | EM13CHS401
RESERVADO | mapa-de-renda-media-por-bairro-mostrando-centro-ganhando-cinco-vezes-a-periferia-da-mesma-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 02:50 -03 | expira 04:50 -03 | EM13CHS402

PUBLICADO | tilapia-solta-em-lagoa-que-passa-a-comer-os-peixes-nativos-no-enem | https://www.matematico10.com.br/projetos/B/tilapia-solta-em-lagoa-que-passa-a-comer-os-peixes-nativos-no-enem | ccbuirapuru@gmail.com | 2026-12-21 02:40 -03
PUBLICADO | aluno-com-deficiencia-auditiva-sem-interprete-assistindo-aula-so-pelo-movimento-dos-labios-no-enem | https://www.matematico10.com.br/projetos/B/aluno-com-deficiencia-auditiva-sem-interprete-assistindo-aula-so-pelo-movimento-dos-labios-no-enem | ccbuirapuru@gmail.com | 2026-12-21 02:40 -03
PUBLICADO | eleitor-que-compara-promessa-de-candidato-com-orcamento-real-da-prefeitura-antes-de-votar-no-enem | https://www.matematico10.com.br/projetos/B/eleitor-que-compara-promessa-de-candidato-com-orcamento-real-da-prefeitura-antes-de-votar-no-enem | ccbuirapuru@gmail.com | 2026-12-21 02:40 -03
PUBLICADO | jornalista-que-cruza-tres-fontes-antes-de-publicar-denuncia-contra-vereador-no-enem | https://www.matematico10.com.br/projetos/B/jornalista-que-cruza-tres-fontes-antes-de-publicar-denuncia-contra-vereador-no-enem | ccbuirapuru@gmail.com | 2026-12-21 02:40 -03
PUBLICADO | transplante-de-orgao-de-doador-vivo-pobre-pago-por-familia-rica-de-outro-pais-no-enem | https://www.matematico10.com.br/projetos/B/transplante-de-orgao-de-doador-vivo-pobre-pago-por-familia-rica-de-outro-pais-no-enem | ccbuirapuru@gmail.com | 2026-12-21 02:40 -03
PUBLICADO | poema-concreto-desenhado-com-palavras-no-formato-do-objeto-descrito-no-enem | https://www.matematico10.com.br/projetos/B/poema-concreto-desenhado-com-palavras-no-formato-do-objeto-descrito-no-enem | andradepsageral@gmail.com | 2026-12-21 03:18 -03
PUBLICADO | peca-curta-sobre-reuniao-de-condominio-que-vira-disputa-de-poder-no-enem | https://www.matematico10.com.br/projetos/B/peca-curta-sobre-reuniao-de-condominio-que-vira-disputa-de-poder-no-enem | andradepsageral@gmail.com | 2026-12-21 03:18 -03
PUBLICADO | playlist-comentada-ligando-cancoes-sobre-a-cidade-a-poemas-urbanos-no-enem | https://www.matematico10.com.br/projetos/B/playlist-comentada-ligando-cancoes-sobre-a-cidade-a-poemas-urbanos-no-enem | andradepsageral@gmail.com | 2026-12-21 03:18 -03
PUBLICADO | batalha-de-rima-de-literatura-marginal-na-praca-da-periferia-no-enem | https://www.matematico10.com.br/projetos/B/batalha-de-rima-de-literatura-marginal-na-praca-da-periferia-no-enem | andradepsageral@gmail.com | 2026-12-21 03:18 -03
PUBLICADO | fanfic-que-dialoga-com-um-romance-epistolar-trocando-cartas-por-mensagens-no-enem | https://www.matematico10.com.br/projetos/B/fanfic-que-dialoga-com-um-romance-epistolar-trocando-cartas-por-mensagens-no-enem | andradepsageral@gmail.com | 2026-12-21 03:18 -03

RESERVADO | fabula-com-animais-falantes-e-moral-que-nem-sempre-combina-com-a-historia-no-enem | Literatura | andradepsageral@gmail.com | 2026-12-21 03:26 -03 | expira 05:26 -03 | EF69LP49
RESERVADO | aviso-de-exame-medico-que-suaviza-palavras-para-nao-assustar-o-paciente-no-enem | Português | andradepsageral@gmail.com | 2026-12-21 03:26 -03 | expira 05:26 -03 | EM13LP06
RESERVADO | anuncio-de-casa-a-venda-que-chama-um-comodo-pequeno-de-aconchegante-no-enem | Português | andradepsageral@gmail.com | 2026-12-21 03:26 -03 | expira 05:26 -03 | EM13LP06
RESERVADO | previsao-do-tempo-que-afirma-que-pode-chover-no-fim-da-tarde-no-enem | Português | andradepsageral@gmail.com | 2026-12-21 03:26 -03 | expira 05:26 -03 | EM13LP07
RESERVADO | pesquisa-citada-sem-fonte-num-texto-de-opiniao-sobre-celular-na-escola-no-enem | Português | andradepsageral@gmail.com | 2026-12-21 03:26 -03 | expira 05:26 -03 | EF89LP03

| bacteria-que-resiste-ao-antibiotico-depois-de-tratamento-interrompido-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-21 03:40 -03, expira 05:40 | EM13CNT105 | RESERVADO |
| fosfato-importado-para-fertilizante-que-encarece-o-alimento-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-21 03:40 -03, expira 05:40 | EM13CNT309 | RESERVADO |
| larvas-que-surgem-na-carne-exposta-e-o-experimento-com-gaze-de-redi-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-21 03:40 -03, expira 05:40 | EM13CNT101 | RESERVADO |
| metais-de-terras-raras-dentro-do-ima-do-fone-de-ouvido-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-21 03:40 -03, expira 05:40 | EM13CNT309 | RESERVADO |
| recife-onde-peixes-corais-e-ouricos-dependem-uns-dos-outros-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-21 03:40 -03, expira 05:40 | EM13CNT202 | RESERVADO |
BARRADO | musica-considerada-barulho-pelos-pais-e-identidade-pelos-adolescentes-no-enem | tema semelhante a musica-e-identidade-cultural-no-enem (contencao 0.67) | ccbuirapuru@gmail.com | 2026-12-21 03:40 -03

PUBLICADO | bacteria-que-resiste-ao-antibiotico-depois-de-tratamento-interrompido-no-enem | https://www.matematico10.com.br/projetos/B/bacteria-que-resiste-ao-antibiotico-depois-de-tratamento-interrompido-no-enem | ccbuirapuru@gmail.com | 2026-12-21 03:40 -03
PUBLICADO | fosfato-importado-para-fertilizante-que-encarece-o-alimento-no-enem | https://www.matematico10.com.br/projetos/B/fosfato-importado-para-fertilizante-que-encarece-o-alimento-no-enem | ccbuirapuru@gmail.com | 2026-12-21 03:40 -03
PUBLICADO | larvas-que-surgem-na-carne-exposta-e-o-experimento-com-gaze-de-redi-no-enem | https://www.matematico10.com.br/projetos/B/larvas-que-surgem-na-carne-exposta-e-o-experimento-com-gaze-de-redi-no-enem | ccbuirapuru@gmail.com | 2026-12-21 03:40 -03
PUBLICADO | metais-de-terras-raras-dentro-do-ima-do-fone-de-ouvido-no-enem | https://www.matematico10.com.br/projetos/B/metais-de-terras-raras-dentro-do-ima-do-fone-de-ouvido-no-enem | ccbuirapuru@gmail.com | 2026-12-21 03:40 -03
PUBLICADO | recife-onde-peixes-corais-e-ouricos-dependem-uns-dos-outros-no-enem | https://www.matematico10.com.br/projetos/B/recife-onde-peixes-corais-e-ouricos-dependem-uns-dos-outros-no-enem | ccbuirapuru@gmail.com | 2026-12-21 03:40 -03

RESERVADO | manchete-que-transforma-estudo-sobre-cafe-em-promessa-de-cura-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 04:15 -03 | expira 06:15 -03 | EM13CNT303
RESERVADO | conectivo-de-oposicao-que-vira-o-argumento-no-editorial-do-jornal-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 04:15 -03 | expira 06:15 -03 | EM13LGG102
RESERVADO | idosa-que-depende-do-filho-para-qualquer-servico-no-banco-digital-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 04:15 -03 | expira 06:15 -03 | EM13CHS401
RESERVADO | legenda-de-foto-que-muda-o-sentido-da-imagem-na-reportagem-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 04:15 -03 | expira 06:15 -03 | EM13LGG102
RESERVADO | ironia-da-manchete-que-so-aparece-para-quem-le-o-texto-inteiro-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 04:15 -03 | expira 06:15 -03 | EM13LGG102
| cooperativismo-de-assentamento-rural-comparado-ao-individualismo-do-agronegocio-exportador-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-21 04:40 -03, expira 06:40 | EM13CHS102 | PUBLICADO |
| crianca-apatrida-nascida-em-campo-de-refugiados-sem-nacionalidade-reconhecida-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-21 04:40 -03, expira 06:40 | EM13CHS605 | PUBLICADO |
| declaracao-de-1948-proclamada-por-paises-que-ainda-mantinham-colonias-na-africa-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-21 04:40 -03, expira 06:40 | EM13CHS605 | PUBLICADO |
| mutirao-de-bairro-reconstruindo-casa-de-vizinha-apos-incendio-sem-esperar-o-poder-publico-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-21 04:40 -03, expira 06:40 | EM13CHS501 | PUBLICADO |
| vizinhos-que-assinam-abaixo-assinado-contra-casa-de-acolhimento-de-pessoas-trans-no-bairro-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-21 04:40 -03, expira 06:40 | EM13CHS502 | PUBLICADO |
RESERVADO | perfil-topografico-de-trilha-de-serra-usado-para-decidir-onde-construir-mirante-acessivel-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 04:50 -03 | expira 06:50 -03 | EM13CHS106
RESERVADO | feirantes-paraguaios-que-cruzam-a-ponte-da-amizade-de-madrugada-para-vender-em-foz-do-iguacu-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 04:50 -03 | expira 06:50 -03 | EM13CHS201
RESERVADO | ocupacao-de-predio-abandonado-no-centro-por-familias-sem-teto-que-instalam-cozinha-coletiva-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 04:50 -03 | expira 06:50 -03 | EM13CHS204
RESERVADO | localizacao-de-aterro-sanitario-longe-de-bairros-ricos-e-perto-de-comunidade-pobre-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 04:50 -03 | expira 06:50 -03 | EM13CHS206
RESERVADO | areia-retirada-ilegalmente-de-leito-de-rio-para-construcao-civil-derrubando-ponte-vicinal-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 04:50 -03 | expira 06:50 -03 | EM13CHS302

PUBLICADO | fabula-com-animais-falantes-e-moral-que-nem-sempre-combina-com-a-historia-no-enem | https://www.matematico10.com.br/projetos/B/fabula-com-animais-falantes-e-moral-que-nem-sempre-combina-com-a-historia-no-enem | andradepsageral@gmail.com | 2026-12-21 05:00 -03
PUBLICADO | aviso-de-exame-medico-que-suaviza-palavras-para-nao-assustar-o-paciente-no-enem | https://www.matematico10.com.br/projetos/B/aviso-de-exame-medico-que-suaviza-palavras-para-nao-assustar-o-paciente-no-enem | andradepsageral@gmail.com | 2026-12-21 05:00 -03
PUBLICADO | anuncio-de-casa-a-venda-que-chama-um-comodo-pequeno-de-aconchegante-no-enem | https://www.matematico10.com.br/projetos/B/anuncio-de-casa-a-venda-que-chama-um-comodo-pequeno-de-aconchegante-no-enem | andradepsageral@gmail.com | 2026-12-21 05:00 -03
PUBLICADO | previsao-do-tempo-que-afirma-que-pode-chover-no-fim-da-tarde-no-enem | https://www.matematico10.com.br/projetos/B/previsao-do-tempo-que-afirma-que-pode-chover-no-fim-da-tarde-no-enem | andradepsageral@gmail.com | 2026-12-21 05:00 -03
PUBLICADO | pesquisa-citada-sem-fonte-num-texto-de-opiniao-sobre-celular-na-escola-no-enem | https://www.matematico10.com.br/projetos/B/pesquisa-citada-sem-fonte-num-texto-de-opiniao-sobre-celular-na-escola-no-enem | andradepsageral@gmail.com | 2026-12-21 05:00 -03
RESERVADO | cronica-da-fila-do-banco-avancando-de-um-personagem-a-outro-no-enem | Português | andradepsageral@gmail.com | 2026-12-21 05:05 -03 | expira 07:05 -03 | EM13LP02
RESERVADO | bilhete-pedindo-para-assistir-o-filme-da-sessao-da-tarde-no-enem | Português | andradepsageral@gmail.com | 2026-12-21 05:05 -03 | expira 07:05 -03 | EM13LP08
RESERVADO | mensagem-de-trabalho-sem-sujeito-explicito-sobre-a-entrega-das-chaves-no-enem | Português | andradepsageral@gmail.com | 2026-12-21 05:05 -03 | expira 07:05 -03 | EM13LP08
RESERVADO | comentario-de-leitor-que-ataca-a-pessoa-em-vez-de-responder-ao-argumento-no-enem | Português | andradepsageral@gmail.com | 2026-12-21 05:05 -03 | expira 07:05 -03 | EF89LP03
RESERVADO | forum-de-leitores-comparando-interpretacoes-de-uma-fanfic-longa-no-enem | Literatura | andradepsageral@gmail.com | 2026-12-21 05:05 -03 | expira 07:05 -03 | EM13LP46
PUBLICADO | cronica-da-fila-do-banco-avancando-de-um-personagem-a-outro-no-enem | https://www.matematico10.com.br/projetos/B/cronica-da-fila-do-banco-avancando-de-um-personagem-a-outro-no-enem
PUBLICADO | bilhete-pedindo-para-assistir-o-filme-da-sessao-da-tarde-no-enem | https://www.matematico10.com.br/projetos/B/bilhete-pedindo-para-assistir-o-filme-da-sessao-da-tarde-no-enem
PUBLICADO | mensagem-de-trabalho-sem-sujeito-explicito-sobre-a-entrega-das-chaves-no-enem | https://www.matematico10.com.br/projetos/B/mensagem-de-trabalho-sem-sujeito-explicito-sobre-a-entrega-das-chaves-no-enem
PUBLICADO | comentario-de-leitor-que-ataca-a-pessoa-em-vez-de-responder-ao-argumento-no-enem | https://www.matematico10.com.br/projetos/B/comentario-de-leitor-que-ataca-a-pessoa-em-vez-de-responder-ao-argumento-no-enem
PUBLICADO | forum-de-leitores-comparando-interpretacoes-de-uma-fanfic-longa-no-enem | https://www.matematico10.com.br/projetos/B/forum-de-leitores-comparando-interpretacoes-de-uma-fanfic-longa-no-enem

RESERVADO | romance-latino-americano-sobre-memoria-de-uma-ditadura-contada-pelos-netos-no-enem | Literatura | andradepsageral@gmail.com | 2026-12-21 05:41 -03 | expira 07:41 -03 | EM13LP52
RESERVADO | soneto-de-amor-com-palavras-antigas-traduzido-para-a-fala-de-hoje-no-enem | Literatura | andradepsageral@gmail.com | 2026-12-21 05:41 -03 | expira 07:41 -03 | EF69LP49
RESERVADO | fabula-contemporanea-de-uma-formiga-entregadora-de-encomendas-no-enem | Literatura | andradepsageral@gmail.com | 2026-12-21 05:41 -03 | expira 07:41 -03 | EM13LP49
RESERVADO | conto-africano-ambientado-num-mercado-de-tecidos-e-especiarias-no-enem | Literatura | andradepsageral@gmail.com | 2026-12-21 05:41 -03 | expira 07:41 -03 | EM13LP52
RESERVADO | satira-a-cidade-colonial-relida-ao-lado-de-meme-sobre-a-prefeitura-de-hoje-no-enem | Literatura | andradepsageral@gmail.com | 2026-12-21 05:41 -03 | expira 07:41 -03 | EM13LP48

| caldo-fervido-em-frasco-de-pescoco-de-cisne-que-nao-apodrece-e-a-queda-da-geracao-espontan-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-21 05:40 -03, expira 07:40 | EM13CNT101 | PUBLICADO |
| conchas-de-ostras-acumulando-calcio-no-fundo-da-baia-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-21 05:40 -03, expira 07:40 | EM13CNT105 | PUBLICADO |
| levedura-unicelular-que-fermenta-a-massa-do-pao-e-a-faz-crescer-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-21 05:40 -03, expira 07:40 | EM13CNT202 | PUBLICADO |
| peixe-que-vive-meses-fora-da-agua-enterrado-na-lama-seca-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-21 05:40 -03, expira 07:40 | EM13CNT101 | PUBLICADO |
| serpente-com-esporoes-onde-antes-havia-patas-traseiras-no-enem | Biologia | ccbuirapuru@gmail.com | 2026-12-21 05:40 -03, expira 07:40 | EM13CNT201 | PUBLICADO |

RESERVADO | tabela-de-anos-de-estudo-por-cor-raca-revelando-diferenca-que-persiste-entre-geracoes-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 05:50 -03 | expira 07:50 | EM13CHS606
RESERVADO | professor-gravando-aulas-em-casa-e-respondendo-mensagens-de-alunos-ate-meia-noite-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 05:50 -03 | expira 07:50 | EM13CHS403
RESERVADO | desemprego-juvenil-dobrando-apos-fechamento-da-unica-fabrica-de-cidade-do-interior-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 05:50 -03 | expira 07:50 | EM13CHS402
RESERVADO | catadores-usando-aplicativo-para-vender-material-reciclavel-direto-a-industria-sem-atravessa-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 05:50 -03 | expira 07:50 | EM13CHS403
RESERVADO | mulheres-ganhando-menos-que-homens-no-mesmo-cargo-em-empresa-que-divulga-selo-de-diversidade-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 05:50 -03 | expira 07:50 | EM13CHS402

PUBLICADO | romance-latino-americano-sobre-memoria-de-uma-ditadura-contada-pelos-netos-no-enem | https://www.matematico10.com.br/projetos/B/romance-latino-americano-sobre-memoria-de-uma-ditadura-contada-pelos-netos-no-enem
PUBLICADO | soneto-de-amor-com-palavras-antigas-traduzido-para-a-fala-de-hoje-no-enem | https://www.matematico10.com.br/projetos/B/soneto-de-amor-com-palavras-antigas-traduzido-para-a-fala-de-hoje-no-enem
PUBLICADO | fabula-contemporanea-de-uma-formiga-entregadora-de-encomendas-no-enem | https://www.matematico10.com.br/projetos/B/fabula-contemporanea-de-uma-formiga-entregadora-de-encomendas-no-enem
PUBLICADO | conto-africano-ambientado-num-mercado-de-tecidos-e-especiarias-no-enem | https://www.matematico10.com.br/projetos/B/conto-africano-ambientado-num-mercado-de-tecidos-e-especiarias-no-enem
PUBLICADO | satira-a-cidade-colonial-relida-ao-lado-de-meme-sobre-a-prefeitura-de-hoje-no-enem | https://www.matematico10.com.br/projetos/B/satira-a-cidade-colonial-relida-ao-lado-de-meme-sobre-a-prefeitura-de-hoje-no-enem

RESERVADO | poema-antigo-que-exalta-a-mata-diante-de-poema-atual-sobre-queimada-no-enem | Literatura | andradepsageral@gmail.com | 2026-12-21 06:38 -03 | expira 08:38 -03 | EM13LP48
RESERVADO | peca-teatral-que-adapta-um-mito-ligado-ao-rio-da-regiao-no-enem | Literatura | andradepsageral@gmail.com | 2026-12-21 06:38 -03 | expira 08:38 -03 | EM13LP50
RESERVADO | poema-portugues-sobre-emigrante-que-escreve-para-a-familia-distante-no-enem | Literatura | andradepsageral@gmail.com | 2026-12-21 06:38 -03 | expira 08:38 -03 | EM13LP52
RESERVADO | carta-de-leitor-publicada-e-editada-e-o-que-a-edicao-muda-no-sentido-no-enem | Português | andradepsageral@gmail.com | 2026-12-21 06:38 -03 | expira 08:38 -03 | EM13LP01
RESERVADO | anuncio-que-promete-que-voce-merece-um-fim-de-semana-sem-louca-no-enem | Português | andradepsageral@gmail.com | 2026-12-21 06:38 -03 | expira 08:38 -03 | EM13LP07

| campanha-de-alunos-que-mapeia-locais-acessiveis-para-cadeirantes-no-entorno-da-escola-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-21 06:40 -03, expira 08:40 | EM13CHS502 | PUBLICADO |
| conceito-de-evolucao-aplicado-a-linguas-como-se-uma-fosse-mais-evoluida-que-outra-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-21 06:40 -03, expira 08:40 | EM13CHS102 | PUBLICADO |
| darwinismo-social-usado-para-justificar-hierarquia-entre-racas-no-brasil-pos-abolicao-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-21 06:40 -03, expira 08:40 | EM13CHS102 | PUBLICADO |
| idosa-sem-documento-conseguindo-beneficio-so-apos-mutirao-de-defensoria-publica-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-21 06:40 -03, expira 08:40 | EM13CHS605 | PUBLICADO |
| turma-que-monta-argumento-sobre-cotas-usando-dados-de-desempenho-de-cotistas-formados-no-enem | Filosofia | ccbuirapuru@gmail.com | 2026-12-21 06:40 -03, expira 08:40 | EM13CHS103 | PUBLICADO |

RESERVADO | foto-de-microscopio-colorida-artificialmente-sem-aviso-na-legenda-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 06:50 -03 | expira 08:50 | EM13CNT303
RESERVADO | preco-do-tomate-que-cai-na-feira-depois-da-colheita-farta-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 06:50 -03 | expira 08:50 | EM13CHS103
RESERVADO | aula-remota-que-mantem-a-turma-estudando-com-a-escola-fechada-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 06:50 -03 | expira 08:50 | EM13CHS202
RESERVADO | monumento-da-praca-que-homenageia-so-um-lado-da-historia-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 06:50 -03 | expira 08:50 | EM13CHS101
RESERVADO | avenida-que-trava-no-horario-de-saida-das-escolas-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 06:50 -03 | expira 08:50 | EM13CHS103






PUBLICADO | poema-antigo-que-exalta-a-mata-diante-de-poema-atual-sobre-queimada-no-enem | https://www.matematico10.com.br/projetos/B/poema-antigo-que-exalta-a-mata-diante-de-poema-atual-sobre-queimada-no-enem
PUBLICADO | peca-teatral-que-adapta-um-mito-ligado-ao-rio-da-regiao-no-enem | https://www.matematico10.com.br/projetos/B/peca-teatral-que-adapta-um-mito-ligado-ao-rio-da-regiao-no-enem
PUBLICADO | poema-portugues-sobre-emigrante-que-escreve-para-a-familia-distante-no-enem | https://www.matematico10.com.br/projetos/B/poema-portugues-sobre-emigrante-que-escreve-para-a-familia-distante-no-enem
PUBLICADO | carta-de-leitor-publicada-e-editada-e-o-que-a-edicao-muda-no-sentido-no-enem | https://www.matematico10.com.br/projetos/B/carta-de-leitor-publicada-e-editada-e-o-que-a-edicao-muda-no-sentido-no-enem
PUBLICADO | anuncio-que-promete-que-voce-merece-um-fim-de-semana-sem-louca-no-enem | https://www.matematico10.com.br/projetos/B/anuncio-que-promete-que-voce-merece-um-fim-de-semana-sem-louca-no-enem

RESERVADO | slogan-de-padaria-com-inversao-para-destacar-o-pao-que-sai-do-forno-no-enem | Português | andradepsageral@gmail.com | 2026-12-21 07:14 -03 | expira 09:14 -03 | EM13LP08
RESERVADO | manual-de-uma-maquina-de-costura-antiga-herdada-da-avo-no-enem | Português | andradepsageral@gmail.com | 2026-12-21 07:14 -03 | expira 09:14 -03 | EM13LP01
RESERVADO | relato-de-viagem-de-onibus-costurado-por-marcadores-de-tempo-e-lugar-no-enem | Português | andradepsageral@gmail.com | 2026-12-21 07:14 -03 | expira 09:14 -03 | EM13LP02
RESERVADO | conselho-de-amiga-que-comeca-com-talvez-voce-devesse-descansar-no-enem | Português | andradepsageral@gmail.com | 2026-12-21 07:14 -03 | expira 09:14 -03 | EM13LP07
RESERVADO | e-mail-de-reclamacao-sobre-um-liquidificador-que-quebrou-na-primeira-semana-no-enem | Português | andradepsageral@gmail.com | 2026-12-21 07:14 -03 | expira 09:14 -03 | EM13LP02





RESERVADO | slogan-de-padaria-com-inversao-para-destacar-o-pao-que-sai-do-forno-no-enem | Português | andradepsageral@gmail.com | 2026-12-21 09:19 -03 | expira 11:19 -03 | EM13LP08
RESERVADO | manual-de-uma-maquina-de-costura-antiga-herdada-da-avo-no-enem | Português | andradepsageral@gmail.com | 2026-12-21 09:19 -03 | expira 11:19 -03 | EM13LP01
RESERVADO | relato-de-viagem-de-onibus-costurado-por-marcadores-de-tempo-e-lugar-no-enem | Português | andradepsageral@gmail.com | 2026-12-21 09:19 -03 | expira 11:19 -03 | EM13LP02
RESERVADO | conselho-de-amiga-que-comeca-com-talvez-voce-devesse-descansar-no-enem | Português | andradepsageral@gmail.com | 2026-12-21 09:19 -03 | expira 11:19 -03 | EM13LP07
RESERVADO | e-mail-de-reclamacao-sobre-um-liquidificador-que-quebrou-na-primeira-semana-no-enem | Português | andradepsageral@gmail.com | 2026-12-21 09:19 -03 | expira 11:19 -03 | EM13LP02
PUBLICADO | slogan-de-padaria-com-inversao-para-destacar-o-pao-que-sai-do-forno-no-enem | https://www.matematico10.com.br/projetos/B/slogan-de-padaria-com-inversao-para-destacar-o-pao-que-sai-do-forno-no-enem | andradepsageral@gmail.com | 2026-12-21 09:35 -03
PUBLICADO | manual-de-uma-maquina-de-costura-antiga-herdada-da-avo-no-enem | https://www.matematico10.com.br/projetos/B/manual-de-uma-maquina-de-costura-antiga-herdada-da-avo-no-enem | andradepsageral@gmail.com | 2026-12-21 09:35 -03
PUBLICADO | relato-de-viagem-de-onibus-costurado-por-marcadores-de-tempo-e-lugar-no-enem | https://www.matematico10.com.br/projetos/B/relato-de-viagem-de-onibus-costurado-por-marcadores-de-tempo-e-lugar-no-enem | andradepsageral@gmail.com | 2026-12-21 09:35 -03
PUBLICADO | conselho-de-amiga-que-comeca-com-talvez-voce-devesse-descansar-no-enem | https://www.matematico10.com.br/projetos/B/conselho-de-amiga-que-comeca-com-talvez-voce-devesse-descansar-no-enem | andradepsageral@gmail.com | 2026-12-21 09:35 -03
PUBLICADO | e-mail-de-reclamacao-sobre-um-liquidificador-que-quebrou-na-primeira-semana-no-enem | https://www.matematico10.com.br/projetos/B/e-mail-de-reclamacao-sobre-um-liquidificador-que-quebrou-na-primeira-semana-no-enem | andradepsageral@gmail.com | 2026-12-21 09:35 -03

RESERVADO | placa-de-transito-cuja-ordem-das-palavras-gera-dupla-leitura-para-motoristas-no-enem | Português | andradepsageral@gmail.com | 2026-12-21 10:15 -03 | expira 12:15 -03 | EM13LP08
RESERVADO | laudo-de-vistoria-que-sugere-infiltracao-antiga-na-parede-do-banheiro-no-enem | Português | andradepsageral@gmail.com | 2026-12-21 10:15 -03 | expira 12:15 -03 | EM13LP07
RESERVADO | bilhete-do-sindico-no-elevador-sobre-o-conserto-da-bomba-d-agua-no-enem | Português | andradepsageral@gmail.com | 2026-12-21 10:15 -03 | expira 12:15 -03 | EM13LP01
RESERVADO | noticia-que-escreve-que-o-suspeito-teria-fugido-pela-mata-no-enem | Português | andradepsageral@gmail.com | 2026-12-21 10:15 -03 | expira 12:15 -03 | EM13LP07
RESERVADO | roda-de-leitura-na-biblioteca-do-bairro-sobre-um-conto-de-final-aberto-no-enem | Literatura | andradepsageral@gmail.com | 2026-12-21 10:15 -03 | expira 12:15 -03 | EM13LP46
PUBLICADO | placa-de-transito-cuja-ordem-das-palavras-gera-dupla-leitura-para-motoristas-no-enem | https://www.matematico10.com.br/projetos/B/placa-de-transito-cuja-ordem-das-palavras-gera-dupla-leitura-para-motoristas-no-enem | andradepsageral@gmail.com | 2026-12-21 10:25 -03
PUBLICADO | laudo-de-vistoria-que-sugere-infiltracao-antiga-na-parede-do-banheiro-no-enem | https://www.matematico10.com.br/projetos/B/laudo-de-vistoria-que-sugere-infiltracao-antiga-na-parede-do-banheiro-no-enem | andradepsageral@gmail.com | 2026-12-21 10:25 -03
PUBLICADO | bilhete-do-sindico-no-elevador-sobre-o-conserto-da-bomba-d-agua-no-enem | https://www.matematico10.com.br/projetos/B/bilhete-do-sindico-no-elevador-sobre-o-conserto-da-bomba-d-agua-no-enem | andradepsageral@gmail.com | 2026-12-21 10:25 -03
PUBLICADO | noticia-que-escreve-que-o-suspeito-teria-fugido-pela-mata-no-enem | https://www.matematico10.com.br/projetos/B/noticia-que-escreve-que-o-suspeito-teria-fugido-pela-mata-no-enem | andradepsageral@gmail.com | 2026-12-21 10:25 -03
BARRADO | roda-de-leitura-na-biblioteca-do-bairro-sobre-um-conto-de-final-aberto-no-enem | tema semelhante a trilha-literatura-contos-de-anton-tchekhov-subtexto-cotidiano-e-final-aberto | andradepsageral@gmail.com | 2026-12-21 10:25 -03
RESERVADO | defesa-da-abertura-da-biblioteca-aos-sabados-no-enem | Português | andradepsageral@gmail.com | 2026-12-21 11:19 -03 | expira 13:19 -03 | EM13LP05
RESERVADO | recado-na-geladeira-da-republica-sobre-a-limpeza-no-enem | Português | andradepsageral@gmail.com | 2026-12-21 11:19 -03 | expira 13:19 -03 | EM13LP01
RESERVADO | apelido-carinhoso-que-vira-ofensa-na-boca-de-estranho-no-enem | Português | andradepsageral@gmail.com | 2026-12-21 11:19 -03 | expira 13:19 -03 | EM13LP09
RESERVADO | metaforas-da-torcida-para-o-goleiro-inspirado-no-enem | Português | andradepsageral@gmail.com | 2026-12-21 11:19 -03 | expira 13:19 -03 | EM13LP06
RESERVADO | narrativa-indigena-sobre-o-rio-ameacado-por-garimpo-e-seca-no-enem | Literatura | andradepsageral@gmail.com | 2026-12-21 11:19 -03 | expira 13:19 -03 | EM13LP52
PUBLICADO | defesa-da-abertura-da-biblioteca-aos-sabados-no-enem | https://www.matematico10.com.br/projetos/B/defesa-da-abertura-da-biblioteca-aos-sabados-no-enem | andradepsageral@gmail.com | 2026-12-21 11:38 -03
PUBLICADO | recado-na-geladeira-da-republica-sobre-a-limpeza-no-enem | https://www.matematico10.com.br/projetos/B/recado-na-geladeira-da-republica-sobre-a-limpeza-no-enem | andradepsageral@gmail.com | 2026-12-21 11:38 -03
PUBLICADO | apelido-carinhoso-que-vira-ofensa-na-boca-de-estranho-no-enem | https://www.matematico10.com.br/projetos/B/apelido-carinhoso-que-vira-ofensa-na-boca-de-estranho-no-enem | andradepsageral@gmail.com | 2026-12-21 11:38 -03
PUBLICADO | metaforas-da-torcida-para-o-goleiro-inspirado-no-enem | https://www.matematico10.com.br/projetos/B/metaforas-da-torcida-para-o-goleiro-inspirado-no-enem | andradepsageral@gmail.com | 2026-12-21 11:38 -03
PUBLICADO | narrativa-indigena-sobre-o-rio-ameacado-por-garimpo-e-seca-no-enem | https://www.matematico10.com.br/projetos/B/narrativa-indigena-sobre-o-rio-ameacado-por-garimpo-e-seca-no-enem | andradepsageral@gmail.com | 2026-12-21 11:38 -03
RESERVADO | instrucoes-para-montar-estante-sem-ambiguidade-no-enem | Português | andradepsageral@gmail.com | 2026-12-21 12:18 -03 | expira 14:18 -03 | EM13LP02
RESERVADO | nomes-de-pratos-simples-no-cardapio-popular-no-enem | Português | andradepsageral@gmail.com | 2026-12-21 12:18 -03 | expira 14:18 -03 | EM13LP06
RESERVADO | diario-de-personagem-secundario-do-romance-no-enem | Literatura | andradepsageral@gmail.com | 2026-12-21 12:18 -03 | expira 14:18 -03 | EM13LGG602
RESERVADO | cordel-na-feira-rima-que-guarda-a-historia-no-enem | Literatura | andradepsageral@gmail.com | 2026-12-21 12:18 -03 | expira 14:18 -03 | EM13LGG601
RESERVADO | poema-da-janela-do-onibus-voltando-do-trabalho-no-enem | Português | andradepsageral@gmail.com | 2026-12-21 12:18 -03 | expira 14:18 -03 | EM13LP49
PUBLICADO | instrucoes-para-montar-estante-sem-ambiguidade-no-enem | https://www.matematico10.com.br/projetos/B/instrucoes-para-montar-estante-sem-ambiguidade-no-enem | andradepsageral@gmail.com | 2026-12-21 12:44 -03
PUBLICADO | nomes-de-pratos-simples-no-cardapio-popular-no-enem | https://www.matematico10.com.br/projetos/B/nomes-de-pratos-simples-no-cardapio-popular-no-enem | andradepsageral@gmail.com | 2026-12-21 12:44 -03
PUBLICADO | poema-da-janela-do-onibus-voltando-do-trabalho-no-enem | https://www.matematico10.com.br/projetos/B/poema-da-janela-do-onibus-voltando-do-trabalho-no-enem | andradepsageral@gmail.com | 2026-12-21 12:44 -03
BARRADO | cordel-na-feira-rima-que-guarda-a-historia-no-enem | tema semelhante a trilha existente trilha-conhecimentos-gerais-literatura-de-cordel-rimas-xilogravura-e-feiras-nordestinas (contenção 0.50, jaccard 0.22, razão 0.55) | andradepsageral@gmail.com | 2026-12-21 12:44 -03
BARRADO | diario-de-personagem-secundario-do-romance-no-enem | tema semelhante a trilha existente trilha-portugues-spin-off-personagem-secundario-que-ganha-universo-proprio (contenção 0.50, jaccard 0.22, razão 0.61) | andradepsageral@gmail.com | 2026-12-21 12:44 -03
RESERVADO | campanha-de-doacao-de-sangue-que-responde-a-medos-no-enem | Português | andradepsageral@gmail.com | 2026-12-21 13:10 -03 | expira 2026-12-21 15:10 -03 | EM13LP05
RESERVADO | cartaz-de-promocao-com-concordancia-trocada-no-enem | Português | andradepsageral@gmail.com | 2026-12-21 13:10 -03 | expira 2026-12-21 15:10 -03 | EM13LP08
RESERVADO | noticia-do-buraco-na-rua-causa-e-prazo-de-conserto-no-enem | Português | andradepsageral@gmail.com | 2026-12-21 13:10 -03 | expira 2026-12-21 15:10 -03 | EM13LP02
RESERVADO | debate-na-escola-sobre-o-uniforme-completo-no-enem | Português | andradepsageral@gmail.com | 2026-12-21 13:10 -03 | expira 2026-12-21 15:10 -03 | EM13LP05
RESERVADO | cronica-do-proverbio-dito-pela-avo-do-narrador-no-enem | Literatura | andradepsageral@gmail.com | 2026-12-21 13:10 -03 | expira 2026-12-21 15:10 -03 | EM13LP50
RESERVADO | convite-festa-junina-de-escola-rural-no-enem | Português | andradepsageral@gmail.com | 2026-12-21 16:10 -03 | expira 2026-12-21 18:10 -03 | EM13LP01
RESERVADO | anuncio-de-feira-antigo-e-cartaz-atual-no-enem | Português | andradepsageral@gmail.com | 2026-12-21 16:10 -03 | expira 2026-12-21 18:10 -03 | EM13LP01
RESERVADO | carta-de-leitor-por-ciclovia-na-avenida-no-enem | Português | andradepsageral@gmail.com | 2026-12-21 16:10 -03 | expira 2026-12-21 18:10 -03 | EM13LP05
RESERVADO | clube-do-livro-e-romance-de-cartas-no-enem | Literatura | andradepsageral@gmail.com | 2026-12-21 16:10 -03 | expira 2026-12-21 18:10 -03 | EM13LP46
RESERVADO | debate-sobre-poema-da-cidade-de-madrugada-no-enem | Literatura | andradepsageral@gmail.com | 2026-12-21 16:10 -03 | expira 2026-12-21 18:10 -03 | EM13LP46
PUBLICADO | cartaz-de-promocao-com-concordancia-trocada-no-enem | https://www.matematico10.com.br/projetos/B/cartaz-de-promocao-com-concordancia-trocada-no-enem | andradepsageral@gmail.com | 2026-12-21 16:10 -03
PUBLICADO | noticia-do-buraco-na-rua-causa-e-prazo-de-conserto-no-enem | https://www.matematico10.com.br/projetos/B/noticia-do-buraco-na-rua-causa-e-prazo-de-conserto-no-enem | andradepsageral@gmail.com | 2026-12-21 16:10 -03
PUBLICADO | cronica-do-proverbio-dito-pela-avo-do-narrador-no-enem | https://www.matematico10.com.br/projetos/B/cronica-do-proverbio-dito-pela-avo-do-narrador-no-enem | andradepsageral@gmail.com | 2026-12-21 16:10 -03
BARRADO | campanha-de-doacao-de-sangue-que-responde-a-medos-no-enem | reprovado no relatorio da fila 20261221-161911, nao reenviar | andradepsageral@gmail.com | 2026-12-21 16:10 -03
BARRADO | debate-na-escola-sobre-o-uniforme-completo-no-enem | reprovado no relatorio da fila 20261221-161911, nao reenviar | andradepsageral@gmail.com | 2026-12-21 16:10 -03

RESERVADO | abelha-visitando-flores-da-varanda-e-polinizando-a-horta-da-escola-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 16:47 -03 | expira 2026-12-21 18:47 -03 | EM13CNT303
RESERVADO | abelhas-polinizadoras-agrotoxicos-lavouras-mel-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 16:47 -03 | expira 2026-12-21 18:47 -03 | EM13CHS301
RESERVADO | aco-verde-hidrogenio-siderurgia-emissoes-fornos-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 16:47 -03 | expira 2026-12-21 18:47 -03 | EM13CHS302
RESERVADO | adolescente-cobrada-pela-roupa-enquanto-meninos-nao-sao-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 16:47 -03 | expira 2026-12-21 18:47 -03 | EM13CHS401
RESERVADO | adolescente-expulso-de-casa-acolhido-pela-rede-de-protecao-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 16:47 -03 | expira 2026-12-21 18:47 -03 | EM13CHS605
RESERVADO | adolescente-que-traduz-documentos-para-pais-imigrantes-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 16:47 -03 | expira 2026-12-21 18:47 -03 | EM13CHS401
RESERVADO | adultos-numerosos-e-poucas-criancas-por-familia-na-mesma-decada-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 16:47 -03 | expira 2026-12-21 18:47 -03 | EM13CHS201
RESERVADO | agencia-reguladora-multando-operadora-que-corta-internet-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 16:47 -03 | expira 2026-12-21 18:47 -03 | EM13CHS403
RESERVADO | agricultores-familiares-marchando-por-credito-e-estrada-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 16:47 -03 | expira 2026-12-21 18:47 -03 | EM13CHS402
RESERVADO | agua-da-chuva-captada-do-telhado-para-regar-plantas-e-lavar-o-quintal-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 16:47 -03 | expira 2026-12-21 18:47 -03 | EM13CNT303
RESERVADO | agua-morna-correndo-para-o-sul-ao-longo-da-costa-brasileira-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 16:47 -03 | expira 2026-12-21 18:47 -03 | EM13CHS302
RESERVADO | album-de-familia-impresso-comparado-a-galeria-infinita-do-celular-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 16:47 -03 | expira 2026-12-21 18:47 -03 | EM13CHS501
RESERVADO | alfabeto-fenicio-letras-simples-viajando-com-mercadores-do-mediterraneo-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 16:47 -03 | expira 2026-12-21 18:47 -03 | EM13CHS101
RESERVADO | aluminio-reciclado-latas-coleta-energia-economizada-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 16:47 -03 | expira 2026-12-21 18:47 -03 | EM13CHS301
RESERVADO | aluna-cega-sem-livro-em-braille-na-aula-de-ciencias-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 16:47 -03 | expira 2026-12-21 18:47 -03 | EM13CHS401
RESERVADO | aluna-negra-com-trancas-questionada-sobre-o-cabelo-na-escola-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 16:47 -03 | expira 2026-12-21 18:47 -03 | EM13CHS401
RESERVADO | aluna-que-cuida-dos-irmaos-e-falta-as-aulas-de-segunda-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 16:47 -03 | expira 2026-12-21 18:47 -03 | EM13CHS606
RESERVADO | aluno-negro-punido-com-mais-rigor-pela-mesma-infracao-escolar-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 16:47 -03 | expira 2026-12-21 18:47 -03 | EM13CHS401
RESERVADO | aluno-sem-internet-em-casa-fazendo-trabalho-na-lan-house-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 16:47 -03 | expira 2026-12-21 18:47 -03 | EM13CHS606
RESERVADO | alunos-medindo-com-regua-no-papel-a-distancia-entre-escola-e-padaria-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 16:47 -03 | expira 2026-12-21 18:47 -03 | EM13CHS106
RESERVADO | anestesico-lidocaina-bloqueando-sinal-de-dor-em-tratamento-dentario-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 16:47 -03 | expira 2026-12-21 18:47 -03 | EM13CNT104
RESERVADO | anuncio-de-aposta-esportiva-na-camisa-do-time-e-na-transmissao-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 16:47 -03 | expira 2026-12-21 18:47 -03 | EM13CHS303
RESERVADO | anuncio-de-fragrancia-que-vende-sucesso-em-vez-de-cheiro-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 16:47 -03 | expira 2026-12-21 18:47 -03 | EM13CHS303
RESERVADO | anuncio-prometendo-renda-rapida-sem-esforco-atraindo-quem-esta-endividado-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 16:47 -03 | expira 2026-12-21 18:47 -03 | EM13CHS202
RESERVADO | apelido-de-familia-que-so-faz-sentido-dentro-de-casa-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 16:47 -03 | expira 2026-12-21 18:47 -03 | EM13CHS501
RESERVADO | aposentada-que-ensina-croche-e-aprende-celular-com-neta-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 16:47 -03 | expira 2026-12-21 18:47 -03 | EM13CHS401
RESERVADO | aposentado-rural-provando-decadas-de-roca-sem-carteira-assinada-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 16:47 -03 | expira 2026-12-21 18:47 -03 | EM13CHS202
RESERVADO | aqueduto-romano-agua-corrente-chegando-as-cidades-do-imperio-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 16:47 -03 | expira 2026-12-21 18:47 -03 | EM13CHS101
RESERVADO | artista-negro-convidado-so-para-falar-de-racismo-na-midia-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 16:47 -03 | expira 2026-12-21 18:47 -03 | EM13CHS401
RESERVADO | arvore-plantada-na-calcada-sombreando-a-casa-e-abrigando-passarinhos-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 16:47 -03 | expira 2026-12-21 18:47 -03 | EM13CNT303
RESERVADO | arvores-de-rua-sombreando-ponto-de-onibus-em-avenida-asfaltada-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 16:47 -03 | expira 2026-12-21 18:47 -03 | EM13CHS206
RESERVADO | asfalto-do-centro-mais-quente-que-o-parque-arborizado-durante-a-noite-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 16:47 -03 | expira 2026-12-21 18:47 -03 | EM13CHS206
RESERVADO | aspirina-inibindo-enzima-da-dor-a-partir-de-composto-da-casca-do-salgueiro-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 16:47 -03 | expira 2026-12-21 18:47 -03 | EM13CNT104
RESERVADO | assembleia-de-bairro-votando-prioridade-entre-praca-e-postinho-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 16:47 -03 | expira 2026-12-21 18:47 -03 | EM13CHS502
RESERVADO | assentamento-de-reforma-agraria-recebendo-credito-e-assistencia-tecnica-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 16:47 -03 | expira 2026-12-21 18:47 -03 | EM13CHS205
RESERVADO | assinatura-de-streaming-dividida-entre-quatro-familias-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 16:47 -03 | expira 2026-12-21 18:47 -03 | EM13CHS303
RESERVADO | assinatura-esquecida-cobrando-todo-mes-sem-uso-do-servico-contratado-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 16:47 -03 | expira 2026-12-21 18:47 -03 | EM13CHS202
RESERVADO | aterramento-de-tomada-protegendo-usuario-contra-fuga-de-corrente-perigosa-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 16:47 -03 | expira 2026-12-21 18:47 -03 | EM13CNT306
RESERVADO | aula-gravada-assistida-no-onibus-por-aluno-que-trabalha-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 16:47 -03 | expira 2026-12-21 18:47 -03 | EM13CHS202
RESERVADO | avaliacao-de-cinco-estrelas-que-decide-o-futuro-do-motorista-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 16:47 -03 | expira 2026-12-21 18:47 -03 | EM13CHS403
RESERVADO | avaliacao-externa-que-rankeia-escolas-e-pune-as-mais-pobres-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 16:47 -03 | expira 2026-12-21 18:47 -03 | EM13CHS606
RESERVADO | avo-que-cuida-dos-netos-para-a-filha-poder-trabalhar-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 16:47 -03 | expira 2026-12-21 18:47 -03 | EM13CHS401
RESERVADO | avos-que-criam-netos-para-filhos-trabalharem-em-outra-cidade-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 16:47 -03 | expira 2026-12-21 18:47 -03 | EM13CHS401
RESERVADO | azeite-vinagre-molho-salada-separando-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 16:47 -03 | expira 2026-12-21 18:47 -03 | EM13CNT107
RESERVADO | bairro-com-pre-natal-e-saneamento-reduzindo-mortes-de-bebes-no-primeiro-ano-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 16:47 -03 | expira 2026-12-21 18:47 -03 | EM13CHS201
RESERVADO | bairro-majoritariamente-negro-com-menos-onibus-a-noite-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 16:47 -03 | expira 2026-12-21 18:47 -03 | EM13CHS606
RESERVADO | bairro-sem-mercado-obrigando-morador-a-viajar-longe-para-comprar-comida-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 16:47 -03 | expira 2026-12-21 18:47 -03 | EM13CHS103
RESERVADO | balcao-da-prefeitura-que-exige-certidao-que-so-ela-emite-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 16:47 -03 | expira 2026-12-21 18:47 -03 | EM13CHS501
RESERVADO | banco-de-sementes-crioulas-guardadas-por-familias-camponesas-da-regiao-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 16:47 -03 | expira 2026-12-21 18:47 -03 | EM13CHS302
RESERVADO | biblioteca-de-bairro-mantida-por-doacoes-e-voluntarios-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 16:47 -03 | expira 2026-12-21 18:47 -03 | EM13CHS401

RESERVADO | biblioteca-escolar-fechada-por-falta-de-funcionario-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 16:56 -03 | expira 2026-12-21 18:56 -03 | EM13CHS303
RESERVADO | biblioteca-itinerante-em-barco-levando-livros-a-comunidades-ribeirinhas-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 16:56 -03 | expira 2026-12-21 18:56 -03 | EM13LGG601
RESERVADO | bilhete-unico-com-integracao-entre-onibus-e-trem-na-mesma-viagem-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 16:56 -03 | expira 2026-12-21 18:56 -03 | EM13CHS206
RESERVADO | biodigestores-granjas-suinos-biogas-eletricidade-rural-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 16:56 -03 | expira 2026-12-21 18:56 -03 | EM13CHS302
RESERVADO | boca-larga-de-rio-onde-a-mare-empurra-agua-salgada-para-dentro-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 16:56 -03 | expira 2026-12-21 18:56 -03 | EM13CHS302
RESERVADO | bocha-paralimpica-precisao-estrategia-e-lancamento-da-bola-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 16:56 -03 | expira 2026-12-21 18:56 -03 | EM13LGG503
RESERVADO | boi-criado-solto-em-pasto-extenso-com-baixa-lotacao-por-hectare-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 16:56 -03 | expira 2026-12-21 18:56 -03 | EM13CHS302
RESERVADO | bossa-nova-batida-de-violao-e-canto-baixo-no-apartamento-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 16:56 -03 | expira 2026-12-21 18:56 -03 | EM13LGG602
RESERVADO | brecho-de-roupas-usadas-que-vira-loja-da-moda-consciente-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 16:56 -03 | expira 2026-12-21 18:56 -03 | EM13CHS303
RESERVADO | cabelo-crespo-assumido-depois-de-anos-de-alisamento-para-entrevista-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 16:56 -03 | expira 2026-12-21 18:56 -03 | EM13CHS502
RESERVADO | cacimba-rasa-secando-quando-o-nivel-subterraneo-baixa-na-seca-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 16:56 -03 | expira 2026-12-21 18:56 -03 | EM13CHS302
RESERVADO | cadeirante-impedido-de-entrar-em-onibus-sem-elevador-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 16:56 -03 | expira 2026-12-21 18:56 -03 | EM13CHS605
RESERVADO | caixa-dagua-de-bairro-alto-que-recebe-agua-so-em-horarios-alternados-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 16:56 -03 | expira 2026-12-21 18:56 -03 | EM13CHS206
RESERVADO | caixas-aco-padronizadas-guindastes-navios-comercio-planetario-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 16:56 -03 | expira 2026-12-21 18:56 -03 | EM13CHS302
RESERVADO | calcada-quebrada-obrigando-pedestre-a-descer-para-a-rua-movimentada-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 16:56 -03 | expira 2026-12-21 18:56 -03 | EM13CHS202
RESERVADO | calcados-vietna-fabricas-marcas-esportivas-exportacao-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 16:56 -03 | expira 2026-12-21 18:56 -03 | EM13CHS302
RESERVADO | calda-de-acucar-saturada-cristalizando-ao-esfriar-sobre-morangos-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 16:56 -03 | expira 2026-12-21 18:56 -03 | EM13CNT101
RESERVADO | call-centers-filipinas-atendimento-noturno-ingles-servicos-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 16:56 -03 | expira 2026-12-21 18:56 -03 | EM13CHS302
RESERVADO | cameras-de-monitoramento-no-centro-e-debate-sobre-privacidade-de-quem-circula-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 16:56 -03 | expira 2026-12-21 18:56 -03 | EM13CHS205
RESERVADO | canais-levando-agua-para-acudes-do-interior-seco-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 16:56 -03 | expira 2026-12-21 18:56 -03 | EM13CHS302
RESERVADO | cancelamento-de-artista-depois-de-video-antigo-resgatado-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 16:56 -03 | expira 2026-12-21 18:56 -03 | EM13CHS202
RESERVADO | candidata-com-menos-tempo-de-tv-na-campanha-eleitoral-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 16:56 -03 | expira 2026-12-21 18:56 -03 | EM13CHS606
RESERVADO | candidata-jovem-de-periferia-financiando-campanha-com-doacoes-pequenas-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 16:56 -03 | expira 2026-12-21 18:56 -03 | EM13CHS402
RESERVADO | carimbo-paraense-saia-rodada-tambor-curimbo-e-danca-de-par-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 16:56 -03 | expira 2026-12-21 18:56 -03 | EM13CHS104
RESERVADO | carregador-de-notebook-esquentando-durante-carga-rapida-da-bateria-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 16:56 -03 | expira 2026-12-21 18:56 -03 | EM13CNT107
RESERVADO | carro-compartilhado-por-vizinhos-para-ir-ao-trabalho-no-mesmo-horario-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 16:56 -03 | expira 2026-12-21 18:56 -03 | EM13CHS202
RESERVADO | carta-serrana-em-que-um-centimetro-vale-quinhentos-metros-no-terreno-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 16:56 -03 | expira 2026-12-21 18:56 -03 | EM13CHS106
RESERVADO | cartao-de-credito-oferecido-na-porta-da-loja-para-jovem-sem-renda-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 16:56 -03 | expira 2026-12-21 18:56 -03 | EM13CHS303
RESERVADO | cartorio-registrando-nascimento-de-crianca-sem-documento-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 16:56 -03 | expira 2026-12-21 18:56 -03 | EM13CHS605
RESERVADO | casal-homoafetivo-registrando-filho-com-duas-maes-no-cartorio-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 16:56 -03 | expira 2026-12-21 18:56 -03 | EM13CHS401
RESERVADO | casal-jovem-adiando-filhos-por-inseguranca-no-emprego-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 16:56 -03 | expira 2026-12-21 18:56 -03 | EM13CHS402
RESERVADO | casal-que-mora-com-os-sogros-para-economizar-o-aluguel-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 16:56 -03 | expira 2026-12-21 18:56 -03 | EM13CHS401
RESERVADO | catedral-gotica-arco-ogival-vitrais-e-luz-colorida-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 16:56 -03 | expira 2026-12-21 18:56 -03 | EM13LGG602
RESERVADO | cbam-carbono-fronteira-bloco-europeu-aco-brasileiro-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 16:56 -03 | expira 2026-12-21 18:56 -03 | EM13CHS302
RESERVADO | celular-trocado-todo-ano-mesmo-com-o-antigo-funcionando-bem-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 16:56 -03 | expira 2026-12-21 18:56 -03 | EM13CHS303
RESERVADO | centrifugacao-separando-plasma-de-celulas-em-exame-de-sangue-hospitalar-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 16:56 -03 | expira 2026-12-21 18:56 -03 | EM13CNT301
RESERVADO | ceramica-marajoara-grafismo-e-urnas-da-ilha-de-marajo-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 16:56 -03 | expira 2026-12-21 18:56 -03 | EM13CHS104
RESERVADO | ceramica-refrataria-revestindo-forno-de-padaria-em-alta-temperatura-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 16:56 -03 | expira 2026-12-21 18:56 -03 | EM13CNT307
RESERVADO | cerrado-convertido-em-lavoura-com-silos-novos-na-beira-da-rodovia-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 16:56 -03 | expira 2026-12-21 18:56 -03 | EM13CHS302
RESERVADO | cestaria-indigena-fibras-trancadas-e-padroes-de-cada-povo-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 16:56 -03 | expira 2026-12-21 18:56 -03 | EM13CHS104
RESERVADO | chagos-diego-garcia-base-militar-indico-mauricio-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 16:56 -03 | expira 2026-12-21 18:56 -03 | EM13CHS204
RESERVADO | chegada-a-lua-apollo-astronautas-e-transmissao-pela-televisao-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 16:56 -03 | expira 2026-12-21 18:56 -03 | EM13CNT303
RESERVADO | cheque-especial-usado-todo-mes-como-se-fosse-parte-do-salario-recebido-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 16:56 -03 | expira 2026-12-21 18:56 -03 | EM13CHS103
RESERVADO | chip-de-celular-integrando-bilhoes-de-transistores-em-area-minuscula-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 16:56 -03 | expira 2026-12-21 18:56 -03 | EM13CNT308
RESERVADO | chipre-divisao-norte-sul-zona-tampao-onu-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 16:56 -03 | expira 2026-12-21 18:56 -03 | EM13CHS205
RESERVADO | chumbo-em-tinta-antiga-descascando-na-parede-de-escola-velha-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 16:56 -03 | expira 2026-12-21 18:56 -03 | EM13CNT104
RESERVADO | chuva-persistente-quando-ar-quente-e-ar-frio-se-encontram-e-disputam-espaco-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 16:56 -03 | expira 2026-12-21 18:56 -03 | EM13CHS206
RESERVADO | ciclovia-conectando-campus-universitario-a-bairros-residenciais-vizinhos-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 16:56 -03 | expira 2026-12-21 18:56 -03 | EM13CHS206
RESERVADO | ciclovia-protegida-ligando-bairro-residencial-ao-centro-comercial-da-cidade-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 16:56 -03 | expira 2026-12-21 18:56 -03 | EM13CHS202
RESERVADO | cidade-a-montante-poluidora-e-cidade-a-jusante-sem-agua-limpa-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 16:56 -03 | expira 2026-12-21 18:56 -03 | EM13CHS302
RESERVADO | cidade-alta-na-serra-mais-fria-que-a-vizinha-ao-pe-da-montanha-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:12 -03 | expira 2026-12-21 19:12 -03 | EM13CHS206
RESERVADO | cidade-litoranea-com-temperatura-amena-o-ano-inteiro-perto-do-mar-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:12 -03 | expira 2026-12-21 19:12 -03 | EM13CHS206
RESERVADO | cidade-litoranea-que-dobra-de-populacao-na-temporada-de-veraneio-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:12 -03 | expira 2026-12-21 19:12 -03 | EM13CHS201
RESERVADO | cidade-mineradora-que-cresce-depressa-com-chegada-de-trabalhadores-de-fora-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:12 -03 | expira 2026-12-21 19:12 -03 | EM13CHS201
RESERVADO | cinema-de-rua-que-fecha-depois-da-chegada-do-shopping-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 17:12 -03 | expira 2026-12-21 19:12 -03 | EM13CHS103
RESERVADO | cinema-dos-irmaos-lumiere-projecao-publica-de-imagens-em-movimento-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 17:12 -03 | expira 2026-12-21 19:12 -03 | EM13LGG101
RESERVADO | cinturao-de-nuvens-sobre-o-equador-que-sobe-e-desce-com-as-estacoes-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:12 -03 | expira 2026-12-21 19:12 -03 | EM13CHS206
RESERVADO | clube-de-leitura-de-mulheres-que-discute-romance-e-vida-real-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:12 -03 | expira 2026-12-21 19:12 -03 | EM13CHS401
RESERVADO | cobertura-vegetal-sobre-laje-retendo-precipitacao-e-refrescando-apartamentos-do-predio-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 17:12 -03 | expira 2026-12-21 19:12 -03 | EM13CNT303
RESERVADO | colecao-de-discos-de-vinil-herdada-e-ouvida-com-amigos-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:12 -03 | expira 2026-12-21 19:12 -03 | EM13CHS501
RESERVADO | coleta-seletiva-no-condominio-com-lixeiras-coloridas-separando-papel-vidro-e-metal-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 17:12 -03 | expira 2026-12-21 19:12 -03 | EM13CNT303
RESERVADO | coletivo-de-jovens-restaurando-quadra-abandonada-do-bairro-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:12 -03 | expira 2026-12-21 19:12 -03 | EM13CHS403
RESERVADO | coletivo-de-maes-ocupando-praca-por-creche-no-bairro-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:12 -03 | expira 2026-12-21 19:12 -03 | EM13CHS501
RESERVADO | coletivo-negro-organizando-aulao-e-denunciando-racismo-na-escola-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:12 -03 | expira 2026-12-21 19:12 -03 | EM13CHS401
RESERVADO | colheitadeira-mecanizada-dispensando-turmas-de-cortadores-de-cana-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:12 -03 | expira 2026-12-21 19:12 -03 | EM13CHS201
RESERVADO | colirio-com-concentracao-exata-para-nao-irritar-a-cornea-do-olho-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 17:12 -03 | expira 2026-12-21 19:12 -03 | EM13CNT101
RESERVADO | colmeias-enfraquecidas-apos-inseticida-aplicado-na-florada-do-laranjal-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:12 -03 | expira 2026-12-21 19:12 -03 | EM13CHS302
RESERVADO | combustivel-sustentavel-aviacao-oleos-residuais-aeroportos-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:12 -03 | expira 2026-12-21 19:12 -03 | EM13CHS302
RESERVADO | compostagem-de-restos-da-feira-livre-virando-adubo-para-hortas-do-bairro-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:12 -03 | expira 2026-12-21 19:12 -03 | EM13CHS302
RESERVADO | composteira-domestica-transformando-casca-de-fruta-em-adubo-para-a-horta-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 17:12 -03 | expira 2026-12-21 19:12 -03 | EM13CNT303
RESERVADO | compra-de-material-escolar-marcada-pelo-personagem-da-moda-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:12 -03 | expira 2026-12-21 19:12 -03 | EM13CHS303
RESERVADO | comprimido-inteiro-comparado-com-triturado-dissolvendo-em-agua-morna-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 17:12 -03 | expira 2026-12-21 19:12 -03 | EM13CNT301
RESERVADO | comunidade-negra-rural-ameacada-de-expulsao-por-fazendeiro-vizinho-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:12 -03 | expira 2026-12-21 19:12 -03 | EM13CHS606
RESERVADO | comunidades-ribeirinhas-dispersas-recebendo-escola-e-saude-por-barco-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:12 -03 | expira 2026-12-21 19:12 -03 | EM13CHS201
RESERVADO | concurso-publico-com-edital-e-prova-cega-para-vaga-de-enfermeiro-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:12 -03 | expira 2026-12-21 19:12 -03 | EM13CHS501
RESERVADO | congada-festa-do-rosario-com-tambores-e-reinado-negro-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 17:12 -03 | expira 2026-12-21 19:12 -03 | EM13CHS104
RESERVADO | conjunto-habitacional-distante-dos-empregos-e-com-onibus-demorado-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:12 -03 | expira 2026-12-21 19:12 -03 | EM13CHS204
RESERVADO | conservante-sorbato-impedindo-mofo-em-queijo-fatiado-embalado-a-vacuo-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 17:12 -03 | expira 2026-12-21 19:12 -03 | EM13CNT104
RESERVADO | consumidor-cobrado-por-servico-que-nunca-contratou-no-celular-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:12 -03 | expira 2026-12-21 19:12 -03 | EM13CHS403
RESERVADO | consumo-consciente-escolhendo-produto-duravel-em-vez-de-descartavel-barato-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 17:12 -03 | expira 2026-12-21 19:12 -03 | EM13CHS202
RESERVADO | cooperativa-de-vinho-da-serra-juntando-uvas-de-pequenas-propriedades-familiares-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:12 -03 | expira 2026-12-21 19:12 -03 | EM13CHS302
RESERVADO | cordilheira-alta-nascendo-do-encontro-lento-de-blocos-da-crosta-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:12 -03 | expira 2026-12-21 19:12 -03 | EM13CHS206
RESERVADO | corredor-lobito-angola-congo-zambia-cobre-atlantico-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:12 -03 | expira 2026-12-21 19:12 -03 | EM13CHS302
RESERVADO | corredores-verdes-ligando-fragmentos-florestais-fauna-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:12 -03 | expira 2026-12-21 19:12 -03 | EM13CHS301
RESERVADO | corrego-canalizado-que-acelera-a-agua-e-alaga-bairro-mais-abaixo-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:12 -03 | expira 2026-12-21 19:12 -03 | EM13CHS206
RESERVADO | corrego-do-sertao-que-corre-na-chuva-e-some-na-estacao-seca-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:12 -03 | expira 2026-12-21 19:12 -03 | EM13CHS302
RESERVADO | correlacao-entre-venda-de-sorvete-e-afogamento-no-mesmo-verao-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 17:12 -03 | expira 2026-12-21 19:12 -03 | EM13CNT303
RESERVADO | corrida-de-orientacao-mapa-bussola-e-pontos-de-controle-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 17:12 -03 | expira 2026-12-21 19:12 -03 | EM13CHS106
RESERVADO | costureira-paga-por-peca-em-oficina-terceirizada-sem-registro-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:12 -03 | expira 2026-12-21 19:12 -03 | EM13CHS403
RESERVADO | cotas-na-universidade-e-permanencia-de-estudantes-pobres-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:12 -03 | expira 2026-12-21 19:12 -03 | EM13CHS401
RESERVADO | cpi-da-camara-investigando-contrato-de-merenda-escolar-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:12 -03 | expira 2026-12-21 19:12 -03 | EM13CHS502
RESERVADO | crianca-negra-sem-personagens-parecidos-nos-livros-da-escola-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:12 -03 | expira 2026-12-21 19:12 -03 | EM13CHS401
RESERVADO | crianca-ribeirinha-registrada-tardiamente-por-falta-de-cartorio-perto-de-casa-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:12 -03 | expira 2026-12-21 19:12 -03 | EM13CHS201
RESERVADO | cristais-de-acucar-crescendo-em-palito-dentro-de-xarope-saturado-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 17:12 -03 | expira 2026-12-21 19:12 -03 | EM13CNT301
RESERVADO | cromatografia-gasosa-detectando-residuo-de-pesticida-em-morango-de-feira-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 17:12 -03 | expira 2026-12-21 19:12 -03 | EM13CNT301
RESERVADO | croqui-desenhado-por-pescadores-marcando-pedras-e-correntes-que-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:12 -03 | expira 2026-12-21 19:12 -03 | EM13CHS106
RESERVADO | cuidadora-de-idosa-contratada-como-autonoma-pela-familia-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:12 -03 | expira 2026-12-21 19:12 -03 | EM13CHS401
RESERVADO | cupom-de-desconto-que-exige-cadastro-e-entrega-de-dados-pessoais-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:12 -03 | expira 2026-12-21 19:12 -03 | EM13CHS202
RESERVADO | curriculo-com-foto-descartado-antes-da-entrevista-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:12 -03 | expira 2026-12-21 19:12 -03 | EM13CHS401
RESERVADO | curriculo-escolar-sem-historia-africana-e-indigena-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:12 -03 | expira 2026-12-21 19:12 -03 | EM13CHS101
RESERVADO | debate-eleitoral-em-que-candidatos-evitam-falar-de-saneamento-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:12 -03 | expira 2026-12-21 19:12 -03 | EM13CHS503
RESERVADO | decomposicao-da-agua-oxigenada-liberando-oxigenio-sobre-ferida-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 17:12 -03 | expira 2026-12-21 19:12 -03 | EM13CNT101
RESERVADO | degrau-ingreme-entre-o-litoral-baixo-e-o-planalto-do-interior-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:12 -03 | expira 2026-12-21 19:12 -03 | EM13CHS206
RESERVADO | degrau-plano-ao-lado-do-rio-marcando-um-antigo-nivel-das-aguas-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:12 -03 | expira 2026-12-21 19:12 -03 | EM13CHS206
RESERVADO | desafio-viral-perigoso-imitado-por-adolescentes-em-busca-de-curtidas-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:12 -03 | expira 2026-12-21 19:12 -03 | EM13CHS202
RESERVADO | desconto-a-vista-comparado-ao-parcelamento-sem-juros-anunciado-na-vitrine-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 17:12 -03 | expira 2026-12-21 19:12 -03 | EM13CHS103
RESERVADO | desenho-de-memoria-do-trajeto-de-casa-ate-a-escola-com-predios-conhecidos-no-caminho-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:12 -03 | expira 2026-12-21 19:12 -03 | EM13CHS106
RESERVADO | deserto-quente-de-dia-e-frio-de-noite-longa-de-ceu-limpo-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:12 -03 | expira 2026-12-21 19:12 -03 | EM13CHS206
RESERVADO | desperdicio-de-alimento-na-geladeira-com-sobra-esquecida-ate-estragar-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 17:12 -03 | expira 2026-12-21 19:12 -03 | EM13CHS103
RESERVADO | detergente-cauda-apolar-gordura-frigideira-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 17:12 -03 | expira 2026-12-21 19:12 -03 | EM13CNT107

RESERVADO | dia-dos-mortos-no-mexico-altares-flores-e-memoria-dos-antepassados-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 17:29 -03 | expira 2026-12-21 19:29 -03 | EM13CHS104
RESERVADO | diarista-que-perde-todas-as-diarias-quando-fica-doente-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:29 -03 | expira 2026-12-21 19:29 -03 | EM13CHS402
RESERVADO | direitos-transmissao-futebol-plataformas-streaming-torcedores-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:29 -03 | expira 2026-12-21 19:29 -03 | EM13CHS303
RESERVADO | docente-sobrecarregada-entre-aulas-filhos-e-mae-doente-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:29 -03 | expira 2026-12-21 19:29 -03 | EM13CHS402
RESERVADO | documento-oficial-que-contradiz-o-nome-usado-na-sala-de-aula-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:29 -03 | expira 2026-12-21 19:29 -03 | EM13CHS502
RESERVADO | drone-que-entrega-remedio-em-comunidade-isolada-pela-enchente-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 17:29 -03 | expira 2026-12-21 19:29 -03 | EM13CHS202
RESERVADO | eclusa-elevando-barcos-para-vencer-o-desnivel-entre-dois-trechos-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:29 -03 | expira 2026-12-21 19:29 -03 | EM13CHS302
RESERVADO | ecoponto-de-bairro-recebendo-movel-velho-e-entulho-de-pequena-reforma-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:29 -03 | expira 2026-12-21 19:29 -03 | EM13CHS302
RESERVADO | emprestimo-com-juro-alto-para-pagar-divida-antiga-virando-bola-de-neve-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 17:29 -03 | expira 2026-12-21 19:29 -03 | EM13CHS103
RESERVADO | emulsificante-lecitina-mantendo-maionese-caseira-sem-separar-o-oleo-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 17:29 -03 | expira 2026-12-21 19:29 -03 | EM13CNT104
RESERVADO | encapsulamento-chips-malasia-fabricas-semicondutores-asia-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:29 -03 | expira 2026-12-21 19:29 -03 | EM13CHS302
RESERVADO | energia-mares-coreia-sul-barragem-baia-sihwa-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:29 -03 | expira 2026-12-21 19:29 -03 | EM13CHS302
RESERVADO | engenheira-interrompida-em-reuniao-de-obra-pelos-colegas-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:29 -03 | expira 2026-12-21 19:29 -03 | EM13CHS401
RESERVADO | ensino-noturno-para-jovens-que-trabalham-durante-o-dia-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:29 -03 | expira 2026-12-21 19:29 -03 | EM13CHS403
RESERVADO | entrega-por-aplicativo-que-chega-de-moto-em-condominio-fechado-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:29 -03 | expira 2026-12-21 19:29 -03 | EM13CHS403
RESERVADO | enxofre-combustivel-navios-porto-ar-costeiro-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:29 -03 | expira 2026-12-21 19:29 -03 | EM13CHS301
RESERVADO | enzima-amilase-quebrando-amido-do-pao-ainda-na-boca-durante-mastigacao-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 17:29 -03 | expira 2026-12-21 19:29 -03 | EM13CNT101
RESERVADO | equipe-de-resgate-recebendo-latitude-e-longitude-de-um-barco-a-deriva-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:29 -03 | expira 2026-12-21 19:29 -03 | EM13CHS106
RESERVADO | escalada-esportiva-em-parede-de-agarras-e-corda-de-seguranca-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 17:29 -03 | expira 2026-12-21 19:29 -03 | EM13LGG501
RESERVADO | escola-em-tempo-integral-com-almoco-e-oficinas-a-tarde-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:29 -03 | expira 2026-12-21 19:29 -03 | EM13CHS606
RESERVADO | escrita-cuneiforme-em-argila-registros-da-mesopotamia-antiga-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 17:29 -03 | expira 2026-12-21 19:29 -03 | EM13CHS101
RESERVADO | escritura-e-registro-de-lote-em-loteamento-antigo-sem-documentacao-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:29 -03 | expira 2026-12-21 19:29 -03 | EM13CHS204
RESERVADO | esgrima-florete-toque-eletronico-e-prioridade-no-assalto-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 17:29 -03 | expira 2026-12-21 19:29 -03 | EM13LGG501
RESERVADO | especialista-entrevistado-fora-da-area-dele-opinando-sobre-vacina-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 17:29 -03 | expira 2026-12-21 19:29 -03 | EM13CNT303
RESERVADO | estacionamento-rotativo-no-centro-liberando-vaga-para-clientes-das-lojas-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 17:29 -03 | expira 2026-12-21 19:29 -03 | EM13CHS103
RESERVADO | estreito-bab-el-mandeb-navios-mar-vermelho-desvio-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:29 -03 | expira 2026-12-21 19:29 -03 | EM13CHS204
RESERVADO | estudante-que-trabalha-de-madrugada-e-dorme-na-aula-da-manha-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:29 -03 | expira 2026-12-21 19:29 -03 | EM13CHS402
RESERVADO | estudantes-internacionais-universidades-rankings-mobilidade-global-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:29 -03 | expira 2026-12-21 19:29 -03 | EM13CHS303
RESERVADO | estudantes-secundaristas-ocupando-escola-contra-fechamento-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:29 -03 | expira 2026-12-21 19:29 -03 | EM13CHS501
RESERVADO | estudantes-sem-aulas-de-matematica-por-meses-seguidos-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:29 -03 | expira 2026-12-21 19:29 -03 | EM13CHS606
RESERVADO | etanol-milho-centro-oeste-usinas-racao-ddg-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:29 -03 | expira 2026-12-21 19:29 -03 | EM13CHS302
RESERVADO | fado-de-lisboa-guitarra-portuguesa-e-canto-da-saudade-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 17:29 -03 | expira 2026-12-21 19:29 -03 | EM13LGG602
RESERVADO | faixa-de-pedestre-respeitada-por-motoristas-na-porta-da-escola-municipal-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 17:29 -03 | expira 2026-12-21 19:29 -03 | EM13CHS202
RESERVADO | faixa-de-pedestres-elevada-em-frente-a-escola-de-rua-movimentada-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:29 -03 | expira 2026-12-21 19:29 -03 | EM13CHS205
RESERVADO | faixas-de-capim-em-contorno-segurando-solo-de-lavoura-inclinada-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:29 -03 | expira 2026-12-21 19:29 -03 | EM13CHS302
RESERVADO | fake-news-sobre-fechamento-de-escolas-espalhada-em-grupos-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:29 -03 | expira 2026-12-21 19:29 -03 | EM13CHS202
RESERVADO | falsificacao-marcas-luxo-comercio-informal-fronteiras-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:29 -03 | expira 2026-12-21 19:29 -03 | EM13CHS302
RESERVADO | familia-do-sertao-deixando-a-roca-depois-de-anos-seguidos-de-seca-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:29 -03 | expira 2026-12-21 19:29 -03 | EM13CHS201
RESERVADO | familia-em-casa-de-um-comodo-sem-privacidade-para-estudar-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:29 -03 | expira 2026-12-21 19:29 -03 | EM13CHS606
RESERVADO | familia-que-gasta-metade-da-renda-com-aluguel-de-quarto-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:29 -03 | expira 2026-12-21 19:29 -03 | EM13CHS606
RESERVADO | familias-filipinas-com-marinheiros-embarcados-enviando-renda-para-casa-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:29 -03 | expira 2026-12-21 19:29 -03 | EM13CHS201
RESERVADO | familias-quilombolas-reunindo-mapas-e-relatos-dos-antepassados-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:29 -03 | expira 2026-12-21 19:29 -03 | EM13CHS401
RESERVADO | familias-venezuelanas-acolhidas-em-boa-vista-e-interiorizadas-para-outros-estados-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:29 -03 | expira 2026-12-21 19:29 -03 | EM13CHS201
RESERVADO | farmacias-na-mesma-esquina-de-avenida-e-falta-na-periferia-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:29 -03 | expira 2026-12-21 19:29 -03 | EM13CHS206
RESERVADO | farol-costeiro-sinal-luminoso-para-navios-perto-da-costa-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 17:29 -03 | expira 2026-12-21 19:29 -03 | EM13CHS106
RESERVADO | fazenda-extensa-sem-producao-perto-da-cidade-e-desapropriacao-questionada-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:29 -03 | expira 2026-12-21 19:29 -03 | EM13CHS205
RESERVADO | feira-de-troca-de-roupas-usadas-renovando-guarda-roupa-sem-comprar-peca-nova-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 17:29 -03 | expira 2026-12-21 19:29 -03 | EM13CHS202
RESERVADO | feira-livre-de-domingo-com-banca-passada-de-pai-para-filho-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:29 -03 | expira 2026-12-21 19:29 -03 | EM13CHS401
RESERVADO | feira-livre-ocupando-rua-fechada-aos-domingos-com-barracas-de-produtor-local-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 17:29 -03 | expira 2026-12-21 19:29 -03 | EM13CHS202
RESERVADO | festa-de-aniversario-simples-fotografada-como-se-fosse-de-luxo-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:29 -03 | expira 2026-12-21 19:29 -03 | EM13CHS303
RESERVADO | festa-de-formatura-cara-que-exclui-quem-nao-pode-pagar-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:29 -03 | expira 2026-12-21 19:29 -03 | EM13CHS401
RESERVADO | festa-religiosa-de-rua-que-fecha-a-avenida-e-move-o-comercio-local-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:29 -03 | expira 2026-12-21 19:29 -03 | EM13CHS501
RESERVADO | fila-da-defensoria-para-mae-sem-advogado-pedir-pensao-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:29 -03 | expira 2026-12-21 19:29 -03 | EM13CHS605
RESERVADO | fileira-de-vulcoes-em-ilhas-onde-uma-placa-mergulha-sob-outra-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:29 -03 | expira 2026-12-21 19:29 -03 | EM13CHS206
RESERVADO | fogao-solar-de-caixa-com-papel-aluminio-cozinhando-arroz-no-quintal-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 17:29 -03 | expira 2026-12-21 19:29 -03 | EM13CNT102
RESERVADO | forro-pe-de-serra-sanfona-zabumba-e-triangulo-no-arrasta-pe-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 17:29 -03 | expira 2026-12-21 19:29 -03 | EM13CHS104
RESERVADO | foto-antiga-da-rua-principal-comparada-a-mesma-esquina-hoje-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 17:29 -03 | expira 2026-12-21 19:29 -03 | EM13CHS101
RESERVADO | foto-de-comida-postada-antes-de-comer-e-comentarios-da-familia-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:29 -03 | expira 2026-12-21 19:29 -03 | EM13CHS202
RESERVADO | foto-orbital-mostrando-cicatriz-de-queimada-em-area-de-cerrado-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:29 -03 | expira 2026-12-21 19:29 -03 | EM13CHS106
RESERVADO | fotografia-lambe-lambe-na-praca-com-camera-de-caixote-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 17:29 -03 | expira 2026-12-21 19:29 -03 | EM13LGG101

RESERVADO | fpso-pre-sal-navio-plataforma-petroleo-mar-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:46 -03 | expira 2026-12-21 19:46 -03 | EM13CHS302
RESERVADO | franquias-fast-food-cardapios-locais-padronizacao-consumo-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:46 -03 | expira 2026-12-21 19:46 -03 | EM13CHS303
RESERVADO | fumaca-presas-perto-do-chao-numa-manha-fria-e-sem-vento-de-inverno-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:46 -03 | expira 2026-12-21 19:46 -03 | EM13CHS206
RESERVADO | funcionario-antigo-ensinando-oficio-a-aprendiz-recem-chegado-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:46 -03 | expira 2026-12-21 19:46 -03 | EM13CHS403
RESERVADO | funk-de-bairro-que-ganha-versao-limpa-para-tocar-na-radio-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:46 -03 | expira 2026-12-21 19:46 -03 | EM13CHS501
RESERVADO | fusivel-interrompendo-circuito-de-tomada-sobrecarregada-por-muitos-aparelhos-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 17:46 -03 | expira 2026-12-21 19:46 -03 | EM13CNT106
RESERVADO | futsal-rotacao-de-posicoes-em-quadra-pequena-e-passe-curto-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 17:46 -03 | expira 2026-12-21 19:46 -03 | EM13LGG502
RESERVADO | gado-pastando-entre-fileiras-de-eucalipto-e-lavoura-na-mesma-fazenda-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:46 -03 | expira 2026-12-21 19:46 -03 | EM13CHS302
RESERVADO | garantia-estendida-oferecida-no-caixa-para-eletrodomestico-novo-da-cozinha-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 17:46 -03 | expira 2026-12-21 19:46 -03 | EM13CHS202
RESERVADO | garcom-remunerado-so-por-gorjeta-em-restaurante-de-praia-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:46 -03 | expira 2026-12-21 19:46 -03 | EM13CHS402
RESERVADO | garganta-estreita-e-profunda-escavada-por-rio-em-rocha-dura-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:46 -03 | expira 2026-12-21 19:46 -03 | EM13CHS206
RESERVADO | garrafa-pet-descartada-no-parque-levada-pela-chuva-ate-o-bueiro-entupido-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 17:46 -03 | expira 2026-12-21 19:46 -03 | EM13CHS202
RESERVADO | gas-mediterraneo-oriental-israel-egito-chipre-turquia-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:46 -03 | expira 2026-12-21 19:46 -03 | EM13CHS204
RESERVADO | geladeira-retardando-estrago-do-leite-ao-diminuir-velocidade-das-reacoes-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 17:46 -03 | expira 2026-12-21 19:46 -03 | EM13CNT101
RESERVADO | geotermica-quenia-vale-rift-vapor-eletricidade-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:46 -03 | expira 2026-12-21 19:46 -03 | EM13CHS302
RESERVADO | ginastica-ritmica-fita-arco-e-macas-em-coreografia-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 17:46 -03 | expira 2026-12-21 19:46 -03 | EM13LGG502
RESERVADO | golpe-do-pix-com-mensagem-falsa-pedindo-dinheiro-em-nome-de-parente-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 17:46 -03 | expira 2026-12-21 19:46 -03 | EM13CHS202
RESERVADO | gotejamento-em-parreiral-de-vale-seco-com-irrigacao-localizada-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:46 -03 | expira 2026-12-21 19:46 -03 | EM13CHS302
RESERVADO | grafite-apagado-pela-prefeitura-e-repintado-pelos-moradores-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:46 -03 | expira 2026-12-21 19:46 -03 | EM13CHS501
RESERVADO | grande-barragem-renascimento-etiopia-nilo-azul-egito-sudao-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:46 -03 | expira 2026-12-21 19:46 -03 | EM13CHS204
RESERVADO | gremio-estudantil-negociando-merenda-e-horario-da-biblioteca-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:46 -03 | expira 2026-12-21 19:46 -03 | EM13CHS501
RESERVADO | groenlandia-parecendo-do-tamanho-da-africa-num-planisferio-de-parede-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:46 -03 | expira 2026-12-21 19:46 -03 | EM13CHS106
RESERVADO | grupo-de-estudos-online-com-alunos-de-estados-diferentes-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:46 -03 | expira 2026-12-21 19:46 -03 | EM13CHS202
RESERVADO | herdeiro-que-recebe-imoveis-e-colega-que-herda-dividas-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:46 -03 | expira 2026-12-21 19:46 -03 | EM13CHS402
RESERVADO | homem-que-evita-procurar-medico-para-nao-parecer-fraco-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:46 -03 | expira 2026-12-21 19:46 -03 | EM13CHS401
RESERVADO | idoso-que-mora-sozinho-e-recebe-visita-so-no-feriado-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:46 -03 | expira 2026-12-21 19:46 -03 | EM13CHS401
RESERVADO | idoso-sem-aposentadoria-vendendo-doces-na-esquina-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:46 -03 | expira 2026-12-21 19:46 -03 | EM13CHS402
RESERVADO | idosos-cuidando-de-netos-na-roca-enquanto-filhos-trabalham-na-cidade-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:46 -03 | expira 2026-12-21 19:46 -03 | EM13CHS201
RESERVADO | igreja-de-garagem-que-vira-rede-de-apoio-para-recem-chegados-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:46 -03 | expira 2026-12-21 19:46 -03 | EM13CHS401
RESERVADO | ilhas-kurilas-russia-japao-pesca-pacifico-norte-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:46 -03 | expira 2026-12-21 19:46 -03 | EM13CHS204
RESERVADO | iluminacao-publica-de-led-melhorando-seguranca-de-quem-volta-do-trabalho-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 17:46 -03 | expira 2026-12-21 19:46 -03 | EM13CHS202
RESERVADO | influenciadora-de-beleza-que-testa-produto-sem-dizer-que-e-publicidade-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:46 -03 | expira 2026-12-21 19:46 -03 | EM13CHS303
RESERVADO | inibidor-em-conserva-retardando-oxidacao-de-fruta-cortada-na-geladeira-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 17:46 -03 | expira 2026-12-21 19:46 -03 | EM13CNT101
RESERVADO | internet-lenta-na-escola-publica-durante-prova-online-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:46 -03 | expira 2026-12-21 19:46 -03 | EM13CHS202
RESERVADO | isolamento-de-cano-externo-com-espuma-e-perda-de-calor-da-agua-quente-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 17:46 -03 | expira 2026-12-21 19:46 -03 | EM13CNT102
RESERVADO | jardins-chuva-pavimento-permeavel-enchentes-bairros-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:46 -03 | expira 2026-12-21 19:46 -03 | EM13CHS301
RESERVADO | jogadora-de-futebol-com-salario-menor-que-o-do-time-masculino-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:46 -03 | expira 2026-12-21 19:46 -03 | EM13CHS402
RESERVADO | jogadores-sul-americanos-transferidos-clubes-arabia-saudita-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:46 -03 | expira 2026-12-21 19:46 -03 | EM13CHS303
RESERVADO | jogos-olimpicos-antigos-tregua-sagrada-e-atletas-das-cidades-gregas-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 17:46 -03 | expira 2026-12-21 19:46 -03 | EM13CHS101
RESERVADO | jogos-paralimpicos-classificacao-funcional-e-equidade-na-disputa-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 17:46 -03 | expira 2026-12-21 19:46 -03 | EM13LGG503
RESERVADO | jornal-da-escola-feito-por-alunos-sobre-problemas-do-bairro-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:46 -03 | expira 2026-12-21 19:46 -03 | EM13CHS202
RESERVADO | jovem-aprendiz-dispensado-ao-completar-a-idade-limite-do-programa-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:46 -03 | expira 2026-12-21 19:46 -03 | EM13CHS402
RESERVADO | jovem-negro-abordado-na-porta-do-shopping-com-mochila-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:46 -03 | expira 2026-12-21 19:46 -03 | EM13CHS401
RESERVADO | jovem-que-mora-com-os-pais-sem-condicao-de-alugar-imovel-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:46 -03 | expira 2026-12-21 19:46 -03 | EM13CHS402
RESERVADO | jovem-sem-experiencia-recusado-em-vagas-que-exigem-experiencia-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:46 -03 | expira 2026-12-21 19:46 -03 | EM13CHS402
RESERVADO | jovens-de-cidade-pequena-do-piaui-que-migram-para-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:46 -03 | expira 2026-12-21 19:46 -03 | EM13CHS201
RESERVADO | juventude-que-tira-titulo-aos-dezesseis-anos-para-votar-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:46 -03 | expira 2026-12-21 19:46 -03 | EM13CHS501
RESERVADO | kaliningrado-enclave-russo-entre-polonia-lituania-baltico-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:46 -03 | expira 2026-12-21 19:46 -03 | EM13CHS204
RESERVADO | kpop-fas-brasileiros-streaming-shows-turnes-globais-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:46 -03 | expira 2026-12-21 19:46 -03 | EM13CHS303
RESERVADO | lagoa-pampulha-nutrientes-mortandade-peixes-saneamento-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:46 -03 | expira 2026-12-21 19:46 -03 | EM13CHS301
RESERVADO | laminas-turbinas-eolicas-transporte-rodovias-serras-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:46 -03 | expira 2026-12-21 19:46 -03 | EM13CHS302
RESERVADO | leite-azedando-e-coalhando-quando-bacterias-produzem-acido-latico-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 17:46 -03 | expira 2026-12-21 19:46 -03 | EM13CNT107
RESERVADO | leito-raso-e-bancos-de-areia-depois-do-desmatamento-das-margens-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:46 -03 | expira 2026-12-21 19:46 -03 | EM13CHS302
RESERVADO | lente-divergente-miopia-quadro-borrado-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 17:46 -03 | expira 2026-12-21 19:46 -03 | EM13CNT103
RESERVADO | levantamento-de-peso-arranco-arremesso-e-tecnica-com-barra-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 17:46 -03 | expira 2026-12-21 19:46 -03 | EM13LGG501
RESERVADO | lignita-alemanha-minas-ceu-aberto-regioes-industriais-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:46 -03 | expira 2026-12-21 19:46 -03 | EM13CHS302
RESERVADO | linha-de-cumeada-separando-aguas-que-correm-para-vales-vizinhos-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:46 -03 | expira 2026-12-21 19:46 -03 | EM13CHS302
RESERVADO | linhas-juntas-e-afastadas-mostrando-encosta-ingreme-e-terreno-suave-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:46 -03 | expira 2026-12-21 19:46 -03 | EM13CHS106
RESERVADO | linhas-ligando-lugares-de-mesma-pressao-num-boletim-de-previsao-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:46 -03 | expira 2026-12-21 19:46 -03 | EM13CHS106
RESERVADO | lista-de-compras-planejada-evitando-desperdicio-e-gasto-extra-no-supermercado-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 17:46 -03 | expira 2026-12-21 19:46 -03 | EM13CHS103
RESERVADO | litio-do-vale-do-jequitinhonha-extraido-para-bateria-de-carro-eletrico-vendido-na-europa-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:59 -03 | expira 2026-12-21 19:59 -03 | EM13CHS302
RESERVADO | live-de-vendas-com-contagem-regressiva-e-estoque-acabando-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:59 -03 | expira 2026-12-21 19:59 -03 | EM13CHS303
RESERVADO | lote-ocioso-bem-localizado-com-imposto-crescente-ano-apos-ano-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:59 -03 | expira 2026-12-21 19:59 -03 | EM13CHS206
RESERVADO | lupa-ampliando-letras-miudas-de-bula-de-remedio-para-idosa-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 17:59 -03 | expira 2026-12-21 19:59 -03 | EM13CNT103
RESERVADO | luz-ultravioleta-para-desinfetar-agua-de-poco-em-comunidade-rural-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 17:59 -03 | expira 2026-12-21 19:59 -03 | EM13CNT103
RESERVADO | mae-que-reduz-jornada-apos-licenca-e-perde-promocao-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:59 -03 | expira 2026-12-21 19:59 -03 | EM13CHS402
RESERVADO | mae-solo-pedindo-creche-perto-do-trabalho-para-nao-perder-emprego-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:59 -03 | expira 2026-12-21 19:59 -03 | EM13CHS606
RESERVADO | mae-solo-que-escolhe-entre-remedio-do-filho-e-conta-de-luz-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:59 -03 | expira 2026-12-21 19:59 -03 | EM13CHS606
RESERVADO | manifestacao-pacifica-bloqueando-avenida-e-debate-sobre-ordem-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:59 -03 | expira 2026-12-21 19:59 -03 | EM13CHS503
RESERVADO | maquina-litografia-euv-asml-holanda-chips-avancados-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:59 -03 | expira 2026-12-21 19:59 -03 | EM13CHS302
RESERVADO | maratona-de-rua-ritmo-hidratacao-e-parede-dos-trinta-quilometros-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 17:59 -03 | expira 2026-12-21 19:59 -03 | EM13LGG501
RESERVADO | marcador-deslocado-dezenas-de-metros-ao-trocar-a-base-adotada-no-aparelho-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:59 -03 | expira 2026-12-21 19:59 -03 | EM13CHS106
RESERVADO | medico-negro-confundido-com-acompanhante-no-hospital-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:59 -03 | expira 2026-12-21 19:59 -03 | EM13CHS401
RESERVADO | meme-sobre-prova-usado-para-criticar-falta-de-professores-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:59 -03 | expira 2026-12-21 19:59 -03 | EM13CHS501
RESERVADO | menina-de-onze-anos-responsavel-pelos-irmaos-apos-a-escola-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:59 -03 | expira 2026-12-21 19:59 -03 | EM13CHS606
RESERVADO | menina-desencorajada-a-jogar-futebol-na-aula-de-educacao-fisica-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:59 -03 | expira 2026-12-21 19:59 -03 | EM13CHS401
RESERVADO | meninas-que-ocupam-a-quadra-depois-de-anos-so-assistindo-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:59 -03 | expira 2026-12-21 19:59 -03 | EM13CHS502
RESERVADO | menino-proibido-de-brincar-de-boneca-pelos-colegas-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:59 -03 | expira 2026-12-21 19:59 -03 | EM13CHS401
RESERVADO | mercurio-de-lampada-fluorescente-quebrada-no-chao-da-cozinha-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 17:59 -03 | expira 2026-12-21 19:59 -03 | EM13CNT104
RESERVADO | metro-lotado-na-hora-do-rush-e-plataforma-com-fila-organizada-por-faixas-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 17:59 -03 | expira 2026-12-21 19:59 -03 | EM13CHS103
RESERVADO | migrante-aposentado-voltando-para-a-cidade-natal-depois-de-decadas-fora-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:59 -03 | expira 2026-12-21 19:59 -03 | EM13CHS201
RESERVADO | milho-brasileiro-exportado-racao-animais-asia-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:59 -03 | expira 2026-12-21 19:59 -03 | EM13CHS302
RESERVADO | milho-transgenico-e-area-de-refugio-para-retardar-resistencia-da-lagarta-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:59 -03 | expira 2026-12-21 19:59 -03 | EM13CHS302
RESERVADO | mini-rede-solar-com-baterias-atendendo-escola-isolada-da-floresta-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 17:59 -03 | expira 2026-12-21 19:59 -03 | EM13CNT106
RESERVADO | ministerio-publico-pedindo-agua-potavel-para-comunidade-ribeirinha-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:59 -03 | expira 2026-12-21 19:59 -03 | EM13CHS605
RESERVADO | minoria-parlamentar-bloqueando-votacao-para-forcar-negociacao-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:59 -03 | expira 2026-12-21 19:59 -03 | EM13CHS502
RESERVADO | moeda-antiga-com-o-rosto-de-um-governante-que-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 17:59 -03 | expira 2026-12-21 19:59 -03 | EM13CHS101
RESERVADO | monte-de-areia-que-caminha-com-o-vento-e-invade-a-estrada-litoranea-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:59 -03 | expira 2026-12-21 19:59 -03 | EM13CHS206
RESERVADO | morador-de-rua-impedido-de-dormir-em-banco-de-praca-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:59 -03 | expira 2026-12-21 19:59 -03 | EM13CHS606
RESERVADO | moradores-de-bairro-rico-vivendo-mais-anos-que-os-da-periferia-vizinha-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:59 -03 | expira 2026-12-21 19:59 -03 | EM13CHS201
RESERVADO | moradores-que-definem-horario-da-quadra-pelo-aplicativo-de-mensagens-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:59 -03 | expira 2026-12-21 19:59 -03 | EM13CHS202
RESERVADO | morro-isolado-de-rocha-dura-emergindo-da-superficie-baixa-do-sertao-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:59 -03 | expira 2026-12-21 19:59 -03 | EM13CHS206
RESERVADO | motofretista-excluido-da-plataforma-digital-sem-direito-de-defesa-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:59 -03 | expira 2026-12-21 19:59 -03 | EM13CHS403
RESERVADO | motorista-de-onibus-com-jornada-partida-em-dois-turnos-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:59 -03 | expira 2026-12-21 19:59 -03 | EM13CHS402
RESERVADO | movimento-de-moradia-ocupando-predio-vazio-no-centro-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:59 -03 | expira 2026-12-21 19:59 -03 | EM13CHS606
RESERVADO | muda-de-arvore-nativa-distribuida-gratuitamente-no-viveiro-municipal-do-parque-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 17:59 -03 | expira 2026-12-21 19:59 -03 | EM13CNT303
RESERVADO | mulher-que-faz-todo-o-trabalho-domestico-apos-o-expediente-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:59 -03 | expira 2026-12-21 19:59 -03 | EM13CHS402
RESERVADO | mulheres-que-estudam-mais-e-tem-filhos-mais-tarde-na-cidade-media-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:59 -03 | expira 2026-12-21 19:59 -03 | EM13CHS201
RESERVADO | municipio-do-interior-com-mais-idosos-que-criancas-e-escola-esvaziando-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:59 -03 | expira 2026-12-21 19:59 -03 | EM13CHS201
RESERVADO | municipios-pintados-em-tons-de-azul-conforme-a-densidade-de-moradores-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:59 -03 | expira 2026-12-21 19:59 -03 | EM13CHS106
RESERVADO | muralismo-mexicano-pintura-em-parede-publica-contando-historia-do-povo-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 17:59 -03 | expira 2026-12-21 19:59 -03 | EM13LGG602
RESERVADO | museu-comunitario-guardando-fotos-e-objetos-da-memoria-do-bairro-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 17:59 -03 | expira 2026-12-21 19:59 -03 | EM13CHS104
RESERVADO | museu-gratuito-no-domingo-com-fila-de-familias-da-periferia-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:59 -03 | expira 2026-12-21 19:59 -03 | EM13CHS401
RESERVADO | natacao-artistica-figuras-sincronizadas-sob-a-agua-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 17:59 -03 | expira 2026-12-21 19:59 -03 | EM13LGG502
RESERVADO | neta-que-grava-historias-da-avo-sobre-o-bairro-antigo-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:59 -03 | expira 2026-12-21 19:59 -03 | EM13CHS101
RESERVADO | niobio-araxa-ligas-aco-mercado-mundial-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:59 -03 | expira 2026-12-21 19:59 -03 | EM13CHS302
RESERVADO | nomades-digitais-vistos-aluguel-cidades-litoraneas-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:59 -03 | expira 2026-12-21 19:59 -03 | EM13CHS303
RESERVADO | noticia-compartilhada-sem-ler-a-materia-inteira-no-grupo-da-familia-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:59 -03 | expira 2026-12-21 19:59 -03 | EM13CHS202
RESERVADO | noticia-sobre-quimico-no-alimento-omitindo-dose-que-define-o-risco-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 17:59 -03 | expira 2026-12-21 19:59 -03 | EM13CNT303
RESERVADO | nuvem-carregada-esbarrando-na-montanha-e-molhando-a-cidade-praiana-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:59 -03 | expira 2026-12-21 19:59 -03 | EM13CHS206
RESERVADO | obra-de-ponte-encurtando-caminho-entre-duas-margens-do-rio-urbano-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 17:59 -03 | expira 2026-12-21 19:59 -03 | EM13CHS202
RESERVADO | oficina-de-costura-com-imigrantes-bolivianos-trabalhando-e-morando-no-mesmo-galpo-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:59 -03 | expira 2026-12-21 19:59 -03 | EM13CHS201
RESERVADO | oficina-de-gutenberg-tipos-moveis-tinta-e-prensa-de-parafuso-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 17:59 -03 | expira 2026-12-21 19:59 -03 | EM13CHS101
RESERVADO | oleo-cozinha-usado-coleta-biodiesel-sabao-rios-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:59 -03 | expira 2026-12-21 19:59 -03 | EM13CHS301
RESERVADO | oleo-de-cozinha-usado-guardado-em-garrafa-para-nao-entupir-o-esgoto-da-rua-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 17:59 -03 | expira 2026-12-21 19:59 -03 | EM13CNT303
RESERVADO | olho-dagua-brotando-na-encosta-e-dando-inicio-a-um-corrego-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:59 -03 | expira 2026-12-21 19:59 -03 | EM13CHS302
RESERVADO | onda-de-frio-polar-derrubando-a-temperatura-no-sul-em-poucas-horas-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:59 -03 | expira 2026-12-21 19:59 -03 | EM13CHS206
RESERVADO | onibus-com-piso-baixo-facilitando-embarque-de-cadeirante-e-idoso-no-ponto-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 17:59 -03 | expira 2026-12-21 19:59 -03 | EM13CHS202
RESERVADO | operacao-urbana-que-troca-potencial-construtivo-por-obras-no-entorno-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 17:59 -03 | expira 2026-12-21 19:59 -03 | EM13CHS206
RESERVADO | operador-de-telemarketing-cobrado-por-meta-a-cada-atendimento-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 17:59 -03 | expira 2026-12-21 19:59 -03 | EM13CHS403

RESERVADO | orcamento-domestico-anotando-gasto-fixo-e-variavel-antes-do-salario-acabar-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:10 -03 | expira 2026-12-21 20:10 -03 | EM13CHS103
RESERVADO | paciente-que-viaja-de-madrugada-para-consulta-em-outra-cidade-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 18:10 -03 | expira 2026-12-21 20:10 -03 | EM13CHS606
RESERVADO | pacifico-equatorial-mais-frio-favorecendo-seca-no-sul-do-pais-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 18:10 -03 | expira 2026-12-21 20:10 -03 | EM13CHS206
RESERVADO | pacifico-equatorial-mais-quente-alterando-chuvas-no-sul-e-no-norte-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 18:10 -03 | expira 2026-12-21 20:10 -03 | EM13CHS206
RESERVADO | pagina-imitando-jornal-da-cidade-para-espalhar-boato-sobre-escolas-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 18:10 -03 | expira 2026-12-21 20:10 -03 | EM13CHS202
RESERVADO | painel-solar-no-telhado-da-escola-e-medidor-que-gira-ao-contrario-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:10 -03 | expira 2026-12-21 20:10 -03 | EM13CNT106
RESERVADO | paises-do-sul-maiores-num-planisferio-que-preserva-as-areas-reais-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 18:10 -03 | expira 2026-12-21 20:10 -03 | EM13CHS106
RESERVADO | paises-inchando-ou-encolhendo-conforme-o-numero-de-habitantes-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 18:10 -03 | expira 2026-12-21 20:10 -03 | EM13CHS106
RESERVADO | pancada-forte-no-fim-da-tarde-de-verao-depois-de-um-dia-abafado-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 18:10 -03 | expira 2026-12-21 20:10 -03 | EM13CHS206
RESERVADO | papel-chines-fibras-vegetais-registros-oficiais-e-viagem-para-o-ocidente-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:10 -03 | expira 2026-12-21 20:10 -03 | EM13CHS101
RESERVADO | paredao-de-areia-colorida-sendo-comido-pelas-ondas-na-praia-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 18:10 -03 | expira 2026-12-21 20:10 -03 | EM13CHS206
RESERVADO | pedra-de-roseta-e-decifracao-dos-hieroglifos-egipcios-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:10 -03 | expira 2026-12-21 20:10 -03 | EM13CHS101
RESERVADO | pedreiro-contratado-por-empreitada-sem-equipamento-de-seguranca-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 18:10 -03 | expira 2026-12-21 20:10 -03 | EM13CHS403
RESERVADO | peixe-leao-invasor-recifes-atlantico-pesca-controle-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 18:10 -03 | expira 2026-12-21 20:10 -03 | EM13CHS301
RESERVADO | penicilina-rompendo-parede-celular-de-bacteria-causadora-de-pneumonia-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:10 -03 | expira 2026-12-21 20:10 -03 | EM13CNT104
RESERVADO | perfil-de-estudos-que-mostra-rotina-perfeita-e-gera-comparacao-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 18:10 -03 | expira 2026-12-21 20:10 -03 | EM13CHS202
RESERVADO | periferia-com-esgoto-a-ceu-aberto-vizinha-a-area-nobre-arborizada-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 18:10 -03 | expira 2026-12-21 20:10 -03 | EM13CHS606
RESERVADO | pesca-arrasto-fundo-mar-redes-bycatch-tartarugas-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 18:10 -03 | expira 2026-12-21 20:10 -03 | EM13CHS302
RESERVADO | pescadores-artesanais-defendendo-mangue-contra-porto-privado-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 18:10 -03 | expira 2026-12-21 20:10 -03 | EM13CHS404
RESERVADO | pescadores-reassentados-longe-do-rio-depois-da-formacao-do-lago-da-barragem-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 18:10 -03 | expira 2026-12-21 20:10 -03 | EM13CHS201
RESERVADO | pesquisa-de-opiniao-mudando-decisao-de-eleitor-indeciso-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 18:10 -03 | expira 2026-12-21 20:10 -03 | EM13CHS303
RESERVADO | pesquisadora-brasileira-aceitando-laboratorio-no-exterior-por-falta-de-financiamento-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 18:10 -03 | expira 2026-12-21 20:10 -03 | EM13CHS201
RESERVADO | pilha-e-bateria-velha-entregue-no-ponto-de-coleta-do-supermercado-do-bairro-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:10 -03 | expira 2026-12-21 20:10 -03 | EM13CNT303
RESERVADO | pintura-rupestre-em-abrigos-de-pedra-e-cenas-do-cotidiano-antigo-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:10 -03 | expira 2026-12-21 20:10 -03 | EM13CHS101
RESERVADO | pista-prioritaria-para-coletivo-ligando-periferia-ao-polo-de-empregos-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 18:10 -03 | expira 2026-12-21 20:10 -03 | EM13CHS206
RESERVADO | playlist-montada-pelo-algoritmo-que-repete-o-mesmo-estilo-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 18:10 -03 | expira 2026-12-21 20:10 -03 | EM13CHS202
RESERVADO | plebiscito-municipal-sobre-mudar-o-horario-do-comercio-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 18:10 -03 | expira 2026-12-21 20:10 -03 | EM13CHS502
RESERVADO | pneu-usado-descarte-logistica-reversa-cimento-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 18:10 -03 | expira 2026-12-21 20:10 -03 | EM13CHS301
RESERVADO | poco-que-jorra-sozinho-ao-atingir-camada-porosa-sob-pressao-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 18:10 -03 | expira 2026-12-21 20:10 -03 | EM13CHS302
RESERVADO | podcast-de-historia-oral-com-depoimentos-de-idosos-da-comunidade-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:10 -03 | expira 2026-12-21 20:10 -03 | EM13CHS101
RESERVADO | poeira-de-canteiro-de-obra-cobrindo-moveis-e-irritando-moradores-da-vizinhanca-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:10 -03 | expira 2026-12-21 20:10 -03 | EM13CNT303
RESERVADO | policia-comunitaria-reunindo-moradores-e-comerciantes-do-bairro-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 18:10 -03 | expira 2026-12-21 20:10 -03 | EM13CHS503
RESERVADO | polisilicio-xinjiang-paineis-solares-cadeia-global-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 18:10 -03 | expira 2026-12-21 20:10 -03 | EM13CHS302
RESERVADO | polvora-da-china-dos-fogos-de-artificio-as-armas-de-fogo-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:10 -03 | expira 2026-12-21 20:10 -03 | EM13CHS101
RESERVADO | ponto-de-onibus-com-cobertura-protegendo-passageiro-do-sol-e-da-chuva-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:10 -03 | expira 2026-12-21 20:10 -03 | EM13CHS202
RESERVADO | pontos-cardeais-e-cruzeiro-do-sul-para-sair-de-uma-mata-fechada-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 18:10 -03 | expira 2026-12-21 20:10 -03 | EM13CHS106
RESERVADO | porto-berbera-somalilandia-etiopia-sem-litoral-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 18:10 -03 | expira 2026-12-21 20:10 -03 | EM13CHS204
RESERVADO | porto-chancai-peru-china-pacifico-comercio-sul-americano-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 18:10 -03 | expira 2026-12-21 20:10 -03 | EM13CHS204
RESERVADO | povo-indigena-consultado-antes-de-estrada-cortar-seu-territorio-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 18:10 -03 | expira 2026-12-21 20:10 -03 | EM13CHS401
RESERVADO | praca-publica-com-iluminacao-e-bancos-ocupada-por-familias-a-noite-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:10 -03 | expira 2026-12-21 20:10 -03 | EM13CHS202
RESERVADO | praias-urbanizadas-perdendo-areia-ressacas-casas-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 18:10 -03 | expira 2026-12-21 20:10 -03 | EM13CHS301
RESERVADO | preco-da-cesta-basica-subindo-mais-rapido-que-o-salario-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 18:10 -03 | expira 2026-12-21 20:10 -03 | EM13CHS402
RESERVADO | preco-por-quilo-no-rotulo-ajudando-comparar-pacote-grande-e-pequeno-no-mercado-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:10 -03 | expira 2026-12-21 20:10 -03 | EM13CHS103
RESERVADO | preso-provisorio-esperando-julgamento-por-anos-sem-sentenca-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 18:10 -03 | expira 2026-12-21 20:10 -03 | EM13CHS605
RESERVADO | produto-de-limpeza-concentrado-diluido-em-casa-gerando-menos-embalagem-descartada-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:10 -03 | expira 2026-12-21 20:10 -03 | EM13CNT303
RESERVADO | produto-generico-mais-barato-com-mesmo-principio-ativo-na-farmacia-do-bairro-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:10 -03 | expira 2026-12-21 20:10 -03 | EM13CNT303
RESERVADO | professor-influenciador-que-ensina-em-videos-de-um-minuto-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 18:10 -03 | expira 2026-12-21 20:10 -03 | EM13CHS202
RESERVADO | professora-que-compra-material-do-bolso-para-a-turma-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 18:10 -03 | expira 2026-12-21 20:10 -03 | EM13CHS403
RESERVADO | propaganda-de-radio-antiga-vendendo-remedio-para-todos-os-males-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:10 -03 | expira 2026-12-21 20:10 -03 | EM13CHS101
RESERVADO | proprietario-arrendando-terra-para-usina-de-cana-e-morando-na-capital-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 18:10 -03 | expira 2026-12-21 20:10 -03 | EM13CHS302
RESERVADO | protetor-auricular-reduzindo-ruido-de-britadeira-para-operario-da-obra-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:10 -03 | expira 2026-12-21 20:10 -03 | EM13CNT306
RESERVADO | quadrilha-de-festa-junina-montada-por-alunos-de-bairros-diferentes-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 18:10 -03 | expira 2026-12-21 20:10 -03 | EM13CHS501
RESERVADO | queda-de-agua-e-vazao-girando-turbinas-atras-de-uma-barragem-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 18:10 -03 | expira 2026-12-21 20:10 -03 | EM13CHS302
RESERVADO | queimada-de-lixo-no-terreno-baldio-enfumacando-as-casas-vizinhas-ao-anoitecer-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:10 -03 | expira 2026-12-21 20:10 -03 | EM13CNT303
RESERVADO | quintal-agroflorestal-com-fruta-hortalica-e-galinha-na-mesma-area-pequena-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 18:10 -03 | expira 2026-12-21 20:10 -03 | EM13CHS302
RESERVADO | radio-comunitaria-do-bairro-com-avisos-e-musica-local-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:10 -03 | expira 2026-12-21 20:10 -03 | EM13LGG101
RESERVADO | radonio-acumulado-em-porao-mal-ventilado-de-casa-construida-sobre-granito-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:10 -03 | expira 2026-12-21 20:10 -03 | EM13CNT103
RESERVADO | raizes-de-mangue-na-lama-salobra-abrigando-filhotes-de-peixe-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 18:10 -03 | expira 2026-12-21 20:10 -03 | EM13CHS302
RESERVADO | ramal-domestico-irregular-lancando-dejetos-em-rio-urbano-do-bairro-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 18:10 -03 | expira 2026-12-21 20:10 -03 | EM13CHS206
RESERVADO | ravina-profunda-aberta-pela-enxurrada-em-encosta-sem-vegetacao-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 18:10 -03 | expira 2026-12-21 20:10 -03 | EM13CHS206

RESERVADO | reacao-de-maillard-dourando-crosta-de-pao-assado-em-forno-quente-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:19 -03 | expira 2026-12-21 20:19 -03 | EM13CNT104
RESERVADO | receita-de-bolo-da-avo-anotada-em-caderno-e-compartilhada-em-video-curto-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 18:19 -03 | expira 2026-12-21 20:19 -03 | EM13CHS501
RESERVADO | reconhecimento-facial-em-estadio-que-barra-torcedor-inocente-confundido-com-procurado-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 18:19 -03 | expira 2026-12-21 20:19 -03 | EM13CHS202
RESERVADO | rede-de-mulheres-contra-violencia-organizando-casa-de-apoio-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 18:19 -03 | expira 2026-12-21 20:19 -03 | EM13CHS401
RESERVADO | refinaria-mataripe-bahia-combustiveis-mercado-regional-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 18:19 -03 | expira 2026-12-21 20:19 -03 | EM13CHS302
RESERVADO | relogio-mecanico-na-torre-e-novo-ritmo-do-tempo-urbano-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:19 -03 | expira 2026-12-21 20:19 -03 | EM13CHS101
RESERVADO | remedio-testado-em-poucas-pessoas-anunciado-como-solucao-definitiva-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:19 -03 | expira 2026-12-21 20:19 -03 | EM13CNT303
RESERVADO | remessas-filipinos-exterior-familias-consumo-local-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 18:19 -03 | expira 2026-12-21 20:19 -03 | EM13CHS201
RESERVADO | remo-em-equipe-sincronia-dos-remos-e-barco-estreito-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:19 -03 | expira 2026-12-21 20:19 -03 | EM13LGG502
RESERVADO | renda-de-bilro-rendeiras-tecendo-com-bilros-e-almofada-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:19 -03 | expira 2026-12-21 20:19 -03 | EM13CHS104
RESERVADO | representacao-de-mulheres-negros-e-indigenas-no-congresso-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 18:19 -03 | expira 2026-12-21 20:19 -03 | EM13CHS401
RESERVADO | reserva-de-emergencia-guardada-mes-a-mes-para-imprevisto-de-saude-ou-conserto-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:19 -03 | expira 2026-12-21 20:19 -03 | EM13CHS103
RESERVADO | retinol-creme-noturno-renovacao-rosto-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:19 -03 | expira 2026-12-21 20:19 -03 | EM13CNT104
RESERVADO | rio-menor-desaguando-no-maior-pela-margem-esquerda-de-quem-desce-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 18:19 -03 | expira 2026-12-21 20:19 -03 | EM13CHS302
RESERVADO | rio-se-abrindo-em-bracos-e-depositando-areia-ao-chegar-ao-mar-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 18:19 -03 | expira 2026-12-21 20:19 -03 | EM13CHS206
RESERVADO | rio-teesta-india-bangladesh-irrigacao-moncoes-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 18:19 -03 | expira 2026-12-21 20:19 -03 | EM13CHS204
RESERVADO | rio-tigres-ilisu-turquia-iraque-agua-mesopotamia-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 18:19 -03 | expira 2026-12-21 20:19 -03 | EM13CHS204
RESERVADO | rio-urbano-recebendo-esgoto-sem-tratamento-e-perdendo-peixes-e-banhistas-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:19 -03 | expira 2026-12-21 20:19 -03 | EM13CNT303
RESERVADO | rocha-apodrecendo-e-virando-argila-em-clima-quente-e-umido-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 18:19 -03 | expira 2026-12-21 20:19 -03 | EM13CHS206
RESERVADO | roda-de-choro-bandolim-violao-de-sete-cordas-e-improviso-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:19 -03 | expira 2026-12-21 20:19 -03 | EM13LGG602
RESERVADO | rota-da-seda-caravanas-mercadorias-e-ideias-entre-asia-e-europa-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:19 -03 | expira 2026-12-21 20:19 -03 | EM13CHS101
RESERVADO | roupa-de-segunda-mao-vendida-como-vintage-por-preco-de-nova-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 18:19 -03 | expira 2026-12-21 20:19 -03 | EM13CHS303
RESERVADO | rua-alagada-depois-da-chuva-forte-interrompendo-linha-de-onibus-do-bairro-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:19 -03 | expira 2026-12-21 20:19 -03 | EM13CHS202
RESERVADO | rua-com-bar-restaurante-e-moradia-disputando-silencio-na-madrugada-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 18:19 -03 | expira 2026-12-21 20:19 -03 | EM13CHS205
RESERVADO | sacola-reutilizavel-substituindo-saco-plastico-nas-compras-da-semana-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:19 -03 | expira 2026-12-21 20:19 -03 | EM13CHS202
RESERVADO | safrista-que-segue-a-colheita-entre-regioes-do-pais-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 18:19 -03 | expira 2026-12-21 20:19 -03 | EM13CHS402
RESERVADO | sal-grosso-desidratando-carne-seca-e-barrando-crescimento-de-bacterias-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:19 -03 | expira 2026-12-21 20:19 -03 | EM13CNT104
RESERVADO | salario-recebido-e-contas-vencendo-antes-do-fim-do-mes-na-casa-alugada-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:19 -03 | expira 2026-12-21 20:19 -03 | EM13CHS103
RESERVADO | salinizacao-solos-irrigados-vale-sao-francisco-drenagem-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 18:19 -03 | expira 2026-12-21 20:19 -03 | EM13CHS301
RESERVADO | salmonicultura-chile-gaiolas-mar-antibioticos-algas-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 18:19 -03 | expira 2026-12-21 20:19 -03 | EM13CHS302
RESERVADO | selo-postal-e-correio-regular-encurtando-cartas-entre-cidades-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:19 -03 | expira 2026-12-21 20:19 -03 | EM13CHS101
RESERVADO | semaforo-inteligente-abrindo-verde-para-ambulancia-em-horario-de-pico-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:19 -03 | expira 2026-12-21 20:19 -03 | EM13CHS202
RESERVADO | semaforo-solar-com-bateria-mantendo-cruzamento-funcionando-no-apagao-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:19 -03 | expira 2026-12-21 20:19 -03 | EM13CNT106
RESERVADO | sementes-de-andiroba-coletadas-por-mulheres-da-floresta-amazonica-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 18:19 -03 | expira 2026-12-21 20:19 -03 | EM13CHS205
RESERVADO | senkaku-diaoyu-china-japao-pesca-mar-china-oriental-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 18:19 -03 | expira 2026-12-21 20:19 -03 | EM13CHS204
RESERVADO | sensor-de-glicose-no-sangue-gerando-corrente-proporcional-ao-acucar-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:19 -03 | expira 2026-12-21 20:19 -03 | EM13CNT107
RESERVADO | sensor-de-presenca-acendendo-luz-do-corredor-quando-morador-se-aproxima-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:19 -03 | expira 2026-12-21 20:19 -03 | EM13CNT308
RESERVADO | serie-estrangeira-assistida-com-legenda-e-girias-incorporadas-na-escola-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 18:19 -03 | expira 2026-12-21 20:19 -03 | EM13CHS501
RESERVADO | servidor-que-recusa-presente-de-empresa-licitante-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 18:19 -03 | expira 2026-12-21 20:19 -03 | EM13CHS502
RESERVADO | shein-pacotes-china-remessa-conforme-lojistas-brasil-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 18:19 -03 | expira 2026-12-21 20:19 -03 | EM13CHS302
RESERVADO | simbolos-de-camping-cachoeira-e-posto-num-folheto-de-parque-estadual-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 18:19 -03 | expira 2026-12-21 20:19 -03 | EM13CHS106
RESERVADO | sindicato-de-entregadores-organizando-paralisacao-por-aplicativo-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 18:19 -03 | expira 2026-12-21 20:19 -03 | EM13CHS403
RESERVADO | sitio-dividido-entre-herdeiros-ate-ficar-pequeno-demais-para-sustentar-familia-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 18:19 -03 | expira 2026-12-21 20:19 -03 | EM13CHS205
RESERVADO | skate-em-pista-publica-manobras-e-ocupacao-da-praca-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:19 -03 | expira 2026-12-21 20:19 -03 | EM13LGG501
RESERVADO | soja-seguida-de-milho-safrinha-na-mesma-area-ao-longo-do-ano-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 18:19 -03 | expira 2026-12-21 20:19 -03 | EM13CHS302
RESERVADO | solo-tremendo-e-paredes-rachando-perto-de-uma-falha-ativa-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 18:19 -03 | expira 2026-12-21 20:19 -03 | EM13CHS206
RESERVADO | sotaque-do-aluno-novo-imitado-no-recreio-ate-virar-apelido-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 18:19 -03 | expira 2026-12-21 20:19 -03 | EM13CHS502
RESERVADO | suco-em-po-ficando-fraco-quando-garrafa-recebe-agua-alem-da-marca-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:19 -03 | expira 2026-12-21 20:19 -03 | EM13CNT101
RESERVADO | sumo-japones-ritual-do-dohyo-e-disputa-no-circulo-de-argila-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:19 -03 | expira 2026-12-21 20:19 -03 | EM13LGG501
RESERVADO | suor-evaporando-da-pele-e-resfriando-o-corpo-durante-corrida-matinal-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:19 -03 | expira 2026-12-21 20:19 -03 | EM13CNT102
RESERVADO | surf-leitura-das-ondas-e-equilibrio-sobre-a-prancha-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:19 -03 | expira 2026-12-21 20:19 -03 | EM13LGG501
RESERVADO | talidomida-enantiomeros-gestantes-anos-sessenta-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:19 -03 | expira 2026-12-21 20:19 -03 | EM13CNT107
RESERVADO | tanques-escavados-de-tilapia-lancando-efluente-em-corrego-de-pequena-bacia-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 18:19 -03 | expira 2026-12-21 20:19 -03 | EM13CHS302
RESERVADO | tarifa-em-faixas-de-agua-cobrando-mais-de-quem-consome-acima-do-basico-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:19 -03 | expira 2026-12-21 20:19 -03 | EM13CHS103
RESERVADO | tarifa-integrada-permitindo-trocar-de-onibus-sem-pagar-duas-vezes-no-trajeto-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:19 -03 | expira 2026-12-21 20:19 -03 | EM13CHS202
RESERVADO | taxa-visitante-veneza-excursionistas-moradores-laguna-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 18:19 -03 | expira 2026-12-21 20:19 -03 | EM13CHS303
RESERVADO | teatro-de-bonecos-mamulengo-na-feira-com-personagens-de-madeira-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:19 -03 | expira 2026-12-21 20:19 -03 | EM13CHS104
RESERVADO | teatro-grego-antigo-coro-mascaras-e-arquibancada-ao-ar-livre-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:19 -03 | expira 2026-12-21 20:19 -03 | EM13LGG602
RESERVADO | telegrafo-e-cabos-submarinos-mensagens-em-minutos-entre-continentes-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:19 -03 | expira 2026-12-21 20:19 -03 | EM13CHS202
RESERVADO | tenis-de-marca-parcelado-em-dez-vezes-para-acompanhar-o-grupo-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 18:19 -03 | expira 2026-12-21 20:19 -03 | EM13CHS303
RESERVADO | terminal-rodoviario-transferido-para-a-borda-e-lojas-antigas-esvaziadas-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 18:31 -03 | expira 2026-12-21 20:31 -03 | EM13CHS206
RESERVADO | time-de-varzea-com-camisa-patrocinada-pela-padaria-do-bairro-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 18:31 -03 | expira 2026-12-21 20:31 -03 | EM13CHS501
RESERVADO | tiro-com-arco-alvo-concentracao-e-postura-do-arqueiro-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:31 -03 | expira 2026-12-21 20:31 -03 | EM13LGG501
RESERVADO | titanio-protese-quadril-idoso-implantada-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:31 -03 | expira 2026-12-21 20:31 -03 | EM13CNT307
RESERVADO | topo-plano-de-chapada-com-bordas-ingremes-sobre-o-cerrado-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 18:31 -03 | expira 2026-12-21 20:31 -03 | EM13CHS206
RESERVADO | torcedor-negro-com-mochila-esvaziada-na-revista-do-estadio-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 18:31 -03 | expira 2026-12-21 20:31 -03 | EM13CHS401
RESERVADO | torcida-organizada-que-coreografa-bandeirao-e-disputa-espaco-na-arquibancada-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 18:31 -03 | expira 2026-12-21 20:31 -03 | EM13CHS501
RESERVADO | torcida-que-assiste-ao-jogo-pelo-celular-no-bar-sem-televisao-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 18:31 -03 | expira 2026-12-21 20:31 -03 | EM13CHS202
RESERVADO | trabalhador-de-posto-dispensado-apos-instalacao-de-bombas-automaticas-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 18:31 -03 | expira 2026-12-21 20:31 -03 | EM13CHS403
RESERVADO | trabalhador-mais-velho-descartado-em-selecao-por-idade-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 18:31 -03 | expira 2026-12-21 20:31 -03 | EM13CHS402
RESERVADO | trabalhador-negro-promovido-mais-tarde-que-colegas-brancos-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 18:31 -03 | expira 2026-12-21 20:31 -03 | EM13CHS402
RESERVADO | trabalhador-que-dorme-num-municipio-e-se-emprega-noutro-todos-os-dias-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 18:31 -03 | expira 2026-12-21 20:31 -03 | EM13CHS201
RESERVADO | trabalhador-que-pega-tres-onibus-para-chegar-ao-emprego-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 18:31 -03 | expira 2026-12-21 20:31 -03 | EM13CHS606
RESERVADO | trabalhadora-domestica-exigindo-carteira-assinada-e-ferias-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 18:31 -03 | expira 2026-12-21 20:31 -03 | EM13CHS403
RESERVADO | trabalhadores-resgatados-de-carvoaria-sem-registro-e-com-divida-na-venda-da-fazenda-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 18:31 -03 | expira 2026-12-21 20:31 -03 | EM13CHS302
RESERVADO | transnistria-moldavia-deposito-municoes-rio-dniester-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 18:31 -03 | expira 2026-12-21 20:31 -03 | EM13CHS205
RESERVADO | transporte-escolar-rural-buscando-aluno-em-estrada-de-terra-distante-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:31 -03 | expira 2026-12-21 20:31 -03 | EM13CHS202
RESERVADO | travessia-elevada-em-frente-ao-hospital-reduzindo-velocidade-dos-carros-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:31 -03 | expira 2026-12-21 20:31 -03 | EM13CHS202
RESERVADO | tribunal-de-contas-reprovando-obra-inaugurada-sem-licenca-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 18:31 -03 | expira 2026-12-21 20:31 -03 | EM13CHS502
RESERVADO | troca-de-produto-com-defeito-na-loja-com-nota-fiscal-guardada-na-gaveta-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:31 -03 | expira 2026-12-21 20:31 -03 | EM13CHS202
RESERVADO | tropicalia-guitarra-eletrica-misturada-a-tradicao-popular-brasileira-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:31 -03 | expira 2026-12-21 20:31 -03 | EM13LGG602
RESERVADO | turma-de-colhedores-de-laranja-viajando-de-madrugada-em-onibus-da-empreiteira-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 18:31 -03 | expira 2026-12-21 20:31 -03 | EM13CHS302
RESERVADO | turma-de-escola-particular-e-turma-de-escola-publica-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 18:31 -03 | expira 2026-12-21 20:31 -03 | EM13CHS401
RESERVADO | unboxing-de-brinquedo-feito-por-crianca-influenciadora-assistido-por-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 18:31 -03 | expira 2026-12-21 20:31 -03 | EM13CHS303
RESERVADO | universidade-publica-prestando-contas-do-orcamento-em-audiencia-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 18:31 -03 | expira 2026-12-21 20:31 -03 | EM13CHS502
RESERVADO | urna-eletronica-auditada-por-partidos-e-universidades-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 18:31 -03 | expira 2026-12-21 20:31 -03 | EM13CHS502
RESERVADO | varzea-alagavel-ao-lado-do-rio-recebendo-sedimentos-a-cada-cheia-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 18:31 -03 | expira 2026-12-21 20:31 -03 | EM13CHS206
RESERVADO | vazamento-silencioso-na-descarga-aumentando-a-conta-de-agua-da-familia-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:31 -03 | expira 2026-12-21 20:31 -03 | EM13CHS103
RESERVADO | venda-de-roupas-pelo-grupo-de-mensagens-entre-vizinhas-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 18:31 -03 | expira 2026-12-21 20:31 -03 | EM13CHS303
RESERVADO | ventilador-de-teto-circulando-ar-e-adiando-ligar-aparelho-refrigerador-no-quarto-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:31 -03 | expira 2026-12-21 20:31 -03 | EM13CNT303
RESERVADO | vento-fresco-do-mar-chegando-a-praia-no-meio-da-tarde-de-sol-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 18:31 -03 | expira 2026-12-21 20:31 -03 | EM13CHS206
RESERVADO | vento-que-muda-de-direcao-com-a-estacao-e-traz-a-chuvada-para-a-india-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 18:31 -03 | expira 2026-12-21 20:31 -03 | EM13CHS206
RESERVADO | vereador-que-troca-emprego-publico-por-apoio-na-eleicao-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 18:31 -03 | expira 2026-12-21 20:31 -03 | EM13CHS501
RESERVADO | video-curto-de-danca-repetido-por-criancas-de-escolas-diferentes-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 18:31 -03 | expira 2026-12-21 20:31 -03 | EM13CHS202
RESERVADO | vigia-noturno-que-dorme-de-dia-e-perde-convivio-com-filhos-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 18:31 -03 | expira 2026-12-21 20:31 -03 | EM13CHS402
RESERVADO | vitamina-c-escurecimento-maca-cortada-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:31 -03 | expira 2026-12-21 20:31 -03 | EM13CNT104
RESERVADO | volei-de-praia-dupla-areia-vento-e-leitura-do-bloqueio-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:31 -03 | expira 2026-12-21 20:31 -03 | EM13LGG502
RESERVADO | voo-que-sai-de-sao-paulo-a-noite-e-chega-a-lisboa-com-relogio-adiantado-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 18:31 -03 | expira 2026-12-21 20:31 -03 | EM13CHS106
RESERVADO | xadrez-relogio-de-partida-abertura-e-calculo-de-variantes-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:31 -03 | expira 2026-12-21 20:31 -03 | EM13LGG501
RESERVADO | xarope-concentrado-diluido-em-copo-de-agua-antes-de-dar-a-crianca-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:31 -03 | expira 2026-12-21 20:31 -03 | EM13CNT101
PUBLICADO | convite-festa-junina-de-escola-rural-no-enem | https://www.matematico10.com.br/projetos/B/convite-festa-junina-de-escola-rural-no-enem | andradepsageral@gmail.com | 2026-12-21 18:45 -03
PUBLICADO | anuncio-de-feira-antigo-e-cartaz-atual-no-enem | https://www.matematico10.com.br/projetos/B/anuncio-de-feira-antigo-e-cartaz-atual-no-enem | andradepsageral@gmail.com | 2026-12-21 18:45 -03
PUBLICADO | clube-do-livro-e-romance-de-cartas-no-enem | https://www.matematico10.com.br/projetos/B/clube-do-livro-e-romance-de-cartas-no-enem | andradepsageral@gmail.com | 2026-12-21 18:45 -03
BARRADO | carta-de-leitor-por-ciclovia-na-avenida-no-enem | nao publicado na fila apos upload 2b99db1 (reprovado/semelhante), nao reenviar | andradepsageral@gmail.com | 2026-12-21 18:45 -03
BARRADO | debate-sobre-poema-da-cidade-de-madrugada-no-enem | nao publicado na fila apos upload 2b99db1 (reprovado/semelhante), nao reenviar | andradepsageral@gmail.com | 2026-12-21 18:45 -03

RESERVADO | acordo-coletivo-garantindo-vale-e-jornada-menor-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 18:50 -03 | expira 20:50 | EM13CHS402
RESERVADO | adolescente-ouvindo-musica-global-e-criando-versao-local-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 18:50 -03 | expira 20:50 | EM13CHS101
RESERVADO | aeroporto-concentrando-conexoes-de-voos-de-todo-o-continente-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 18:50 -03 | expira 20:50 | EM13CHS102
RESERVADO | afegaos-recem-chegados-aprendem-portugues-parana-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 18:50 -03 | expira 20:50 | EM13CHS401
RESERVADO | agencia-de-checagem-desmente-foto-antiga-de-enchente-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 18:50 -03 | expira 20:50 | EM13CHS202
RESERVADO | agentes-apreendendo-contrabando-em-fronteira-seca-do-oeste-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 18:50 -03 | expira 20:50 | EM13CHS103
RESERVADO | agua-tratada-de-reuso-regando-parque-da-cidade-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 18:50 -03 | expira 20:50 | EM13CHS304
RESERVADO | aguas-negras-rio-negro-acidez-humus-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 18:50 -03 | expira 20:50 | EM13CHS302
RESERVADO | algoritmo-recomenda-video-extremista-apos-jogo-online-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 18:50 -03 | expira 20:50 | EM13CHS505
RESERVADO | alianca-militar-ampliando-membros-na-fronteira-de-potencia-rival-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 18:50 -03 | expira 20:50 | EM13CHS103
RESERVADO | aluno-asiatico-apelido-olhos-puxados-recreio-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 18:50 -03 | expira 20:50 | EM13CHS505
RESERVADO | aluno-autista-fone-abafador-sala-barulhenta-prova-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 18:50 -03 | expira 20:50 | EM13CHS505
RESERVADO | alunos-medindo-distancia-no-mapa-do-bairro-com-regua-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 18:50 -03 | expira 20:50 | EM13CHS104
RESERVADO | antibiotico-guardado-na-gaveta-para-a-proxima-gripe-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:50 -03 | expira 20:50 | EM13CNT104
RESERVADO | apicum-salgado-manguezal-maranhao-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 18:50 -03 | expira 20:50 | EM13CHS302
RESERVADO | apostila-aberta-no-intervalo-do-almoco-do-escritorio-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 18:50 -03 | expira 20:50 | EM13CHS402
RESERVADO | aquifero-fraturado-cristalino-semiarido-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 18:50 -03 | expira 20:50 | EM13CHS302
RESERVADO | ar-condicionado-pingando-com-o-filtro-cheio-de-poeira-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:50 -03 | expira 20:50 | EM13CNT308
RESERVADO | argissolo-horizonte-bt-textural-encosta-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 18:50 -03 | expira 20:50 | EM13CHS302
RESERVADO | assedio-onibus-lotado-botao-denuncia-campanha-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 18:50 -03 | expira 20:50 | EM13CHS505
RESERVADO | assembleia-sindical-votando-greve-por-reajuste-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 18:50 -03 | expira 20:50 | EM13CHS401
RESERVADO | associacao-de-moradores-constroi-centro-comunitario-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 18:50 -03 | expira 20:50 | EM13CHS604
RESERVADO | aterro-sanitario-com-chorume-tratado-e-gas-aproveitado-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 18:50 -03 | expira 20:50 | EM13CHS301
RESERVADO | atleta-cadeirante-corrida-rua-podio-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 18:50 -03 | expira 20:50 | EM13CHS505
RESERVADO | atol-rocas-anel-recifal-atlantico-sul-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 18:50 -03 | expira 20:50 | EM13CHS206
RESERVADO | audiencia-publica-que-reescreve-o-plano-da-cidade-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 18:50 -03 | expira 20:50 | EM13CHS603
RESERVADO | audiodescricao-narrando-cenas-para-publico-cego-no-teatro-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:50 -03 | expira 20:50 | EM13LGG603
RESERVADO | auxilio-aluguel-para-familia-retirada-de-area-de-risco-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 18:50 -03 | expira 20:50 | EM13CHS605
RESERVADO | avo-aposentada-sustentando-casa-com-beneficio-minimo-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 18:50 -03 | expira 20:50 | EM13CHS606
RESERVADO | avo-aprende-pix-fila-banco-neto-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 18:50 -03 | expira 20:50 | EM13CHS202
RESERVADO | badminton-com-peteca-de-penas-cruzando-a-rede-alta-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:50 -03 | expira 20:50 | EM13LGG202
RESERVADO | baiana-acaraje-tabuleiro-salvador-ponto-tradicional-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 18:50 -03 | expira 20:50 | EM13CHS606
RESERVADO | bale-classico-com-sapatilha-de-ponta-e-pirueta-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:50 -03 | expira 20:50 | EM13LGG605
RESERVADO | balsa-atravessando-o-rio-com-carros-entre-duas-cidades-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 18:50 -03 | expira 20:50 | EM13CHS206
RESERVADO | bancada-religiosa-negocia-votos-no-congresso-nacional-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 18:50 -03 | expira 20:50 | EM13CHS603
RESERVADO | barbearia-antiga-com-cadeira-reclinavel-e-conversa-sobre-futebol-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:50 -03 | expira 20:50 | EM13CHS303
RESERVADO | basquete-de-rua-na-quadra-de-cimento-com-cesta-sem-rede-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:50 -03 | expira 20:50 | EM13CHS502
RESERVADO | batalha-de-rap-com-rimas-improvisadas-na-praca-da-juventude-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:50 -03 | expira 20:50 | EM13LGG606
RESERVADO | bicicleta-compartilhada-completando-o-trajeto-do-metro-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 18:50 -03 | expira 20:50 | EM13CHS603
RESERVADO | bicicleta-subindo-a-ladeira-na-marcha-mais-leve-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:50 -03 | expira 20:50 | EM13CNT101
RESERVADO | bienal-de-arte-com-instalacoes-ocupando-pavilhao-inteiro-de-exposicoes-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:50 -03 | expira 20:50 | EM13LGG303
RESERVADO | bilhete-de-integracao-trocando-de-onibus-sem-pagar-outra-passagem-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:50 -03 | expira 20:50 | EM13CHS206
RESERVADO | blitz-da-lei-seca-com-bafometro-na-saida-da-festa-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:50 -03 | expira 20:50 | EM13CHS206
RESERVADO | bloco-de-carnaval-desfilando-com-fantasia-caseira-pelas-ruas-do-bairro-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:50 -03 | expira 20:50 | EM13LGG602
RESERVADO | boliche-com-pinos-derrubados-em-pista-encerada-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:50 -03 | expira 20:50 | EM13LGG201
RESERVADO | bolsa-de-permanencia-pagando-onibus-e-xerox-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 18:50 -03 | expira 20:50 | EM13CHS401
RESERVADO | bolsa-familia-comprando-material-e-comida-do-mes-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 18:50 -03 | expira 20:50 | EM13CHS606
RESERVADO | bombinha-usada-na-crise-de-asma-durante-a-noite-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:50 -03 | expira 20:50 | EM13CNT207
RESERVADO | bonde-antigo-levando-passageiros-em-pe-pelo-centro-historico-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:50 -03 | expira 20:50 | EM13CHS306
RESERVADO | bonde-moderno-sobre-trilhos-revitalizando-o-centro-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 18:50 -03 | expira 20:50 | EM13CHS603
RESERVADO | brisa-vale-montanha-chapada-diamantina-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 18:50 -03 | expira 20:50 | EM13CHS206
RESERVADO | bueiro-entupido-com-sacolas-transbordando-na-primeira-chuva-forte-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:50 -03 | expira 20:50 | EM13CNT203
RESERVADO | bumba-meu-boi-com-personagens-coloridos-dancando-a-historia-do-boi-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:50 -03 | expira 20:50 | EM13LGG201
RESERVADO | busca-ativa-visita-aluno-faltoso-na-casa-da-familia-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 18:50 -03 | expira 20:50 | EM13CHS606
RESERVADO | busca-na-internet-mostrando-anuncio-antes-do-endereco-oficial-do-orgao-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:50 -03 | expira 20:50 | EM13LGG102
RESERVADO | cabo-de-rede-mordido-pelo-gato-interrompendo-a-aula-ao-vivo-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:50 -03 | expira 20:50 | EM13LGG701
RESERVADO | cabo-submarino-trazendo-internet-de-outro-continente-ao-litoral-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 18:50 -03 | expira 20:50 | EM13CHS101
RESERVADO | caca-interceptando-aviao-sem-autorizacao-no-espaco-aereo-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 18:50 -03 | expira 20:50 | EM13CHS103
RESERVADO | cadeirante-desviando-de-poste-em-calcada-estreita-do-centro-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 18:50 -03 | expira 20:50 | EM13CHS204
RESERVADO | cadeirinha-da-crianca-instalada-no-banco-traseiro-do-carro-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 18:50 -03 | expira 20:50 | EM13CHS206

RESERVADO | cafeicultor-acompanhando-preco-da-saca-na-bolsa-de-nova-york-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:00 -03 | expira 21:00 | EM13CHS102
RESERVADO | caixa-amarela-mais-barata-receitada-pelo-medico-na-drogaria-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:00 -03 | expira 21:00 | EM13CHS103
RESERVADO | caixa-de-supermercado-em-pe-sem-pausa-para-agua-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:00 -03 | expira 21:00 | EM13CHS402
RESERVADO | caixa-surpresa-assinatura-roupas-mes-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:00 -03 | expira 21:00 | EM13CHS303
RESERVADO | calouros-trote-pintura-rosto-veteranos-universidade-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:00 -03 | expira 21:00 | EM13CHS401
RESERVADO | caminhoneiro-atravessando-ponte-de-fronteira-com-carga-fiscalizada-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:00 -03 | expira 21:00 | EM13CHS103
RESERVADO | campeonato-esports-celular-equipe-bairro-treino-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:00 -03 | expira 21:00 | EM13CHS604
RESERVADO | campinarana-areia-branca-alto-rio-negro-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:00 -03 | expira 21:00 | EM13CHS302
RESERVADO | cancelamento-virtual-expoe-acusado-sem-julgamento-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:00 -03 | expira 21:00 | EM13CHS504
RESERVADO | canion-itaimbezinho-paredes-basalticas-aparados-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:00 -03 | expira 21:00 | EM13CHS206
RESERVADO | capacete-bem-afivelado-do-passageiro-na-garupa-da-moto-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:00 -03 | expira 21:00 | EM13CHS206
RESERVADO | capacete-de-bicicleta-ajustado-antes-de-sair-para-a-escola-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:00 -03 | expira 21:00 | EM13CNT306
RESERVADO | capital-regional-abastecendo-comercio-de-pequenas-cidades-do-entorno-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:00 -03 | expira 21:00 | EM13CHS103
RESERVADO | capital-regional-que-comanda-cidades-menores-ao-redor-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:00 -03 | expira 21:00 | EM13CHS401
RESERVADO | capoeira-em-roda-na-praca-com-berimbau-palmas-e-ginga-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:00 -03 | expira 21:00 | EM13LGG107
RESERVADO | captura-fluvial-pirataria-cabeceira-serra-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:00 -03 | expira 21:00 | EM13CHS206
RESERVADO | carencia-do-plano-de-saude-em-atendimento-de-urgencia-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:00 -03 | expira 21:00 | EM13CHS103
RESERVADO | carro-fechado-esquentando-sob-o-sol-do-estacionamento-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:00 -03 | expira 21:00 | EM13CNT103
RESERVADO | cartao-de-vacina-atualizado-no-posto-de-saude-do-bairro-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:00 -03 | expira 21:00 | EM13CHS201
RESERVADO | carteira-de-trabalho-digital-no-primeiro-emprego-com-registro-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:00 -03 | expira 21:00 | EM13CHS103
RESERVADO | casal-idoso-namoro-banco-praca-filhos-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:00 -03 | expira 21:00 | EM13CHS505
RESERVADO | casamento-inter-religioso-catolica-evangelico-cerimonia-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:00 -03 | expira 21:00 | EM13CHS401
RESERVADO | casarao-tombado-com-fachada-de-azulejos-sendo-restaurado-por-especialistas-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:00 -03 | expira 21:00 | EM13CHS504
RESERVADO | casas-sobre-estacas-convivendo-com-a-mare-cheia-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:00 -03 | expira 21:00 | EM13CHS304
RESERVADO | casting-novela-protagonista-colorismo-pele-clara-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:00 -03 | expira 21:00 | EM13CHS606
RESERVADO | catadora-de-lata-vendendo-material-por-quilo-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:00 -03 | expira 21:00 | EM13CHS402
RESERVADO | cavalhada-com-cavaleiros-de-roupas-coloridas-encenando-batalha-antiga-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:00 -03 | expira 21:00 | EM13CHS402
RESERVADO | celular-aceso-de-madrugada-atrasando-o-sono-do-estudante-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:00 -03 | expira 21:00 | EM13CNT104
RESERVADO | celular-carregando-toda-noite-na-tomada-do-quarto-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:00 -03 | expira 21:00 | EM13CNT308
RESERVADO | celular-montado-com-componentes-vindos-de-dez-paises-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:00 -03 | expira 21:00 | EM13CHS102
RESERVADO | celular-na-mao-dirigindo-tirando-o-olho-da-pista-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:00 -03 | expira 21:00 | EM13CHS206
RESERVADO | censura-previa-a-peca-de-teatro-gera-protesto-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:00 -03 | expira 21:00 | EM13CHS504
RESERVADO | centro-de-distribuicao-na-margem-da-rodovia-empregando-o-bairro-vizinho-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:00 -03 | expira 21:00 | EM13CHS206
RESERVADO | certidao-de-obito-para-encerrar-conta-do-avo-falecido-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:00 -03 | expira 21:00 | EM13CHS602
RESERVADO | chapa-de-oposicao-impugna-eleicao-do-sindicato-metalurgico-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:00 -03 | expira 21:00 | EM13CHS401
RESERVADO | chernozem-estepe-ucraniana-humus-profundo-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:00 -03 | expira 21:00 | EM13CHS302
RESERVADO | choro-com-bandolim-e-cavaquinho-em-roda-no-bar-da-esquina-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:00 -03 | expira 21:00 | EM13LGG206
RESERVADO | chuva-orografica-barlavento-serra-geral-catarinense-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:00 -03 | expira 21:00 | EM13CHS206
RESERVADO | ciclista-sinalizando-com-a-mao-antes-de-virar-na-ciclovia-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:00 -03 | expira 21:00 | EM13CHS206
RESERVADO | ciclone-extratropical-costa-gaucha-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:00 -03 | expira 21:00 | EM13CHS206
RESERVADO | ciclovia-separada-por-balizadores-em-avenida-movimentada-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:00 -03 | expira 21:00 | EM13CNT308
RESERVADO | cidade-media-do-interior-com-universidade-e-hospital-polo-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:00 -03 | expira 21:00 | EM13CHS401
RESERVADO | cidade-que-encolhe-mesmo-com-bebe-nascendo-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:00 -03 | expira 21:00 | EM13CHS202
RESERVADO | cientistas-de-varios-paises-pesquisando-juntos-na-antartida-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:00 -03 | expira 21:00 | EM13CHS103
RESERVADO | cinema-mudo-com-pianista-tocando-ao-vivo-na-sala-de-projecao-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:00 -03 | expira 21:00 | EM13LGG103
RESERVADO | cinto-de-seguranca-no-banco-traseiro-em-viagem-curta-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:00 -03 | expira 21:00 | EM13CHS206
RESERVADO | circo-de-lona-montado-no-terreno-baldio-com-palhaco-e-trapezio-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:00 -03 | expira 21:00 | EM13LGG203
RESERVADO | cobranca-indevida-na-conta-do-telefone-contestada-na-operadora-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:00 -03 | expira 21:00 | EM13CHS103
RESERVADO | codigo-de-verificacao-chegando-ao-celular-para-entrar-no-banco-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:00 -03 | expira 21:00 | EM13CNT308
RESERVADO | coleta-seletiva-separando-vidro-papel-e-organico-em-casa-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:00 -03 | expira 21:00 | EM13CHS206
RESERVADO | compra-parcelada-do-tenis-em-doze-vezes-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:00 -03 | expira 21:00 | EM13CHS303
RESERVADO | computador-disputado-para-inscricao-do-exame-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:00 -03 | expira 21:00 | EM13CHS606
RESERVADO | concentracao-de-midia-em-poucas-empresas-de-comunicacao-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:00 -03 | expira 21:00 | EM13CHS505
RESERVADO | concurso-publico-seleciona-professores-por-prova-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:00 -03 | expira 21:00 | EM13CHS505
RESERVADO | condominio-longe-do-centro-dependente-de-carro-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:00 -03 | expira 21:00 | EM13CHS403
RESERVADO | confluencia-brasil-malvinas-foz-prata-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:00 -03 | expira 21:00 | EM13CHS302
RESERVADO | congada-coroacao-reis-congo-minas-gerais-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:00 -03 | expira 21:00 | EM13CHS401
RESERVADO | conselho-municipal-de-saude-fiscaliza-fila-de-exames-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:00 -03 | expira 21:00 | EM13CHS605
RESERVADO | consorcio-de-municipios-gerindo-o-onibus-da-regiao-metropolitana-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:00 -03 | expira 21:00 | EM13CHS204
RESERVADO | conta-de-luz-atrasada-e-vela-na-mesa-do-jantar-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:00 -03 | expira 21:00 | EM13CHS606
RESERVADO | discussao-familias-celular-guardado-na-aula-no-enem | Português | andradepsageral@gmail.com | 2026-12-21 19:10 -03 | expira 21:10 | EM13LP05
RESERVADO | conto-amazonico-na-cheia-que-isola-ribeirinhos-no-enem | Literatura | andradepsageral@gmail.com | 2026-12-21 19:10 -03 | expira 21:10 | EM13LP52
RESERVADO | rap-que-cita-verso-classico-na-batalha-no-enem | Literatura | andradepsageral@gmail.com | 2026-12-21 19:10 -03 | expira 21:10 | EM13LP50
RESERVADO | cronica-do-time-de-varzea-lida-em-grupo-no-enem | Literatura | andradepsageral@gmail.com | 2026-12-21 19:10 -03 | expira 21:10 | EM13LP46
RESERVADO | heroi-romantico-e-entregador-de-aplicativo-no-enem | Literatura | andradepsageral@gmail.com | 2026-12-21 19:10 -03 | expira 21:10 | EM13LP48

RESERVADO | contrato-temporario-renovado-sem-virar-efetivo-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:10 -03 | expira 21:10 | EM13CHS402
RESERVADO | contribuinte-autonomo-pagando-guia-do-inss-atrasada-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:10 -03 | expira 21:10 | EM13CHS402
RESERVADO | copas-de-arvore-concentradas-no-bairro-rico-e-rua-nua-na-periferia-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:10 -03 | expira 21:10 | EM13CHS304
RESERVADO | coracao-acelerado-ao-subir-a-escada-do-predio-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:10 -03 | expira 21:10 | EM13CNT202
RESERVADO | coral-de-vozes-ensaiando-no-salao-com-partituras-nas-maos-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:10 -03 | expira 21:10 | EM13LGG204
RESERVADO | cordel-feira-caruaru-folhetos-barbante-poetas-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:10 -03 | expira 21:10 | EM13CHS401
RESERVADO | coreto-da-praca-com-banda-municipal-tocando-no-domingo-a-tarde-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:10 -03 | expira 21:10 | EM13CHS205
RESERVADO | corredor-bioceanico-ligando-porto-atlantico-ao-pacifico-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:10 -03 | expira 21:10 | EM13CHS102
RESERVADO | corredor-de-onibus-rapido-com-estacao-e-ultrapassagem-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:10 -03 | expira 21:10 | EM13CHS603
RESERVADO | corrupcao-em-licitacao-de-obra-publica-investigada-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:10 -03 | expira 21:10 | EM13CHS505
RESERVADO | cortico-no-centro-com-banheiro-para-vinte-quartos-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:10 -03 | expira 21:10 | EM13CHS403
RESERVADO | cosplay-convencao-anime-adolescente-fantasia-personagem-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:10 -03 | expira 21:10 | EM13CHS604
RESERVADO | cota-racial-mudando-composicao-da-turma-de-direito-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:10 -03 | expira 21:10 | EM13CHS401
RESERVADO | craton-sao-francisco-rochas-antigas-bahia-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:10 -03 | expira 21:10 | EM13CHS206
RESERVADO | creche-com-vaga-sobrando-e-turma-de-bebe-menor-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:10 -03 | expira 21:10 | EM13CHS201
RESERVADO | creche-sem-vaga-e-mae-recusando-emprego-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:10 -03 | expira 21:10 | EM13CHS401
RESERVADO | cuesta-botucatu-frente-escarpada-sp-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:10 -03 | expira 21:10 | EM13CHS206
RESERVADO | culto-em-galpao-alugado-recebe-reclamacao-de-barulho-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:10 -03 | expira 21:10 | EM13CHS401
RESERVADO | curso-tecnico-abrindo-porta-na-industria-local-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:10 -03 | expira 21:10 | EM13CHS402
RESERVADO | defensoria-publica-atende-moradora-sem-advogado-particular-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:10 -03 | expira 21:10 | EM13CHS603
RESERVADO | desconto-sindical-autorizado-no-contracheque-do-bancario-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:10 -03 | expira 21:10 | EM13CHS402
RESERVADO | desempregado-entregando-curriculo-de-porta-em-porta-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:10 -03 | expira 21:10 | EM13CHS402
RESERVADO | desinformacao-sobre-vacina-circula-em-grupo-de-mensagens-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:10 -03 | expira 21:10 | EM13CHS502
RESERVADO | dez-milhoes-de-moradores-e-desafio-de-agua-e-transporte-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:10 -03 | expira 21:10 | EM13CHS202
RESERVADO | diarista-atravessando-cidade-para-limpar-apartamento-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:10 -03 | expira 21:10 | EM13CHS401
RESERVADO | diploma-revalidado-de-medico-formado-no-exterior-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:10 -03 | expira 21:10 | EM13CHS402
RESERVADO | diplomatas-dos-brics-criando-banco-de-desenvolvimento-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:10 -03 | expira 21:10 | EM13CHS102
RESERVADO | direitos-politicos-incluem-votar-e-ser-votado-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:10 -03 | expira 21:10 | EM13CHS604
RESERVADO | direitos-sociais-exigem-escola-saude-e-moradia-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:10 -03 | expira 21:10 | EM13CHS601
RESERVADO | diretor-indicado-pelo-prefeito-sem-eleicao-na-escola-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:10 -03 | expira 21:10 | EM13CHS603
RESERVADO | dirigente-sindical-transferido-apos-denunciar-horas-extras-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:10 -03 | expira 21:10 | EM13CHS402
RESERVADO | dois-comodos-divididos-por-duas-familias-vizinhas-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:10 -03 | expira 21:10 | EM13CHS606
RESERVADO | dois-filhos-por-casal-e-populacao-que-para-de-crescer-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:10 -03 | expira 21:10 | EM13CHS201
RESERVADO | dolina-carste-lagoa-santa-mg-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:10 -03 | expira 21:10 | EM13CHS206
RESERVADO | domingo-de-onibus-gratis-e-praca-cheia-de-familia-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:10 -03 | expira 21:10 | EM13CHS605
RESERVADO | dose-de-reforco-contra-tetanos-apos-ferimento-com-prego-enferrujado-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:10 -03 | expira 21:10 | EM13CNT104
RESERVADO | duas-familias-dividindo-um-quarto-e-um-banheiro-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:10 -03 | expira 21:10 | EM13CHS201
RESERVADO | duna-barcan-namibe-crescente-vento-constante-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:10 -03 | expira 21:10 | EM13CHS206
RESERVADO | eclipse-do-sol-observado-com-oculos-especiais-na-escola-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:10 -03 | expira 21:10 | EM13CNT204
RESERVADO | encaminhamento-do-postinho-para-exame-especializado-na-rede-sus-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:10 -03 | expira 21:10 | EM13CHS201
RESERVADO | encarceramento-em-massa-lota-presidios-sem-julgamento-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:10 -03 | expira 21:10 | EM13CHS503
RESERVADO | enfermeira-plantonista-trocando-turno-sem-descanso-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:10 -03 | expira 21:10 | EM13CHS402
RESERVADO | ensaio-de-samba-enredo-na-quadra-com-bateria-e-passistas-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:10 -03 | expira 21:10 | EM13LGG604
RESERVADO | ensino-religioso-confessional-escola-publica-pai-ateu-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:10 -03 | expira 21:10 | EM13CHS501
RESERVADO | entregador-de-aplicativo-esperando-pedido-na-calcada-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:10 -03 | expira 21:10 | EM13CHS404
RESERVADO | entregador-localizando-endereco-por-coordenadas-no-celular-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:10 -03 | expira 21:10 | EM13CHS104
RESERVADO | entregas-de-marmita-feitas-pela-cozinha-da-casa-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:10 -03 | expira 21:10 | EM13CHS403
RESERVADO | entregas-noturnas-abastecendo-supermercados-sem-transito-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:10 -03 | expira 21:10 | EM13CHS206
RESERVADO | escorregamento-planar-serra-mar-rodovia-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:10 -03 | expira 21:10 | EM13CHS206
RESERVADO | escova-e-pasta-com-fluor-depois-do-jantar-em-familia-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:10 -03 | expira 21:10 | EM13CNT104
RESERVADO | espeleotema-caverna-terra-ronca-goias-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:10 -03 | expira 21:10 | EM13CHS206
RESERVADO | espirros-seguidos-ao-varrer-o-quarto-empoeirado-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:10 -03 | expira 21:10 | EM13CNT207
RESERVADO | espodossolo-areia-branca-restinga-litoral-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:10 -03 | expira 21:10 | EM13CHS302
RESERVADO | estacao-antiga-com-relogio-na-plataforma-e-trilhos-desativados-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:10 -03 | expira 21:10 | EM13CHS601
RESERVADO | estacionamento-rotativo-com-tempo-limitado-na-rua-do-comercio-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:10 -03 | expira 21:10 | EM13CHS204
RESERVADO | estatua-de-pedra-corroida-pela-chuva-da-cidade-industrial-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:10 -03 | expira 21:10 | EM13CNT309
RESERVADO | estudante-angolano-universidade-sotaque-preconceito-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:10 -03 | expira 21:10 | EM13CHS401
RESERVADO | estudante-atravessando-a-fronteira-todos-os-dias-para-ir-a-escola-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:10 -03 | expira 21:10 | EM13CHS201
RESERVADO | etiqueta-de-promocao-com-preco-antigo-riscado-na-loja-de-roupas-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:10 -03 | expira 21:10 | EM13CHS101
RESERVADO | evaporito-sal-pre-sal-abertura-atlantico-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:10 -03 | expira 21:10 | EM13CHS206
BARRADO | discussao-familias-celular-guardado-na-aula-no-enem | tema semelhante a trilha existente celular-na-mesa-durante-o-almoco-de-domingo-em-familia-no-enem | andradepsageral@gmail.com
PUBLICADO | conto-amazonico-na-cheia-que-isola-ribeirinhos-no-enem | https://www.matematico10.com.br/projetos/B/conto-amazonico-na-cheia-que-isola-ribeirinhos-no-enem | andradepsageral@gmail.com
PUBLICADO | rap-que-cita-verso-classico-na-batalha-no-enem | https://www.matematico10.com.br/projetos/B/rap-que-cita-verso-classico-na-batalha-no-enem | andradepsageral@gmail.com
BARRADO | cronica-do-time-de-varzea-lida-em-grupo-no-enem | tema semelhante a trilha existente time-de-varzea-com-camisa-patrocinada-pela-padaria-do-bairro-no-enem | andradepsageral@gmail.com
BARRADO | heroi-romantico-e-entregador-de-aplicativo-no-enem | tema semelhante a trilha existente trilha-geografia-trabalho-por-aplicativos-entregadores-motoristas-e-a-uberizacao-do-territorio | andradepsageral@gmail.com

RESERVADO | exportador-vendendo-maquinas-sem-tarifa-dentro-do-mercosul-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:25 -03 | expira 21:25 | EM13CHS102
RESERVADO | fabrica-de-roupas-transferida-para-pais-de-salarios-baixos-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:25 -03 | expira 21:25 | EM13CHS102
RESERVADO | fabricante-denunciando-dumping-de-produto-vendido-abaixo-do-custo-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:25 -03 | expira 21:25 | EM13CHS102
RESERVADO | faixa-de-pedestres-e-sinal-verde-para-atravessar-a-avenida-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:25 -03 | expira 21:25 | EM13CHS206
RESERVADO | familia-acolhedora-recebe-crianca-afastada-dos-pais-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:25 -03 | expira 21:25 | EM13CHS502
RESERVADO | fandango-caicara-rabeca-litoral-parana-danca-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:25 -03 | expira 21:25 | EM13CHS401
RESERVADO | farol-aceso-na-rodovia-durante-o-dia-e-na-chuva-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:25 -03 | expira 21:25 | EM13CHS206
RESERVADO | favela-consolidada-com-comercio-e-casa-de-tres-andares-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:25 -03 | expira 21:25 | EM13CHS403
RESERVADO | feijao-com-couve-e-laranja-no-prato-do-almoco-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:25 -03 | expira 21:25 | EM13CNT104
RESERVADO | feira-de-artesanato-vendendo-pecas-de-artesaos-do-interior-na-capital-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:25 -03 | expira 21:25 | EM13CHS205
RESERVADO | feira-do-livro-com-estandes-autografos-e-criancas-escolhendo-historias-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:25 -03 | expira 21:25 | EM13LGG304
RESERVADO | feirante-montando-barraca-antes-do-amanhecer-na-rua-interditada-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:25 -03 | expira 21:25 | EM13CHS205
RESERVADO | feirante-pagando-taxa-da-banca-e-do-carreto-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:25 -03 | expira 21:25 | EM13CHS402
RESERVADO | festa-colonia-italiana-polenta-dialeto-avos-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:25 -03 | expira 21:25 | EM13CHS401
RESERVADO | festa-de-iemanja-com-flores-lancadas-ao-mar-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:25 -03 | expira 21:25 | EM13CHS102
RESERVADO | festa-quinze-anos-salao-bairro-ensaio-valsa-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:25 -03 | expira 21:25 | EM13CHS401
RESERVADO | festival-de-cinema-com-filmes-independentes-e-debate-apos-a-sessao-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:25 -03 | expira 21:25 | EM13LGG302
RESERVADO | fila-da-madrugada-para-lancamento-de-celular-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:25 -03 | expira 21:25 | EM13CHS303
RESERVADO | fila-no-orelhao-da-esquina-para-ligar-para-parente-distante-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:25 -03 | expira 21:25 | EM13CHS103
RESERVADO | filho-administra-pensao-do-pai-sob-curatela-judicial-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:25 -03 | expira 21:25 | EM13CHS502
RESERVADO | filho-de-porteiro-passando-em-medicina-publica-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:25 -03 | expira 21:25 | EM13CHS401
RESERVADO | filial-de-multinacional-remetendo-lucros-para-a-matriz-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:25 -03 | expira 21:25 | EM13CHS102
RESERVADO | filtro-de-barro-pingando-agua-fresca-no-canto-da-cozinha-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:25 -03 | expira 21:25 | EM13CHS106
RESERVADO | fiorde-geiranger-noruega-vale-afogado-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:25 -03 | expira 21:25 | EM13CHS206
RESERVADO | floresta-ombrofila-densa-epifitas-serra-mar-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:25 -03 | expira 21:25 | EM13CHS301
RESERVADO | fogao-a-lenha-com-panela-de-ferro-cozinhando-feijao-o-dia-todo-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:25 -03 | expira 21:25 | EM13CHS105
RESERVADO | fogueira-de-sao-joao-com-canjica-milho-verde-e-bandeirinhas-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:25 -03 | expira 21:25 | EM13LGG601
RESERVADO | folia-de-reis-cantando-de-casa-em-casa-com-viola-e-bandeira-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:25 -03 | expira 21:25 | EM13CHS403
RESERVADO | fone-no-volume-maximo-dentro-do-onibus-lotado-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:25 -03 | expira 21:25 | EM13CNT306
RESERVADO | forno-preaquecido-vazio-esperando-a-massa-que-ainda-esta-sendo-batida-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:25 -03 | expira 21:25 | EM13CNT106
RESERVADO | forte-no-litoral-com-canhoes-apontados-para-a-entrada-da-baia-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:25 -03 | expira 21:25 | EM13CHS505
RESERVADO | freio-abs-segurando-o-carro-na-pista-molhada-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:25 -03 | expira 21:25 | EM13CNT306
RESERVADO | frevo-com-sombrinha-colorida-e-passos-rapidos-nas-ladeiras-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:25 -03 | expira 21:25 | EM13LGG603
RESERVADO | fumaca-de-onibus-diesel-irritando-quem-espera-no-ponto-estreito-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:25 -03 | expira 21:25 | EM13CNT104
RESERVADO | galeria-de-arte-e-aluguel-que-expulsa-morador-antigo-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:25 -03 | expira 21:25 | EM13CHS403
RESERVADO | garrafa-de-agua-esvaziando-durante-o-treino-da-tarde-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:25 -03 | expira 21:25 | EM13CNT104
RESERVADO | geiser-el-tatio-vapor-altitude-atacama-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:25 -03 | expira 21:25 | EM13CHS206
RESERVADO | geladeira-de-vacinas-com-termometro-conferido-no-inicio-e-no-fim-do-turno-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:25 -03 | expira 21:25 | EM13CNT102
RESERVADO | geladeira-encostada-na-parede-sem-espaco-para-o-ar-circular-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:25 -03 | expira 21:25 | EM13CNT102
RESERVADO | geladeira-vazia-antes-da-virada-do-mes-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:25 -03 | expira 21:25 | EM13CHS606
RESERVADO | geleira-perito-moreno-desprendimento-lago-argentino-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:25 -03 | expira 21:25 | EM13CHS302
RESERVADO | gerente-bonificado-e-auxiliar-sem-plano-de-saude-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:25 -03 | expira 21:25 | EM13CHS401
RESERVADO | gleissolo-varzea-hidromorfico-cinzento-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:25 -03 | expira 21:25 | EM13CHS302
RESERVADO | governo-contestando-subsidio-agricola-na-organizacao-mundial-do-comercio-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:25 -03 | expira 21:25 | EM13CHS102
RESERVADO | gps-do-celular-guiando-o-entregador-pela-rua-nova-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:25 -03 | expira 21:25 | EM13CNT308
RESERVADO | granizo-supercelula-correntes-ascendentes-parana-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:25 -03 | expira 21:25 | EM13CHS206
RESERVADO | greve-de-professores-cobra-salario-e-turmas-menores-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:25 -03 | expira 21:25 | EM13CHS601
RESERVADO | grupo-escoteiro-acampamento-fogueira-tarefas-divididas-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:25 -03 | expira 21:25 | EM13CHS401
RESERVADO | grupo-patinacao-praca-domingo-adolescentes-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:25 -03 | expira 21:25 | EM13CHS401
RESERVADO | guarda-compartilhada-alterna-semanas-entre-duas-casas-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:25 -03 | expira 21:25 | EM13CHS401
RESERVADO | guerra-comercial-por-chips-entre-grandes-potencias-tecnologicas-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:25 -03 | expira 21:25 | EM13CHS102
RESERVADO | guia-local-conduzindo-visitantes-pelo-centro-historico-tombado-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:25 -03 | expira 21:25 | EM13CHS205
RESERVADO | herdeiro-assumindo-empresa-da-familia-sem-entrevista-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:25 -03 | expira 21:25 | EM13CHS401
RESERVADO | idosa-forro-centro-convivencia-danca-par-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:25 -03 | expira 21:25 | EM13CHS401
RESERVADO | idosos-organizam-conselho-contra-abandono-e-golpes-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:25 -03 | expira 21:25 | EM13CHS601
RESERVADO | igapo-floresta-inundada-rio-negro-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:25 -03 | expira 21:25 | EM13CHS302
RESERVADO | igrejas-e-terreiros-defendem-liberdade-religiosa-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:25 -03 | expira 21:25 | EM13CHS504
RESERVADO | imigrantes-haitianos-frigorifico-oeste-catarinense-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:25 -03 | expira 21:25 | EM13CHS401
RESERVADO | impeachment-debate-responsabilidade-do-governante-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:25 -03 | expira 21:25 | EM13CHS504
RESERVADO | impressao-digital-desbloqueando-o-celular-do-dono-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:25 -03 | expira 21:25 | EM13CNT308

RESERVADO | influenciador-vende-aposta-como-renda-garantida-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:36 -03 | expira 21:36 | EM13CHS502
RESERVADO | iniciativa-popular-reune-assinaturas-por-creches-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:36 -03 | expira 21:36 | EM13CHS601
RESERVADO | insulina-liberada-depois-do-almoco-com-arroz-e-feijao-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:36 -03 | expira 21:36 | EM13CNT202
RESERVADO | inversao-termica-nevoeiro-vale-paraiba-madrugada-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:36 -03 | expira 21:36 | EM13CHS206
RESERVADO | jangada-de-vela-saindo-para-pescar-antes-do-nascer-do-sol-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:36 -03 | expira 21:36 | EM13CHS401
RESERVADO | jejum-ramada-aluno-muculmano-educacao-fisica-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:36 -03 | expira 21:36 | EM13CHS401
RESERVADO | joaninhas-cacando-pulgoes-nas-folhas-da-horta-caseira-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:36 -03 | expira 21:36 | EM13CNT203
RESERVADO | joelho-ralado-cicatrizando-depois-da-queda-no-asfalto-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:36 -03 | expira 21:36 | EM13CNT202
RESERVADO | jogador-negro-imitacao-macaco-arquibancada-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:36 -03 | expira 21:36 | EM13CHS505
RESERVADO | jornal-local-fecha-redacao-apos-queda-de-anuncios-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:36 -03 | expira 21:36 | EM13CHS303
RESERVADO | jovem-aprendiz-recebendo-primeiro-holerite-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:36 -03 | expira 21:36 | EM13CHS402
RESERVADO | jovem-cuida-avo-doente-falta-treino-futebol-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:36 -03 | expira 21:36 | EM13CHS606
RESERVADO | jovem-indigena-medicina-universidade-aldeia-ferias-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:36 -03 | expira 21:36 | EM13CHS606
RESERVADO | jovem-interior-republica-capital-estudar-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:36 -03 | expira 21:36 | EM13CHS201
RESERVADO | jovem-rural-sucessao-leiteira-fica-sitio-pais-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:36 -03 | expira 21:36 | EM13CHS604
RESERVADO | judo-no-tatame-com-faixa-amarrada-e-reverencia-antes-da-luta-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:36 -03 | expira 21:36 | EM13CHS405
RESERVADO | justica-restaurativa-reune-vitima-e-ofensor-na-escola-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:36 -03 | expira 21:36 | EM13CHS503
RESERVADO | justificativa-de-ausencia-na-votacao-pelo-aplicativo-eleitoral-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:36 -03 | expira 21:36 | EM13CHS101
RESERVADO | laguna-patos-barreira-arenosa-rs-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:36 -03 | expira 21:36 | EM13CHS302
RESERVADO | lampada-de-led-substituindo-a-antiga-na-sala-de-casa-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:36 -03 | expira 21:36 | EM13CNT308
RESERVADO | lamparina-a-querosene-clareando-a-cozinha-em-casa-sem-luz-eletrica-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:36 -03 | expira 21:36 | EM13CHS104
RESERVADO | latossolo-vermelho-cerrado-profundo-acido-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:36 -03 | expira 21:36 | EM13CHS302
RESERVADO | lavagem-do-bonfim-com-baianas-subindo-colina-sagrada-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:36 -03 | expira 21:36 | EM13CHS101
RESERVADO | legenda-aberta-teatro-surdos-peca-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:36 -03 | expira 21:36 | EM13CHS505
RESERVADO | legenda-automatica-trocando-palavras-de-video-com-sotaque-regional-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:36 -03 | expira 21:36 | EM13LGG103
RESERVADO | lei-que-limita-altura-de-predio-perto-da-orla-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:36 -03 | expira 21:36 | EM13CHS603
RESERVADO | leque-aluvial-rio-taquari-pantanal-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:36 -03 | expira 21:36 | EM13CHS206
RESERVADO | licenca-maternidade-garantindo-emprego-e-salario-no-pos-parto-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:36 -03 | expira 21:36 | EM13CHS201
RESERVADO | licenciamento-do-carro-e-ipva-vencendo-no-comeco-do-ano-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:36 -03 | expira 21:36 | EM13CHS206
RESERVADO | linchamento-suspeito-video-grupo-bairro-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:36 -03 | expira 21:36 | EM13CHS503
RESERVADO | linha-de-metro-subterranea-passando-sob-o-rio-e-bairros-densos-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:36 -03 | expira 21:36 | EM13CHS206
RESERVADO | liquidificador-novo-que-nao-bate-exigindo-conserto-gratuito-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:36 -03 | expira 21:36 | EM13CHS103
RESERVADO | loess-amarelo-planicie-norte-china-erosao-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:36 -03 | expira 21:36 | EM13CHS302
RESERVADO | loja-que-obriga-comprar-capa-junto-com-celular-novo-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:36 -03 | expira 21:36 | EM13CHS502
RESERVADO | lojista-de-cidade-gemea-vendendo-para-vizinhos-do-outro-lado-da-rua-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:36 -03 | expira 21:36 | EM13CHS204
RESERVADO | lua-mudando-de-forma-no-ceu-ao-longo-do-mes-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:36 -03 | expira 21:36 | EM13CNT204
RESERVADO | mae-adolescente-volta-escola-bercario-anexo-eja-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:36 -03 | expira 21:36 | EM13CHS604
RESERVADO | mae-influenciadora-filho-propaganda-brinquedo-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:36 -03 | expira 21:36 | EM13CHS303
RESERVADO | manchas-urbanas-que-se-encostam-em-municipios-vizinhos-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:36 -03 | expira 21:36 | EM13CHS401
RESERVADO | manual-de-instrucoes-so-em-ingles-na-caixa-do-aparelho-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:36 -03 | expira 21:36 | EM13LGG103
RESERVADO | maos-lavadas-com-sabao-antes-do-almoco-na-escola-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:36 -03 | expira 21:36 | EM13CNT207
RESERVADO | mapa-celeste-de-papel-girando-para-encontrar-constelacoes-do-sul-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:36 -03 | expira 21:36 | EM13CHS106
RESERVADO | maquina-de-escrever-batendo-teclas-na-redacao-do-jornal-do-bairro-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:36 -03 | expira 21:36 | EM13LGG102
RESERVADO | mar-morros-mamelonar-vale-paraiba-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:36 -03 | expira 21:36 | EM13CHS206
RESERVADO | mar-morto-salinidade-extrema-depressao-jordao-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:36 -03 | expira 21:36 | EM13CHS206
RESERVADO | maracatu-de-baque-virado-com-tambores-graves-e-cortejo-real-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:36 -03 | expira 21:36 | EM13CHS204
RESERVADO | maracatu-nacao-recife-alfaias-ensaio-bairro-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:36 -03 | expira 21:36 | EM13CHS606
RESERVADO | mare-sizigia-lua-cheia-pescador-paraiba-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:36 -03 | expira 21:36 | EM13CHS302
RESERVADO | marmita-de-arroz-integral-e-frango-preparada-para-a-semana-toda-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:36 -03 | expira 21:36 | EM13CNT104
RESERVADO | marmita-fluvial-panela-rocha-cachoeira-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:36 -03 | expira 21:36 | EM13CHS206
RESERVADO | massa-de-pao-crescendo-coberta-com-pano-na-tigela-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:36 -03 | expira 21:36 | EM13CNT202
RESERVADO | mata-araucaria-pinhao-planalto-sulino-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:36 -03 | expira 21:36 | EM13CHS302
RESERVADO | mata-galeria-cerrado-rio-meia-ponte-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:36 -03 | expira 21:36 | EM13CHS301
RESERVADO | matricula-na-escola-publica-do-bairro-garantida-por-lei-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:36 -03 | expira 21:36 | EM13CHS201
RESERVADO | meandro-abandonado-lago-ferradura-paraguai-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:36 -03 | expira 21:36 | EM13CHS206
RESERVADO | mecanico-de-quintal-consertando-carro-sem-nota-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:36 -03 | expira 21:36 | EM13CHS402
RESERVADO | meninas-robotica-feira-ciencias-premio-professor-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:36 -03 | expira 21:36 | EM13CHS401
RESERVADO | mensagem-falsa-imitando-banco-para-roubar-acesso-a-conta-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:36 -03 | expira 21:36 | EM13CHS106
RESERVADO | mercado-publico-reformado-mantendo-boxes-de-comerciantes-antigos-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:36 -03 | expira 21:36 | EM13CHS205
RESERVADO | mesario-convocado-para-trabalhar-no-domingo-de-votacao-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:36 -03 | expira 21:36 | EM13CHS602
RESERVADO | mestre-de-obras-sem-diploma-comandando-equipe-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:49 -03 | expira 21:49 | EM13CHS402
RESERVADO | metropole-atraindo-pacientes-e-estudantes-de-cidades-vizinhas-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:49 -03 | expira 21:49 | EM13CHS103
RESERVADO | microexplosao-vento-descendente-campinas-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:49 -03 | expira 21:49 | EM13CHS206
RESERVADO | midia-comunitaria-transmite-reuniao-do-bairro-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:49 -03 | expira 21:49 | EM13CHS604
RESERVADO | migrante-paraense-acai-feira-saudade-sao-paulo-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:49 -03 | expira 21:49 | EM13CHS401
RESERVADO | migrantes-diante-de-muro-erguido-na-fronteira-entre-paises-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:49 -03 | expira 21:49 | EM13CHS103
RESERVADO | milicia-cobra-taxa-de-comerciantes-na-periferia-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:49 -03 | expira 21:49 | EM13CHS503
RESERVADO | moncao-verao-chuvas-kerala-costa-malabar-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:49 -03 | expira 21:49 | EM13CHS206
RESERVADO | montadora-de-bijuteria-recebendo-por-centena-montada-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:49 -03 | expira 21:49 | EM13CHS403
RESERVADO | montadora-reorganizando-pecas-apos-acordo-comercial-norte-americano-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:49 -03 | expira 21:49 | EM13CHS102
RESERVADO | monumento-na-praca-com-placa-gerando-debate-sobre-quem-merece-homenagem-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:49 -03 | expira 21:49 | EM13CHS603
RESERVADO | morador-alugando-quarto-para-turista-em-bairro-residencial-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:49 -03 | expira 21:49 | EM13CHS204
RESERVADO | moradores-apresentando-demandas-de-obras-em-reuniao-na-camara-municipal-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:49 -03 | expira 21:49 | EM13CHS101
RESERVADO | moradores-cruzando-rua-entre-enclaves-de-dois-paises-europeus-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:49 -03 | expira 21:49 | EM13CHS103
RESERVADO | morte-materna-evitavel-e-hospital-sem-uti-neonatal-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:49 -03 | expira 21:49 | EM13CHS605
RESERVADO | motoboy-com-mochila-nas-costas-esperando-chamada-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:49 -03 | expira 21:49 | EM13CHS403
RESERVADO | mototaxista-levando-passageiro-pela-ladeira-da-comunidade-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:49 -03 | expira 21:49 | EM13CHS204
RESERVADO | movimento-estudantil-defende-passe-livre-e-escola-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:49 -03 | expira 21:49 | EM13CHS604
RESERVADO | movimento-feminista-marcha-contra-feminicidio-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:49 -03 | expira 21:49 | EM13CHS503
RESERVADO | mulheres-pescadoras-colonia-registro-profissao-invisivel-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:49 -03 | expira 21:49 | EM13CHS401
RESERVADO | muro-alto-e-portaria-separando-condominio-da-rua-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:49 -03 | expira 21:49 | EM13CHS403
RESERVADO | museu-afro-exposicao-objetos-escravidao-visita-escolar-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:49 -03 | expira 21:49 | EM13CHS606
RESERVADO | museu-ferroviario-preservando-locomotiva-na-antiga-estacao-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:49 -03 | expira 21:49 | EM13CHS205
RESERVADO | mutirao-de-vacinacao-na-escola-com-ficha-assinada-pelos-responsaveis-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:49 -03 | expira 21:49 | EM13CHS401
RESERVADO | navio-de-cruzeiro-atracando-e-turistas-descendo-no-cais-historico-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:49 -03 | expira 21:49 | EM13CHS206
RESERVADO | navios-esperando-na-fila-do-canal-atingido-pela-seca-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:49 -03 | expira 21:49 | EM13CHS103
RESERVADO | negociadores-disputando-metas-climaticas-em-conferencia-global-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:49 -03 | expira 21:49 | EM13CHS103
RESERVADO | neossolo-quartzarenico-areia-branca-jalapao-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:49 -03 | expira 21:49 | EM13CHS302
RESERVADO | nepotismo-nomeia-parente-para-cargo-de-confianca-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:49 -03 | expira 21:49 | EM13CHS505
RESERVADO | neto-imigrantes-japoneses-taiko-liberdade-sao-paulo-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:49 -03 | expira 21:49 | EM13CHS401
RESERVADO | neve-sao-joaquim-planalto-catarinense-julho-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:49 -03 | expira 21:49 | EM13CHS206
RESERVADO | nome-de-rua-em-placa-homenageando-professora-antiga-do-bairro-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:49 -03 | expira 21:49 | EM13CHS602
RESERVADO | novo-morador-condominio-regras-reciclagem-sindico-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:49 -03 | expira 21:49 | EM13CHS401
RESERVADO | oasis-siwah-palmeiras-tamaras-deserto-libico-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:49 -03 | expira 21:49 | EM13CHS302
RESERVADO | oculos-novos-para-enxergar-letras-de-perto-no-livro-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:49 -03 | expira 21:49 | EM13CNT103
RESERVADO | oito-em-cada-dez-brasileiros-morando-em-area-urbana-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:49 -03 | expira 21:49 | EM13CHS202
RESERVADO | oleiro-moldando-pote-de-barro-no-torno-com-as-maos-molhadas-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:49 -03 | expira 21:49 | EM13LGG401
RESERVADO | oleo-pegando-fogo-na-frigideira-abafado-com-tampa-de-panela-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:49 -03 | expira 21:49 | EM13CHS206
RESERVADO | ondas-leste-chuva-inverno-recife-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:49 -03 | expira 21:49 | EM13CHS206
RESERVADO | ong-monitora-desmatamento-com-imagens-de-satelite-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:49 -03 | expira 21:49 | EM13CHS605
RESERVADO | onibus-lotado-as-quatro-da-manha-para-o-distrito-industrial-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:49 -03 | expira 21:49 | EM13CHS606
RESERVADO | operario-da-linha-montando-mesma-peca-o-dia-todo-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:49 -03 | expira 21:49 | EM13CHS403
RESERVADO | orcamento-participativo-escolhe-rua-para-asfaltar-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:49 -03 | expira 21:49 | EM13CHS604
RESERVADO | organossolo-turfa-brejo-alta-montanha-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:49 -03 | expira 21:49 | EM13CHS302
RESERVADO | origami-de-guindaste-dobrado-em-papel-colorido-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:49 -03 | expira 21:49 | EM13LGG604
RESERVADO | orquestra-jovens-favela-violino-ensaio-comunidade-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:49 -03 | expira 21:49 | EM13CHS401
RESERVADO | outorga-onerosa-predio-que-paga-para-subir-mais-andares-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:49 -03 | expira 21:49 | EM13CHS603
RESERVADO | ouvidoria-recebe-denuncia-de-atendimento-grosseiro-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:49 -03 | expira 21:49 | EM13CHS605
RESERVADO | pacote-de-salgadinho-no-lanche-da-tarde-todos-os-dias-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:49 -03 | expira 21:49 | EM13CNT104
RESERVADO | pai-licenca-paternidade-troca-fralda-madrugada-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:49 -03 | expira 21:49 | EM13CHS401
RESERVADO | pai-solo-fraldario-shopping-troca-bebe-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:49 -03 | expira 21:49 | EM13CHS505
RESERVADO | pais-exportando-minerio-e-importando-tecnologia-de-ponta-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:49 -03 | expira 21:49 | EM13CHS102
RESERVADO | paleoduna-arenito-botucatu-deserto-jurassico-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:49 -03 | expira 21:49 | EM13CHS206
RESERVADO | parque-industrial-com-fabricas-compartilhando-porto-e-ferrovia-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:49 -03 | expira 21:49 | EM13CHS206
RESERVADO | parque-linear-na-varzea-que-segura-a-agua-da-chuva-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:49 -03 | expira 21:49 | EM13CHS304
RESERVADO | parteiras-tradicionais-ribeirinhas-reconhecimento-sus-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:49 -03 | expira 21:49 | EM13CHS401
RESERVADO | passageira-ajustando-relogio-apos-voo-entre-fusos-horarios-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:49 -03 | expira 21:49 | EM13CHS104
RESERVADO | passageiro-aguardando-conexao-em-terminal-metropolitano-integrado-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 19:49 -03 | expira 21:49 | EM13CHS206
RESERVADO | passaporte-vencido-antes-de-viagem-escolar-internacional-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 19:49 -03 | expira 21:49 | EM13CHS601
RESERVADO | paywall-de-jornal-bloqueia-aluno-sem-assinatura-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 19:49 -03 | expira 21:49 | EM13CHS202
RESERVADO | placa-que-diz-evite-em-vez-de-proibido-no-jardim-no-enem | Português | andradepsageral@gmail.com | 2026-12-21 20:10 -03 | expira 22:10 | EM13LP06
RESERVADO | manchete-esportiva-resultado-antes-do-time-no-enem | Português | andradepsageral@gmail.com | 2026-12-21 20:10 -03 | expira 22:10 | EM13LP08
RESERVADO | poesia-de-protesto-censurada-entre-estudantes-no-enem | Literatura | andradepsageral@gmail.com | 2026-12-21 20:10 -03 | expira 22:10 | EM13LP48
RESERVADO | romance-reconta-conto-de-fadas-no-conjunto-no-enem | Literatura | andradepsageral@gmail.com | 2026-12-21 20:10 -03 | expira 22:10 | EM13LP50
BARRADO | fanzine-de-contos-curtos-dos-moradores-no-enem | tema semelhante a conto-curto-lido-em-voz-alta-e-silencio-da-turma-no-final-inesperado-no-enem (pre-teste oficial 2026-12-21 20:10) | andradepsageral@gmail.com
RESERVADO | roteador-no-corredor-e-sinal-fraco-no-quarto-dos-fundos-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 20:24 -03 | expira 22:24 | EM13CNT308
RESERVADO | rotulo-de-biscoito-recheado-com-acucar-escondido-em-varios-nomes-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 20:24 -03 | expira 22:24 | EM13CNT303
RESERVADO | roupas-de-marca-usadas-para-entrar-no-grupo-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 20:24 -03 | expira 22:24 | EM13CHS303
RESERVADO | safra-de-soja-impulsionando-superavit-da-balanca-comercial-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 20:24 -03 | expira 22:24 | EM13CHS102
RESERVADO | safra-que-traz-trabalhador-e-devolve-na-entressafra-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 20:24 -03 | expira 22:24 | EM13CHS202
RESERVADO | sala-ecumenica-hospital-publico-simbolos-varias-fes-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 20:24 -03 | expira 22:24 | EM13CHS501
RESERVADO | salao-de-beleza-de-garagem-atendendo-vizinhas-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 20:24 -03 | expira 22:24 | EM13CHS402
RESERVADO | salar-uyuni-crosta-salina-altiplano-boliviano-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 20:24 -03 | expira 22:24 | EM13CHS302
RESERVADO | sapateiro-consertando-sola-de-couro-na-oficina-da-rua-estreita-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 20:24 -03 | expira 22:24 | EM13CHS304
RESERVADO | satelites-disputando-espaco-nas-orbitas-mais-valiosas-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 20:24 -03 | expira 22:24 | EM13CHS103
RESERVADO | segunda-via-do-documento-de-identidade-apos-perder-a-carteira-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 20:24 -03 | expira 22:24 | EM13CHS201
RESERVADO | segundo-turno-municipal-decidido-por-poucos-votos-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 20:24 -03 | expira 22:24 | EM13CHS603
RESERVADO | seguro-desemprego-apos-demissao-sem-justa-causa-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 20:24 -03 | expira 22:24 | EM13CHS201
RESERVADO | semaforo-com-tempo-curto-para-idoso-atravessar-avenida-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 20:24 -03 | expira 22:24 | EM13CHS605
RESERVADO | senha-de-wifi-compartilhada-com-vizinhos-sobrecarregando-a-rede-de-casa-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 20:24 -03 | expira 22:24 | EM13LGG702
RESERVADO | separacao-dos-poderes-entre-prefeito-camara-e-juiz-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 20:24 -03 | expira 22:24 | EM13CHS603
RESERVADO | seresta-com-violao-cantando-serenata-embaixo-da-janela-a-noite-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 20:24 -03 | expira 22:24 | EM13LGG205
RESERVADO | siderurgica-pedindo-tarifa-contra-aco-importado-mais-barato-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 20:24 -03 | expira 22:24 | EM13CHS102
RESERVADO | sindicato-rural-fiscaliza-alojamento-de-safristas-da-colheita-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 20:24 -03 | expira 22:24 | EM13CHS402
RESERVADO | sindicato-rural-reune-documentos-para-aposentadoria-de-lavradores-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 20:24 -03 | expira 22:24 | EM13CHS402
RESERVADO | sinuca-no-boteco-com-vizinhos-conversando-entre-uma-jogada-e-outra-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 20:24 -03 | expira 22:24 | EM13CHS302
RESERVADO | skate-na-pista-do-parque-com-manobras-na-rampa-e-capacete-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 20:24 -03 | expira 22:24 | EM13CHS406
RESERVADO | sobrenome-arabe-loja-familia-memoria-avo-sirio-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 20:24 -03 | expira 22:24 | EM13CHS401
RESERVADO | soleira-rochosa-corredeira-rio-tocantins-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 20:24 -03 | expira 22:24 | EM13CHS302
RESERVADO | sotavento-borborema-agreste-seco-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 20:24 -03 | expira 22:24 | EM13CHS206
RESERVADO | standby-da-televisao-consumindo-energia-durante-a-noite-inteira-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 20:24 -03 | expira 22:24 | EM13CNT308
RESERVADO | suburbio-que-dorme-e-centro-que-emprega-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 20:24 -03 | expira 22:24 | EM13CHS202
RESERVADO | suco-de-caixinha-trocando-a-fruta-inteira-no-lanche-da-escola-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 20:24 -03 | expira 22:24 | EM13CHS303
RESERVADO | supermercado-trocando-marca-famosa-pela-propria-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 20:24 -03 | expira 22:24 | EM13CHS303
RESERVADO | surfe-ao-amanhecer-com-prancha-debaixo-do-braco-esperando-a-onda-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 20:24 -03 | expira 22:24 | EM13CHS501
RESERVADO | swell-ondulacao-longa-noronha-ressaca-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 20:24 -03 | expira 22:24 | EM13CHS302
RESERVADO | tabua-do-frango-cru-usada-depois-para-cortar-salada-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 20:24 -03 | expira 22:24 | EM13CNT306
RESERVADO | taiga-coniferas-siberianas-neve-longa-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 20:24 -03 | expira 22:24 | EM13CHS206
RESERVADO | tapete-de-serragem-colorida-desenhado-na-rua-para-a-procissao-passar-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 20:24 -03 | expira 22:24 | EM13LGG202
RESERVADO | tarifa-dinamica-sobe-preco-da-corrida-na-chuva-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 20:24 -03 | expira 22:24 | EM13CHS403
RESERVADO | telescopio-no-quintal-apontado-para-os-aneis-de-saturno-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 20:24 -03 | expira 22:24 | EM13CNT204
RESERVADO | telhado-verde-de-predio-reduzindo-o-calor-dos-andares-superiores-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 20:24 -03 | expira 22:24 | EM13CHS206
RESERVADO | tenis-de-mesa-com-saque-curto-quicando-duas-vezes-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 20:24 -03 | expira 22:24 | EM13LGG203
RESERVADO | tensao-no-estreito-estrategico-ameacando-preco-do-petroleo-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 20:24 -03 | expira 22:24 | EM13CHS103
RESERVADO | terraco-fluvial-cascalho-rio-sao-francisco-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 20:24 -03 | expira 22:24 | EM13CHS206
RESERVADO | teste-dna-ancestralidade-africana-resultado-familia-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 20:24 -03 | expira 22:24 | EM13CHS606
RESERVADO | testemunha-de-jeova-transfusao-debate-escola-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 20:24 -03 | expira 22:24 | EM13CHS501
RESERVADO | tilito-itarare-glaciacao-permiana-sp-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 20:24 -03 | expira 22:24 | EM13CHS206
RESERVADO | titulo-de-posse-chegando-a-familia-da-ocupacao-antiga-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 20:24 -03 | expira 22:24 | EM13CHS605
RESERVADO | titulo-eleitor-tirado-aos-dezessete-anos-na-escola-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 20:24 -03 | expira 22:24 | EM13CHS604
RESERVADO | tombolo-istmo-arenoso-ilha-costeira-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 20:24 -03 | expira 22:24 | EM13CHS302
RESERVADO | torre-de-luz-girando-sobre-pedras-orientando-embarcacoes-noturnas-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 20:24 -03 | expira 22:24 | EM13CHS506
RESERVADO | tosse-que-nao-passa-e-exame-de-escarro-no-posto-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 20:24 -03 | expira 22:24 | EM13CNT207
RESERVADO | trabalhador-informal-virando-mei-para-emitir-nota-fiscal-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 20:24 -03 | expira 22:24 | EM13CHS103
RESERVADO | trabalhador-terceirizado-sem-acesso-ao-refeitorio-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 20:24 -03 | expira 22:24 | EM13CHS403
RESERVADO | tradutor-automatico-errando-a-giria-da-conversa-de-viagem-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 20:24 -03 | expira 22:24 | EM13CNT106
RESERVADO | trafico-recruta-adolescente-sem-escola-nem-emprego-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 20:24 -03 | expira 22:24 | EM13CHS503
RESERVADO | trem-da-madrugada-ligando-moradia-e-emprego-em-outra-cidade-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 20:24 -03 | expira 22:24 | EM13CHS202
RESERVADO | trem-de-carga-cruzando-fronteira-com-graos-para-exportacao-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 20:24 -03 | expira 22:24 | EM13CHS102
RESERVADO | tribunal-do-juri-julga-crime-com-jurados-leigos-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 20:24 -03 | expira 22:24 | EM13CHS605
RESERVADO | troca-de-bateria-do-celular-em-vez-de-comprar-aparelho-novo-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 20:24 -03 | expira 22:24 | EM13CHS106
RESERVADO | turbina-eolica-girando-no-litoral-ventoso-do-nordeste-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 20:24 -03 | expira 22:24 | EM13CNT310
RESERVADO | turista-lendo-simbolos-da-legenda-em-mapa-de-parque-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 20:24 -03 | expira 22:24 | EM13CHS104
RESERVADO | uniforme-escolar-calca-saia-escolha-alunas-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 20:24 -03 | expira 22:24 | EM13CHS505
RESERVADO | universidade-publica-atraindo-estudantes-de-toda-a-microrregiao-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 20:24 -03 | expira 22:24 | EM13CHS206

RESERVADO | vacina-contra-hpv-oferecida-aos-adolescentes-do-bairro-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 20:38 -03 | expira 22:38 | EM13CNT104
RESERVADO | vaga-de-estacionamento-virando-mesa-de-cafe-na-rua-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 20:38 -03 | expira 22:38 | EM13CHS603
RESERVADO | vaga-reservada-para-idoso-com-credencial-no-parabrisa-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 20:38 -03 | expira 22:38 | EM13CHS201
RESERVADO | vaquinha-online-remedio-crianca-redes-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 20:38 -03 | expira 22:38 | EM13CHS202
RESERVADO | vaso-de-planta-com-agua-parada-na-varanda-ensolarada-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 20:38 -03 | expira 22:38 | EM13CNT207
RESERVADO | vazamento-na-rede-perdendo-metade-da-agua-tratada-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 20:38 -03 | expira 22:38 | EM13CHS304
RESERVADO | velocidade-reduzida-perto-da-escola-na-hora-da-saida-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 20:38 -03 | expira 22:38 | EM13CHS206
RESERVADO | vendedor-de-marketplace-paga-para-aparecer-na-busca-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 20:38 -03 | expira 22:38 | EM13CHS403
RESERVADO | venus-brilhando-no-ceu-do-entardecer-antes-das-outras-estrelas-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 20:38 -03 | expira 22:38 | EM13CNT204
RESERVADO | veranico-janeiro-soja-cerrado-goiano-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 20:38 -03 | expira 22:38 | EM13CHS206
RESERVADO | vertissolo-massape-rachaduras-reconcavo-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 20:38 -03 | expira 22:38 | EM13CHS302
RESERVADO | vestiario-futebol-amador-homem-chora-lesao-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 20:38 -03 | expira 22:38 | EM13CHS401
RESERVADO | veto-de-potencia-travando-resolucao-do-conselho-de-seguranca-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 20:38 -03 | expira 22:38 | EM13CHS103
RESERVADO | viola-caipira-acompanhando-moda-de-viola-em-roda-de-amigos-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 20:38 -03 | expira 22:38 | EM13LGG605
RESERVADO | violencia-policial-filmada-por-morador-com-celular-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 20:38 -03 | expira 22:38 | EM13CHS503
RESERVADO | vocoroca-ravina-erosao-acelerada-goias-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 20:38 -03 | expira 22:38 | EM13CHS302
RESERVADO | xilogravura-impressa-de-matriz-de-madeira-entintada-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 20:38 -03 | expira 22:38 | EM13LGG602
RESERVADO | zcas-corredor-umidade-janeiro-sudeste-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 20:38 -03 | expira 22:38 | EM13CHS206
RESERVADO | zona-afotica-oceano-profundo-sem-luz-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 20:38 -03 | expira 22:38 | EM13CHS302
RESERVADO | zona-reservada-para-moradia-de-familia-pobre-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 20:38 -03 | expira 22:38 | EM13CHS603

RESERVADO | abaporu-tarsila-1928-antropofagia-oswald-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 20:47 -03 | expira 22:47 | EM13LGG201
RESERVADO | acampamento-familias-campo-assentamento-latifundio-improdutivo-luta-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 20:47 -03 | expira 22:47 | EM13CHS402
RESERVADO | acampamento-lonas-pretas-rodovia-espera-desapropriacao-fazenda-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 20:47 -03 | expira 22:47 | EM13CHS204
RESERVADO | acao-civil-publica-ministerio-publico-defesa-interesses-coletivos-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 20:47 -03 | expira 22:47 | EM13CHS502
RESERVADO | acidificacao-oceanica-dioxido-carbono-dissolvido-conchas-frageis-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 20:47 -03 | expira 22:47 | EM13CHS304
RESERVADO | acordo-entre-mercosul-e-europa-travado-no-capitulo-ambiental-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 20:47 -03 | expira 22:47 | EM13CHS403
RESERVADO | adolescente-trabalhando-de-entregador-para-ajudar-na-renda-de-casa-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 20:47 -03 | expira 22:47 | EM13CHS402
RESERVADO | adolescente-vende-balas-semaforo-falta-aula-segunda-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 20:47 -03 | expira 22:47 | EM13CHS606
RESERVADO | afastamento-agressor-lar-violencia-domestica-urgencia-juizado-mulher-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 20:47 -03 | expira 22:47 | EM13CHS501
RESERVADO | afericao-de-pressao-apos-subir-escada-correndo-no-posto-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 20:47 -03 | expira 22:47 | EM13CNT301
RESERVADO | agricultora-familiar-notas-produtor-aposentadoria-rural-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 20:47 -03 | expira 22:47 | EM13CHS402
RESERVADO | agua-com-cheiro-de-cloro-depois-da-manutencao-da-rede-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 20:47 -03 | expira 22:47 | EM13CNT203
RESERVADO | ainda-estou-aqui-eunice-paiva-oscar-filme-internacional-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 20:47 -03 | expira 22:47 | EM13LGG301
RESERVADO | alimentacao-alunos-rede-publica-compra-produtores-locais-pnae-cardapio-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 20:47 -03 | expira 22:47 | EM13CHS503
RESERVADO | alongamento-antes-da-corrida-e-dor-na-panturrilha-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 20:47 -03 | expira 22:47 | EM13CNT202
RESERVADO | aluguel-reajustado-por-indice-que-o-inquilino-nao-conhece-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 20:47 -03 | expira 22:47 | EM13CHS301
RESERVADO | aluno-cursinho-intercambio-colega-trabalha-tarde-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 20:47 -03 | expira 22:47 | EM13CHS401
RESERVADO | antivirus-vencido-no-computador-usado-para-o-banco-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 20:47 -03 | expira 22:47 | EM13CNT207
RESERVADO | anuncio-de-celular-por-metade-do-preco-em-rede-social-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 20:47 -03 | expira 22:47 | EM13CHS301
RESERVADO | anuncio-de-imovel-disfarcando-recusa-a-inquilino-negro-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 20:47 -03 | expira 22:47 | EM13CHS606
RESERVADO | aplicativo-de-banco-pedindo-foto-do-rosto-para-entrar-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 20:47 -03 | expira 22:47 | EM13CNT207
RESERVADO | aplicativo-de-corrida-com-preco-dinamico-na-chuva-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 20:47 -03 | expira 22:47 | EM13CHS301
RESERVADO | aplicativo-de-video-recomendando-conteudo-de-odio-a-adolescente-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 20:47 -03 | expira 22:47 | EM13CHS202
RESERVADO | ar-condicionado-ligado-com-janela-aberta-no-escritorio-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 20:47 -03 | expira 22:47 | EM13CNT106
RESERVADO | arenizacao-alegrete-areais-pampa-vento-removendo-cobertura-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 20:47 -03 | expira 22:47 | EM13CHS304
RESERVADO | argila-olaria-tijolo-ceramica-vermelha-varzea-goiana-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 20:47 -03 | expira 22:47 | EM13CHS302
RESERVADO | aridez-atacamenha-subsidencia-anticiclonica-ar-sequissimo-pacifico-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 20:47 -03 | expira 22:47 | EM13CHS206
RESERVADO | arquipelago-atlantico-brasileiro-vulcanismo-intraplaca-morro-pico-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 20:47 -03 | expira 22:47 | EM13CHS206
RESERVADO | arrendamento-pastagem-antiga-soja-renda-dono-aposentado-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 20:47 -03 | expira 22:47 | EM13CHS204
RESERVADO | arroz-irrigado-sulcos-varzea-bombeamento-rio-jacui-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 20:47 -03 | expira 22:47 | EM13CHS302
RESERVADO | arroz-requentado-varias-vezes-na-panela-eletrica-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 20:47 -03 | expira 22:47 | EM13CNT104
RESERVADO | artesas-comercio-justo-preco-combinado-sem-atravessador-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 20:47 -03 | expira 22:47 | EM13CHS401
RESERVADO | assembleia-jovens-centro-cultural-define-oficinas-gratuitas-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 20:47 -03 | expira 22:47 | EM13CHS502
RESERVADO | assistente-de-ia-inventando-fonte-de-trabalho-escolar-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 20:47 -03 | expira 22:47 | EM13LGG701
RESERVADO | assoreamento-rio-doce-sedimentos-acumulando-leito-fluvial-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 20:47 -03 | expira 22:47 | EM13CHS304
RESERVADO | atleta-feminina-com-salario-menor-que-colega-da-mesma-modalidade-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 20:47 -03 | expira 22:47 | EM13CHS402
RESERVADO | atol-pacifico-anel-coral-lagoa-central-rasa-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 20:47 -03 | expira 22:47 | EM13CHS206
RESERVADO | atualizacao-do-celular-adiada-por-meses-seguidos-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 20:47 -03 | expira 22:47 | EM13CNT207
RESERVADO | audiencia-custodia-preso-flagrante-juiz-prazo-legalidade-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 20:47 -03 | expira 22:47 | EM13CHS501
RESERVADO | baba-dorme-emprego-quarto-fundos-jornada-sem-fim-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 20:47 -03 | expira 22:47 | EM13CHS402
RESERVADO | bacurau-povoado-sertao-premio-do-juri-cannes-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 20:47 -03 | expira 22:47 | EM13LGG301
RESERVADO | bagaco-cana-cogeneracao-vapor-eletricidade-usina-paulista-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 20:47 -03 | expira 22:47 | EM13CHS302
RESERVADO | bairro-com-nome-de-santo-e-ruas-rebatizadas-por-vereadores-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 20:47 -03 | expira 22:47 | EM13CHS501
RESERVADO | bancarios-negociam-ajuda-custo-home-office-assembleia-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 20:47 -03 | expira 22:47 | EM13CHS403
RESERVADO | bandeira-nacional-27-estrelas-ordem-e-progresso-cores-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 20:47 -03 | expira 22:47 | EM13CHS101
RESERVADO | bandeira-palestina-icada-como-observadora-na-assembleia-da-onu-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 20:47 -03 | expira 22:47 | EM13CHS504
RESERVADO | banheiro-da-escola-com-descarga-quebrada-e-fila-no-intervalo-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 20:47 -03 | expira 22:47 | EM13CNT203
RESERVADO | barra-graduada-medindo-rodovia-num-mapa-impresso-de-viagem-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 20:47 -03 | expira 22:47 | EM13CHS103
RESERVADO | barreiras-arquitetonicas-comunicacionais-participacao-plena-deficiencia-autonomia-acesso-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 20:47 -03 | expira 22:47 | EM13CHS402
RESERVADO | bauxita-trombetas-intemperismo-tropical-concentrando-aluminio-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 20:47 -03 | expira 22:47 | EM13CHS304
RESERVADO | bicicleta-compartilhada-estacao-perto-terminal-rodoviario-urbano-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 20:47 -03 | expira 22:47 | EM13CHS303
RESERVADO | bikila-maratona-descalco-roma-1960-etiopia-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 20:47 -03 | expira 22:47 | EM13CHS401
RESERVADO | biometria-facial-vias-urbanas-vigilancia-estatal-falsos-positivos-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 20:47 -03 | expira 22:47 | EM13CHS505
RESERVADO | bloco-de-carnaval-de-bairro-ensaiando-com-criancas-e-idosos-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 20:47 -03 | expira 22:47 | EM13CHS103
RESERVADO | bloco-transpacifico-seguindo-adiante-sem-washington-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 20:47 -03 | expira 22:47 | EM13CHS403
RESERVADO | bolivia-sem-mar-negociando-saida-pelos-portos-do-pacifico-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 20:47 -03 | expira 22:47 | EM13CHS102
RESERVADO | bolt-recorde-100-metros-958-berlim-velocidade-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 20:47 -03 | expira 22:47 | EM13CHS401
RESERVADO | bonus-demografico-janela-populacao-idade-ativa-maioria-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 20:47 -03 | expira 22:47 | EM13CHS302
RESERVADO | brecho-de-bairro-vendendo-roupa-usada-como-estilo-e-economia-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 20:47 -03 | expira 22:47 | EM13CHS303
RESERVADO | brinco-identificacao-boi-rastreado-frigorifico-exportador-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 20:47 -03 | expira 22:47 | EM13CHS302
RESERVADO | cabelo-crespo-liberado-em-escola-que-exigia-cabelo-preso-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 20:59 -03 | expira 22:59 | EM13CHS401
RESERVADO | cabinda-separada-de-angola-por-uma-faixa-de-outro-pais-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 20:59 -03 | expira 22:59 | EM13CHS102
RESERVADO | cafe-forte-a-noite-e-coracao-acelerado-do-estudante-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 20:59 -03 | expira 22:59 | EM13CNT104
RESERVADO | caixa-de-gordura-da-lanchonete-entupindo-a-calcada-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 20:59 -03 | expira 22:59 | EM13CNT203
RESERVADO | caixa-de-pizza-engordurada-na-coleta-seletiva-do-predio-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 20:59 -03 | expira 22:59 | EM13CNT309
RESERVADO | camarao-viveiro-agua-salgada-litoral-cearense-efluente-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 20:59 -03 | expira 22:59 | EM13CHS302
RESERVADO | caminhoneiro-africano-cruzando-fronteiras-com-um-so-documento-comercial-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 20:59 -03 | expira 22:59 | EM13CHS403
RESERVADO | campanha-contra-sarampo-na-creche-com-autorizacao-dos-responsaveis-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 20:59 -03 | expira 22:59 | EM13CNT104
RESERVADO | carnauba-po-cera-folha-seca-piaui-extrativismo-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 20:59 -03 | expira 22:59 | EM13CHS302
RESERVADO | carnaval-data-movel-quaresma-terca-feira-gorda-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 20:59 -03 | expira 22:59 | EM13CHS101
RESERVADO | carro-proprio-comparado-so-pelo-preco-do-combustivel-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 20:59 -03 | expira 22:59 | EM13CNT207
RESERVADO | carteira-de-imunizacao-fotografada-no-celular-da-mae-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 20:59 -03 | expira 22:59 | EM13CNT303
RESERVADO | carteira-de-trabalho-digital-consultada-no-celular-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 20:59 -03 | expira 22:59 | EM13CHS301
RESERVADO | cartola-mangueira-verde-e-rosa-samba-poesia-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 20:59 -03 | expira 22:59 | EM13LGG201
RESERVADO | carvao-mina-subsolo-criciuma-drenagem-acida-rios-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 20:59 -03 | expira 22:59 | EM13CHS302
RESERVADO | casal-reparte-tarefas-lar-cuidado-filhos-tempo-livre-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 20:59 -03 | expira 22:59 | EM13CHS402
RESERVADO | casas-populares-entregues-depois-anel-rodoviario-sem-escola-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 20:59 -03 | expira 22:59 | EM13CHS402
RESERVADO | cascalho-retirado-cava-seca-estrada-vicinal-cerrado-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 20:59 -03 | expira 22:59 | EM13CHS302
RESERVADO | cassiterita-estanho-garimpo-antigo-rondonia-rejeito-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 20:59 -03 | expira 22:59 | EM13CHS302
RESERVADO | castanha-para-coletada-safra-floresta-rio-trombetas-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 20:59 -03 | expira 22:59 | EM13CHS302
RESERVADO | catedral-brasilia-vitrais-colunas-niemeyer-unesco-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 20:59 -03 | expira 22:59 | EM13CHS101
RESERVADO | caverna-ubajara-espeleotemas-calcario-serra-ibiapaba-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 20:59 -03 | expira 22:59 | EM13CHS206
RESERVADO | celular-antigo-vendido-sem-apagar-as-contas-pessoais-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 20:59 -03 | expira 22:59 | EM13CNT207
RESERVADO | censo-cor-raca-autodeclaracao-familia-parda-negra-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 20:59 -03 | expira 22:59 | EM13CHS606
RESERVADO | central-do-brasil-carta-dora-josue-urso-de-ouro-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 20:59 -03 | expira 22:59 | EM13LGG301
RESERVADO | central-sindical-marcha-valorizacao-salario-minimo-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 20:59 -03 | expira 22:59 | EM13CHS401
RESERVADO | centro-de-dados-irlandes-consumindo-energia-de-uma-cidade-inteira-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 20:59 -03 | expira 22:59 | EM13CHS302
RESERVADO | centro-degradado-lojas-fechadas-calcadas-vazias-noite-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 20:59 -03 | expira 22:59 | EM13CHS301
RESERVADO | cerca-nova-mata-publica-registro-falso-fronteira-amazonica-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 20:59 -03 | expira 22:59 | EM13CHS204
RESERVADO | certidao-de-nascimento-pedida-para-matricula-escolar-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 20:59 -03 | expira 22:59 | EM13CHS301
RESERVADO | chernossolo-campanha-gaucha-superficie-escura-materia-organica-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 20:59 -03 | expira 22:59 | EM13CHS206
RESERVADO | cidade-de-deus-buscape-ze-pequeno-favela-anos-70-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 20:59 -03 | expira 22:59 | EM13LGG301
RESERVADO | cidade-global-bolsa-valores-sedes-multinacionais-estrangeiras-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 20:59 -03 | expira 22:59 | EM13CHS301
RESERVADO | cinco-pessoas-unico-comodo-banheiro-dividido-centro-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 20:59 -03 | expira 22:59 | EM13CHS606
RESERVADO | cinema-novo-glauber-rocha-deus-e-o-diabo-sertao-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 20:59 -03 | expira 22:59 | EM13LGG301
RESERVADO | circo-social-criancas-periferia-malabares-equilibrio-praca-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 20:59 -03 | expira 22:59 | EM13CHS502
RESERVADO | clube-da-esquina-milton-nascimento-lo-borges-1972-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 20:59 -03 | expira 22:59 | EM13LGG201
RESERVADO | cobrador-onibus-catraca-eletronica-perde-posto-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 20:59 -03 | expira 22:59 | EM13CHS403
RESERVADO | cobranca-duplicada-no-extrato-do-cartao-da-familia-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 20:59 -03 | expira 22:59 | EM13CHS301
RESERVADO | cobre-salobo-concentrado-flotacao-floresta-paraense-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 20:59 -03 | expira 22:59 | EM13CHS302
RESERVADO | coleta-de-agua-do-ar-condicionado-para-lavar-a-garagem-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 20:59 -03 | expira 22:59 | EM13CNT309
RESERVADO | coletivo-de-mulheres-montando-biblioteca-com-autoras-negras-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 20:59 -03 | expira 22:59 | EM13CHS103
RESERVADO | colirio-compartilhado-entre-irmaos-com-olho-vermelho-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 20:59 -03 | expira 22:59 | EM13CNT104
RESERVADO | comentarios-de-odio-contra-jornalista-apos-reportagem-sobre-corrupcao-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 20:59 -03 | expira 22:59 | EM13CHS502
RESERVADO | comerciarios-convencao-folga-domingo-piso-salarial-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 20:59 -03 | expira 22:59 | EM13CHS401
RESERVADO | comida-comprada-em-grande-quantidade-para-a-semana-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 20:59 -03 | expira 22:59 | EM13CNT207
RESERVADO | comissao-fabrica-ritmo-esteira-denuncia-gerencia-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 20:59 -03 | expira 22:59 | EM13CHS401
RESERVADO | comissao-parlamentar-inquerito-poderes-investigacao-depoimento-documentos-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 20:59 -03 | expira 22:59 | EM13CHS604
RESERVADO | compra-de-segunda-mao-conferida-antes-do-pagamento-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 20:59 -03 | expira 22:59 | EM13CHS301
RESERVADO | compra-parcelada-olhando-so-o-valor-da-parcela-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 20:59 -03 | expira 22:59 | EM13CHS301
RESERVADO | concursado-estabilidade-crise-familia-segura-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 20:59 -03 | expira 22:59 | EM13CHS401
RESERVADO | cone-de-papel-sobre-o-globo-desenhando-paralelos-curvos-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 20:59 -03 | expira 22:59 | EM13CHS103
RESERVADO | conferencia-municipal-saude-delegados-propostas-participacao-popular-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 20:59 -03 | expira 22:59 | EM13CHS601
RESERVADO | congestionamento-horario-pico-avenida-radial-metropole-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 20:59 -03 | expira 22:59 | EM13CHS303
RESERVADO | conselho-escolar-deliberativo-comunidade-decisoes-gestao-democratica-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 20:59 -03 | expira 22:59 | EM13CHS601
RESERVADO | conselho-tutelar-crianca-adolescente-direitos-ameacados-atendimento-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 20:59 -03 | expira 22:59 | EM13CHS501
RESERVADO | conserto-do-sapato-comparado-com-a-compra-de-um-novo-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 20:59 -03 | expira 22:59 | EM13CNT207
RESERVADO | consorcio-apresentado-como-se-fosse-financiamento-imediato-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 20:59 -03 | expira 22:59 | EM13CHS301
RESERVADO | consorcio-intermunicipal-transporte-metropolitano-prefeituras-vizinhas-cooperacao-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 20:59 -03 | expira 22:59 | EM13CHS504
RESERVADO | consulta-previa-povos-indigenas-convencao-169-oit-obras-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 20:59 -03 | expira 22:59 | EM13CHS605
RESERVADO | conta-de-agua-subindo-sem-mudanca-de-habito-em-casa-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 21:13 -03 | expira 23:13 | EM13CNT207
RESERVADO | conta-de-luz-com-leitura-estimada-muito-acima-do-uso-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 21:13 -03 | expira 23:13 | EM13CNT207
RESERVADO | contagem-oficial-moradores-domicilios-planejar-escolas-postos-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:13 -03 | expira 23:13 | EM13CHS104
RESERVADO | continentalidade-brasilia-noites-frias-inverno-seco-altitude-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:13 -03 | expira 23:13 | EM13CHS206
RESERVADO | contrato-de-aluguel-assinado-sem-vistoria-do-imovel-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 21:13 -03 | expira 23:13 | EM13CHS301
RESERVADO | convergencia-alisios-atlantico-equatorial-chuvas-costa-amapaense-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:13 -03 | expira 23:13 | EM13CHS206
RESERVADO | cooperados-prensa-enfardadeira-venda-direta-industria-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:13 -03 | expira 23:13 | EM13CHS402
RESERVADO | cooperativa-credito-agricultores-juros-menores-emprestimo-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:13 -03 | expira 23:13 | EM13CHS402
RESERVADO | copa-1970-tricampeonato-mexico-taca-jules-rimet-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 21:13 -03 | expira 23:13 | EM13CHS401
RESERVADO | cordao-litoraneo-fechando-lagoa-costeira-arenosa-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:13 -03 | expira 23:13 | EM13CHS206
RESERVADO | corredor-exclusivo-onibus-faixa-velocidade-media-maior-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:13 -03 | expira 23:13 | EM13CHS303
RESERVADO | corredores-austrais-escoando-cobre-ate-o-indico-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:13 -03 | expira 23:13 | EM13CHS403
RESERVADO | cortador-cana-pagamento-producao-tonelada-colhida-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:13 -03 | expira 23:13 | EM13CHS402
RESERVADO | corte-de-producao-de-petroleo-decidido-por-cartel-de-exportadores-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:13 -03 | expira 23:13 | EM13CHS404
RESERVADO | cortico-centro-historico-familias-dividindo-banheiro-coletivo-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:13 -03 | expira 23:13 | EM13CHS402
RESERVADO | cortina-clara-na-janela-voltada-para-o-sol-da-tarde-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 21:13 -03 | expira 23:13 | EM13CNT102
RESERVADO | costureiras-cooperativa-uniforme-escolar-rateio-sobras-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:13 -03 | expira 23:13 | EM13CHS402
RESERVADO | cotas-raciais-universidade-publica-debate-na-sala-de-aula-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:13 -03 | expira 23:13 | EM13CHS606
RESERVADO | credito-popular-circulacao-local-feira-periferia-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:13 -03 | expira 23:13 | EM13CHS401
RESERVADO | crescimento-vegetativo-nascimentos-menos-obitos-ano-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:13 -03 | expira 23:13 | EM13CHS302
RESERVADO | crianca-com-febre-leve-depois-da-imunizacao-no-posto-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 21:13 -03 | expira 23:13 | EM13CNT104
RESERVADO | crianca-conversando-com-desconhecido-em-jogo-on-line-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 21:13 -03 | expira 23:13 | EM13LGG701
RESERVADO | cuidadora-idoso-plantao-doze-por-trinta-seis-familia-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:13 -03 | expira 23:13 | EM13CHS402
RESERVADO | culinaria-de-terreiro-servida-como-comida-exotica-em-feira-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:13 -03 | expira 23:13 | EM13CHS401
RESERVADO | cupuacu-polpa-beneficiada-cooperativa-agroflorestal-rondonia-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:13 -03 | expira 23:13 | EM13CHS302
RESERVADO | cupula-das-maiores-economias-discutindo-divida-e-clima-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:13 -03 | expira 23:13 | EM13CHS603
RESERVADO | cupula-em-jacarta-reunindo-dez-paises-do-sudeste-asiatico-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:13 -03 | expira 23:13 | EM13CHS603
RESERVADO | danca-gaucha-ctg-tradicao-inventada-identidade-regional-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:13 -03 | expira 23:13 | EM13CHS103
RESERVADO | daniel-dias-natacao-paralimpica-medalhas-classificacao-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 21:13 -03 | expira 23:13 | EM13CHS401
RESERVADO | delegacia-da-mulher-atendimento-humanizado-vitimas-violencia-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:13 -03 | expira 23:13 | EM13CHS502
RESERVADO | delta-parnaiba-lagoas-interdunares-manguezais-costeiros-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:13 -03 | expira 23:13 | EM13CHS206
RESERVADO | densidade-demografica-habitantes-divididos-area-territorio-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:13 -03 | expira 23:13 | EM13CHS104
RESERVADO | deserto-namibe-nevoeiro-costeiro-corrente-benguela-fria-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:13 -03 | expira 23:13 | EM13CHS206
RESERVADO | deslizamento-encosta-petropolitana-saturacao-apos-temporal-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:13 -03 | expira 23:13 | EM13CHS304
RESERVADO | dirigente-sindical-estabilidade-ameaca-demissao-retaliacao-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:13 -03 | expira 23:13 | EM13CHS401
RESERVADO | divorcio-consensual-cartorio-escritura-sem-filhos-menores-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:13 -03 | expira 23:13 | EM13CHS402
RESERVADO | documento-de-identidade-vencido-na-vespera-da-viagem-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 21:13 -03 | expira 23:13 | EM13CHS301
RESERVADO | documento-identidade-escola-construcao-coletiva-comunidade-docentes-familias-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:13 -03 | expira 23:13 | EM13CHS503
RESERVADO | dor-nas-costas-de-quem-trabalha-sentado-o-dia-inteiro-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 21:13 -03 | expira 23:13 | EM13CNT202
RESERVADO | dorsal-mesoatlantica-islandia-expansao-fundo-oceanico-lento-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:13 -03 | expira 23:13 | EM13CHS206
RESERVADO | dose-adicional-lembrada-pelo-agente-comunitario-na-visita-domiciliar-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 21:13 -03 | expira 23:13 | EM13CNT104
RESERVADO | doze-profetas-congonhas-pedra-sabao-aleijadinho-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 21:13 -03 | expira 23:13 | EM13LGG201
RESERVADO | drenagem-dendritica-xingu-ramificacao-arborescente-irregular-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:13 -03 | expira 23:13 | EM13CHS206
RESERVADO | drone-pulverizando-faixas-estreitas-deriva-vento-lavoura-mato-grosso-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:13 -03 | expira 23:13 | EM13CHS302
RESERVADO | e-mail-de-cobranca-com-boleto-de-empresa-desconhecida-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 21:13 -03 | expira 23:13 | EM13CHS301
RESERVADO | eleitor-analfabeto-acompanhante-cabine-voto-facultativo-ajuda-mesario-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:13 -03 | expira 23:13 | EM13CHS601
RESERVADO | eletrodomestico-quebrado-levado-ao-ecoponto-do-municipio-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 21:13 -03 | expira 23:13 | EM13CNT309
RESERVADO | eletrodomestico-trocado-por-modelo-com-selo-de-eficiencia-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 21:13 -03 | expira 23:13 | EM13CNT207
RESERVADO | elis-regina-arrastao-festival-1965-voz-mpb-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 21:13 -03 | expira 23:13 | EM13LGG201
RESERVADO | emblema-das-nacoes-unidas-visto-de-cima-do-polo-norte-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:13 -03 | expira 23:13 | EM13CHS103
RESERVADO | emenda-constituicao-quorum-tres-quintos-dois-turnos-casas-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:13 -03 | expira 23:13 | EM13CHS604
RESERVADO | emprestimo-consignado-oferecido-por-telefone-ao-aposentado-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 21:13 -03 | expira 23:13 | EM13CHS301
RESERVADO | enchente-blumenau-vale-itajai-rio-transbordando-bairros-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:13 -03 | expira 23:13 | EM13CHS304
RESERVADO | enclave-residencial-vigiado-separado-bairro-vizinho-sem-saneamento-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:13 -03 | expira 23:13 | EM13CHS402
RESERVADO | entrevista-de-emprego-perguntando-se-mulher-pretende-engravidar-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:13 -03 | expira 23:13 | EM13CHS402
RESERVADO | envelhecimento-populacional-previdencia-saude-cuidadores-idosos-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:13 -03 | expira 23:13 | EM13CHS302
RESERVADO | erosao-laminar-lavoura-descoberta-chuva-removendo-superficie-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:13 -03 | expira 23:13 | EM13CHS304
RESERVADO | escola-tempo-integral-jornada-ampliada-atividades-complementares-turno-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:13 -03 | expira 23:13 | EM13CHS503
RESERVADO | esgoto-retornando-pelo-ralo-quando-a-rua-alaga-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 21:13 -03 | expira 23:13 | EM13CNT203
RESERVADO | esmeralda-campos-verdes-garimpeiros-xisto-goias-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:13 -03 | expira 23:13 | EM13CHS302
RESERVADO | estagiario-sem-bolsa-tarefa-funcionario-efetivo-escritorio-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:30 -03 | expira 23:30 | EM13CHS402
RESERVADO | estuario-baia-todos-santos-agua-salobra-mareal-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:30 -03 | expira 23:30 | EM13CHS206
RESERVADO | estudante-que-muda-de-cidade-e-estranha-girias-da-nova-turma-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:30 -03 | expira 23:30 | EM13CHS401
RESERVADO | estufa-tomate-serra-gaucha-protecao-granizo-frio-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:30 -03 | expira 23:30 | EM13CHS302
RESERVADO | executivos-decidindo-negocios-globais-em-torres-de-sao-paulo-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:30 -03 | expira 23:30 | EM13CHS404
RESERVADO | expectativa-vida-nascer-subindo-decadas-seguidas-brasil-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:30 -03 | expira 23:30 | EM13CHS302
RESERVADO | fabrica-de-tenis-no-vietna-costurando-para-marca-americana-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:30 -03 | expira 23:30 | EM13CHS404
RESERVADO | faca-do-peixe-cru-cortando-limao-para-a-bebida-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 21:30 -03 | expira 23:30 | EM13CNT104
RESERVADO | familia-classe-media-escola-particular-plano-saude-apertado-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:30 -03 | expira 23:30 | EM13CHS401
RESERVADO | familia-fugindo-bombardeios-pedindo-protecao-outro-pais-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:30 -03 | expira 23:30 | EM13CHS205
RESERVADO | familias-deixando-roca-atras-salario-fabrica-cidade-grande-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:30 -03 | expira 23:30 | EM13CHS302
RESERVADO | familias-moradia-precaria-cozinha-comunitaria-edificio-abandonado-centro-urbano-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:30 -03 | expira 23:30 | EM13CHS402
RESERVADO | familias-plantam-verduras-cestas-semanais-bairro-vizinho-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:30 -03 | expira 23:30 | EM13CHS402
RESERVADO | familias-terreno-vazio-ordem-retirada-casas-construidas-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:30 -03 | expira 23:30 | EM13CHS401
RESERVADO | fast-fashion-com-roupa-barata-descartada-a-cada-estacao-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:30 -03 | expira 23:30 | EM13CHS303
RESERVADO | favela-encosta-escadaria-ligando-becos-estreitos-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:30 -03 | expira 23:30 | EM13CHS402
RESERVADO | fecundidade-abaixo-reposicao-geracoes-encolhendo-futuro-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:30 -03 | expira 23:30 | EM13CHS302
RESERVADO | federacao-partidaria-partidos-atuacao-conjunta-eleicoes-mandato-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:30 -03 | expira 23:30 | EM13CHS603
RESERVADO | feijao-de-molho-na-vespera-e-agua-trocada-antes-do-cozimento-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 21:30 -03 | expira 23:30 | EM13CNT104
RESERVADO | feira-no-fim-do-dia-com-preco-menor-e-produto-maduro-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 21:30 -03 | expira 23:30 | EM13CHS301
RESERVADO | ferro-eletrico-esquentando-enquanto-a-roupa-e-separada-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 21:30 -03 | expira 23:30 | EM13CNT106
RESERVADO | festa-de-folclore-com-danca-apresentada-fora-de-contexto-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:30 -03 | expira 23:30 | EM13CHS103
RESERVADO | festa-de-sao-joao-com-quadrilha-que-ridiculariza-personagem-negro-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:30 -03 | expira 23:30 | EM13CHS401
RESERVADO | festa-junina-escola-municipal-quadrilha-comida-tipica-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:30 -03 | expira 23:30 | EM13CHS103
RESERVADO | fields-medal-artur-avila-matematica-brasileira-2014-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 21:30 -03 | expira 23:30 | EM13CHS401
RESERVADO | fies-financiamento-estudantil-contrato-divida-curso-superior-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:30 -03 | expira 23:30 | EM13CHS503
RESERVADO | fila-de-carros-na-fronteira-do-penhasco-de-gibraltar-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:30 -03 | expira 23:30 | EM13CHS102
RESERVADO | filha-empregada-domestica-universidade-cotas-renda-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:30 -03 | expira 23:30 | EM13CHS401
RESERVADO | filho-empresario-estagio-empresa-pai-sem-selecao-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:30 -03 | expira 23:30 | EM13CHS401
RESERVADO | folhas-secas-do-quintal-varridas-para-cobrir-o-canteiro-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 21:30 -03 | expira 23:30 | EM13CNT105
RESERVADO | forno-carvao-conta-armazem-patrao-resgate-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:30 -03 | expira 23:30 | EM13CHS401
RESERVADO | forum-asiatico-de-cooperacao-economica-voluntaria-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:30 -03 | expira 23:30 | EM13CHS603
RESERVADO | fossa-marianas-placa-pacifica-mergulhando-manto-terrestre-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:30 -03 | expira 23:30 | EM13CHS206
RESERVADO | fossa-septica-transbordando-apos-semanas-chuvosas-na-chacara-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 21:30 -03 | expira 23:30 | EM13CNT203
RESERVADO | foto-de-crianca-pobre-usada-em-campanha-sem-autorizacao-da-familia-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:30 -03 | expira 23:30 | EM13CHS502
RESERVADO | foto-de-documento-enviada-em-grupo-de-mensagens-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 21:30 -03 | expira 23:30 | EM13CHS301
RESERVADO | frentista-turno-madrugada-adicional-noturno-posto-rodovia-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:30 -03 | expira 23:30 | EM13CHS402
RESERVADO | friagem-rio-branco-acre-ar-polar-amazonia-ocidental-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:30 -03 | expira 23:30 | EM13CHS206
RESERVADO | fruta-madura-demais-atraindo-mosquinhas-na-fruteira-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 21:30 -03 | expira 23:30 | EM13CNT202
RESERVADO | fuga-cerebros-pesquisadores-migrando-universidades-estrangeiras-ricas-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:30 -03 | expira 23:30 | EM13CHS301
RESERVADO | fundo-especial-financiamento-campanha-distribuicao-partidos-votos-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:30 -03 | expira 23:30 | EM13CHS604
RESERVADO | fundo-participacao-municipios-repasse-uniao-federalismo-fiscal-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:30 -03 | expira 23:30 | EM13CHS504
RESERVADO | fundo-pasto-comum-vaqueiros-criam-gado-sertao-baiano-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:30 -03 | expira 23:30 | EM13CHS205
RESERVADO | funil-tempestade-girando-lavouras-catarinenses-supercelula-primaveril-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:30 -03 | expira 23:30 | EM13CHS304
RESERVADO | furacao-caribenho-agua-superficial-quente-rotacao-ciclonica-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:30 -03 | expira 23:30 | EM13CHS304
RESERVADO | furnas-vila-velha-arenito-lapies-planalto-paranaense-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:30 -03 | expira 23:30 | EM13CHS206
RESERVADO | garota-de-ipanema-tom-jobim-vinicius-bossa-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 21:30 -03 | expira 23:30 | EM13LGG201
RESERVADO | garrafa-retornavel-trocada-em-vez-de-descartada-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 21:30 -03 | expira 23:30 | EM13CNT207
RESERVADO | gas-urucu-gasoduto-floresta-abastece-termeletricas-manaus-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:30 -03 | expira 23:30 | EM13CHS302
RESERVADO | geada-negra-cafezal-norte-paranaense-massa-polar-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:30 -03 | expira 23:30 | EM13CHS304
RESERVADO | geladeira-antiga-com-borracha-da-porta-ressecada-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 21:30 -03 | expira 23:30 | EM13CNT207
RESERVADO | gentrificacao-cafeteria-cara-expulsando-comercio-tradicional-local-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:30 -03 | expira 23:30 | EM13CHS402
RESERVADO | gerente-negro-unico-reuniao-diretoria-empresa-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:30 -03 | expira 23:30 | EM13CHS401
RESERVADO | gipsita-araripe-gesso-chapas-construcao-pernambuco-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:30 -03 | expira 23:30 | EM13CHS302
RESERVADO | giria-da-periferia-adotada-por-marca-de-roupa-cara-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:30 -03 | expira 23:30 | EM13CHS303
RESERVADO | glicemia-no-dedo-com-residuo-de-fruta-na-pele-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 21:30 -03 | expira 23:30 | EM13CNT301
RESERVADO | grafico-gini-turma-concentracao-renda-topo-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:30 -03 | expira 23:30 | EM13CHS606
RESERVADO | grafico-impressor-grafica-fechou-emprego-menor-salario-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:30 -03 | expira 23:30 | EM13CHS401
RESERVADO | grammy-latino-musica-portugues-espanhol-categorias-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 21:30 -03 | expira 23:30 | EM13LGG201
RESERVADO | granizo-primaveril-planalto-gaucho-cumulonimbus-desenvolvido-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:30 -03 | expira 23:30 | EM13CHS304

RESERVADO | gremio-estudantil-eleicao-chapas-representacao-alunos-escola-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:42 -03 | expira 23:42 | EM13CHS601
RESERVADO | greve-climatica-jovens-sexta-feira-futuro-protesto-ambiental-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:42 -03 | expira 23:42 | EM13CHS605
RESERVADO | gripe-de-inverno-na-familia-que-mora-com-idoso-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 21:42 -03 | expira 23:42 | EM13CNT104
RESERVADO | grupo-de-jovens-ocupando-biblioteca-a-noite-para-estudar-juntos-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:42 -03 | expira 23:42 | EM13CHS502
RESERVADO | guga-roland-garros-tres-titulos-numero-um-mundo-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 21:42 -03 | expira 23:42 | EM13CHS401
RESERVADO | habeas-corpus-prisao-ilegal-liberdade-locomocao-tribunal-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:42 -03 | expira 23:42 | EM13CHS501
RESERVADO | herdeiro-vive-aluguel-imoveis-sem-trabalhar-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:42 -03 | expira 23:42 | EM13CHS401
RESERVADO | hidratacao-no-treino-com-garrafa-compartilhada-entre-atletas-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 21:42 -03 | expira 23:42 | EM13CNT202
RESERVADO | hidroponia-alface-estufa-periferia-abastece-mercado-urbano-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:42 -03 | expira 23:42 | EM13CHS302
RESERVADO | hierarquia-urbana-servicos-raros-so-grandes-centros-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:42 -03 | expira 23:42 | EM13CHS301
RESERVADO | hino-nacional-letra-osorio-musica-francisco-manuel-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 21:42 -03 | expira 23:42 | EM13CHS101
RESERVADO | horario-eleitoral-gratuito-radio-televisao-tempo-propaganda-candidatos-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:42 -03 | expira 23:42 | EM13CHS604
RESERVADO | horta-caseira-com-temperos-plantados-em-vasos-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 21:42 -03 | expira 23:42 | EM13CNT207
RESERVADO | horta-na-varanda-regada-com-agua-do-cozimento-sem-sal-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 21:42 -03 | expira 23:42 | EM13CNT309
RESERVADO | hospedagem-reservada-sem-conferir-a-taxa-de-limpeza-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 21:42 -03 | expira 23:42 | EM13CHS301
RESERVADO | idosa-sem-contribuicao-beneficio-prestacao-continuada-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:42 -03 | expira 23:42 | EM13CHS606
RESERVADO | igreja-evangelica-com-rede-de-ajuda-a-familias-desempregadas-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:42 -03 | expira 23:42 | EM13CHS401
RESERVADO | ilha-calor-noturna-asfalto-centro-goianiense-radiacao-retida-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:42 -03 | expira 23:42 | EM13CHS304
RESERVADO | ilhas-caribenhas-negociando-juntas-turismo-e-comercio-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:42 -03 | expira 23:42 | EM13CHS603
RESERVADO | imovel-parado-notificado-prefeitura-uso-obrigatorio-urbano-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:42 -03 | expira 23:42 | EM13CHS404
RESERVADO | imposto-de-renda-confundido-com-desconto-do-salario-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 21:42 -03 | expira 23:42 | EM13CHS301
RESERVADO | imunizacao-contra-hepatite-b-de-quem-faz-tatuagem-no-estudio-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 21:42 -03 | expira 23:42 | EM13CNT104
RESERVADO | inalador-de-asma-guardado-sem-espacador-na-mochila-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 21:42 -03 | expira 23:42 | EM13CNT104
RESERVADO | incentivo-permanencia-ensino-medio-poupanca-aluno-frequencia-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:42 -03 | expira 23:42 | EM13CHS503
RESERVADO | indonesia-proibindo-exportar-niquel-bruto-para-forcar-industrializacao-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:42 -03 | expira 23:42 | EM13CHS404
RESERVADO | influenciador-de-financas-prometendo-lucro-sem-risco-a-seguidores-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:42 -03 | expira 23:42 | EM13CHS303
RESERVADO | ingresso-de-show-comprado-em-site-nao-oficial-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 21:42 -03 | expira 23:42 | EM13CHS301
RESERVADO | inhotim-jardins-arte-contemporanea-brumadinho-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 21:42 -03 | expira 23:42 | EM13LGG201
RESERVADO | injuria-racial-equiparada-racismo-pena-imprescritibilidade-lei-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:42 -03 | expira 23:42 | EM13CHS501
RESERVADO | inquilinos-apertados-reajuste-depois-linha-ferrea-inaugurada-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:42 -03 | expira 23:42 | EM13CHS301
RESERVADO | internacao-adolescente-ato-infracional-eca-privacao-liberdade-excepcional-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:42 -03 | expira 23:42 | EM13CHS501
RESERVADO | iptu-crescente-ano-apos-ano-terreno-parado-centro-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:42 -03 | expira 23:42 | EM13CHS404
RESERVADO | iptu-e-ipva-chegando-no-mesmo-comeco-de-ano-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 21:42 -03 | expira 23:42 | EM13CHS301
RESERVADO | isencao-taxa-inscricao-enem-cadastro-unico-baixa-renda-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:42 -03 | expira 23:42 | EM13CHS503
RESERVADO | janela-aberta-em-lados-opostos-ventilando-a-sala-abafada-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 21:42 -03 | expira 23:42 | EM13CNT102
RESERVADO | janela-fechada-ao-entardecer-por-causa-da-fumaca-da-vizinhanca-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 21:42 -03 | expira 23:42 | EM13CNT105
RESERVADO | jornal-local-fecha-e-cidade-fica-sem-cobertura-da-camara-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:42 -03 | expira 23:42 | EM13CHS501
RESERVADO | jornalista-preserva-identidade-informante-liberdade-expressao-protecao-constitucional-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:42 -03 | expira 23:42 | EM13CHS505
RESERVADO | jovem-aprendiz-supermercado-curso-tecnico-tarde-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:42 -03 | expira 23:42 | EM13CHS402
RESERVADO | jovem-com-ansiedade-comparando-vida-com-perfis-de-sucesso-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:42 -03 | expira 23:42 | EM13CHS202
RESERVADO | jovem-cuidador-da-mae-doente-sem-tempo-para-lazer-com-amigos-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:42 -03 | expira 23:42 | EM13CHS401
RESERVADO | jovem-desempregado-vaga-exige-experiencia-primeiro-emprego-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:42 -03 | expira 23:42 | EM13CHS402
RESERVADO | jovem-periferia-curriculo-endereco-recusado-entrevista-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:42 -03 | expira 23:42 | EM13CHS401
RESERVADO | jovem-que-troca-de-religiao-e-conflita-com-a-familia-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:42 -03 | expira 23:42 | EM13CHS401
RESERVADO | jovens-criando-horta-na-escola-e-vendendo-mudas-na-feira-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:42 -03 | expira 23:42 | EM13CHS502
RESERVADO | jurubatiba-lagoas-cordoes-arenosos-litoral-fluminense-vegetacao-baixa-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:42 -03 | expira 23:42 | EM13CHS206
RESERVADO | justificativa-ausencia-votacao-eleitor-fora-domicilio-multa-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:42 -03 | expira 23:42 | EM13CHS601
RESERVADO | ladeiras-pedra-igrejas-barrocas-ouro-preto-unesco-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 21:42 -03 | expira 23:42 | EM13CHS101
RESERVADO | lampada-eletrica-edison-filamento-sistema-iluminacao-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 21:42 -03 | expira 23:42 | EM13CHS401
RESERVADO | larva-encontrada-no-ralo-do-banheiro-durante-visita-do-agente-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 21:42 -03 | expira 23:42 | EM13CNT203
RESERVADO | laterita-canga-ferruginosa-carajas-crosta-dura-superficial-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:42 -03 | expira 23:42 | EM13CHS206
RESERVADO | lavador-carros-estacionamento-chuva-perde-dia-ganho-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:42 -03 | expira 23:42 | EM13CHS402
RESERVADO | lei-complementar-maioria-absoluta-diferenca-lei-ordinaria-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:42 -03 | expira 23:42 | EM13CHS604
RESERVADO | leite-aberto-na-porta-da-geladeira-com-cheiro-azedo-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 21:42 -03 | expira 23:42 | EM13CNT104
RESERVADO | lesoto-completamente-cercado-pelo-territorio-sul-africano-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:42 -03 | expira 23:42 | EM13CHS102
RESERVADO | lingua-de-sinais-usada-por-ouvintes-em-show-com-interprete-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:42 -03 | expira 23:42 | EM13CHS401
RESERVADO | linha-inclinada-separando-paises-ricos-e-pobres-no-planisferio-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:42 -03 | expira 23:42 | EM13CHS404
RESERVADO | linha-instabilidade-belem-trovoadas-vespertinas-amazonia-oriental-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:42 -03 | expira 23:42 | EM13CHS206
RESERVADO | link-de-rastreio-falso-sobre-encomenda-atrasada-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 21:42 -03 | expira 23:42 | EM13LGG701
RESERVADO | lista-de-mercado-feita-sem-olhar-a-despensa-de-casa-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 21:42 -03 | expira 23:42 | EM13CHS301
RESERVADO | lista-oficial-de-municipios-do-semiarido-redefinindo-quem-recebe-apoio-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:54 -03 | expira 23:54 | EM13CHS103
RESERVADO | livro-didatico-com-africa-so-como-origem-de-escravizados-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:54 -03 | expira 23:54 | EM13CHS103
RESERVADO | loja-seguindo-cliente-negro-entre-prateleiras-sem-motivo-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:54 -03 | expira 23:54 | EM13CHS401
RESERVADO | lote-assentamento-vendido-irregularmente-beira-cidade-crescente-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:54 -03 | expira 23:54 | EM13CHS204
RESERVADO | loteamento-irregular-sem-escritura-nem-asfalto-completo-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:54 -03 | expira 23:54 | EM13CHS404
RESERVADO | luiz-gonzaga-asa-branca-baiao-sanfona-sertao-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 21:54 -03 | expira 23:54 | EM13LGG201
RESERVADO | luvissolo-sertao-nordestino-argila-acumulada-subsuperficie-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:54 -03 | expira 23:54 | EM13CHS206
RESERVADO | lygia-clark-bichos-escultura-articulavel-participacao-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 21:54 -03 | expira 23:54 | EM13LGG201
RESERVADO | mae-frequencia-escolar-filhos-condicionalidade-beneficio-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:54 -03 | expira 23:54 | EM13CHS606
RESERVADO | mae-retorna-mercado-licenca-maternidade-vaga-recusada-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:54 -03 | expira 23:54 | EM13CHS402
RESERVADO | maior-acordo-comercial-do-mundo-assinado-na-asia-e-oceania-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:54 -03 | expira 23:54 | EM13CHS403
RESERVADO | mais-idosos-que-criancas-grafico-populacional-brasileiro-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:54 -03 | expira 23:54 | EM13CHS302
RESERVADO | mala-extraviada-no-desembarque-do-voo-noturno-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 21:54 -03 | expira 23:54 | EM13CHS301
RESERVADO | mancha-urbana-continua-ao-longo-da-rodovia-entre-rio-e-sao-paulo-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:54 -03 | expira 23:54 | EM13CHS202
RESERVADO | manganes-morro-urucum-corumba-rio-paraguai-exportacao-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:54 -03 | expira 23:54 | EM13CHS302
RESERVADO | mangueira-de-jardim-ligada-a-torneira-sem-protecao-contra-refluxo-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 21:54 -03 | expira 23:54 | EM13CNT203
RESERVADO | manguezal-guaratiba-pneumatoforos-lama-pobre-oxigenio-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:54 -03 | expira 23:54 | EM13CHS304
RESERVADO | manicure-mei-das-mensal-cobertura-previdenciaria-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:54 -03 | expira 23:54 | EM13CHS402
RESERVADO | manifestacao-pacifica-liberdade-reuniao-aviso-autoridade-praca-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:54 -03 | expira 23:54 | EM13CHS601
RESERVADO | mapa-escolar-pintando-as-cinco-regioes-oficiais-do-brasil-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:54 -03 | expira 23:54 | EM13CHS103
RESERVADO | mapa-robinson-da-sala-de-aula-equilibrando-forma-e-area-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:54 -03 | expira 23:54 | EM13CHS103
RESERVADO | marcha-orgulho-visibilidade-lgbt-avenida-festa-reivindicacao-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:54 -03 | expira 23:54 | EM13CHS402
RESERVADO | maritimidade-florianopolis-inverno-ameno-influencia-oceanica-direta-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:54 -03 | expira 23:54 | EM13CHS206
RESERVADO | marmita-esquecida-na-mochila-ate-a-hora-do-almoco-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 21:54 -03 | expira 23:54 | EM13CNT104
RESERVADO | marta-maior-artilheira-copas-futebol-feminino-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 21:54 -03 | expira 23:54 | EM13CHS401
RESERVADO | masp-vao-livre-cavaletes-de-vidro-lina-bo-bardi-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 21:54 -03 | expira 23:54 | EM13LGG201
RESERVADO | massa-equatorial-continental-amazonia-quente-umida-instavel-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:54 -03 | expira 23:54 | EM13CHS206
RESERVADO | meeiro-mandioca-divide-farinha-dono-sitio-agreste-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:54 -03 | expira 23:54 | EM13CHS204
RESERVADO | megacidade-dez-milhoes-habitantes-desafios-saneamento-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:54 -03 | expira 23:54 | EM13CHS301
RESERVADO | menina-impedida-de-jogar-futebol-no-recreio-da-escola-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:54 -03 | expira 23:54 | EM13CHS401
RESERVADO | menino-aprendendo-a-cozinhar-e-lavar-louca-com-a-avo-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:54 -03 | expira 23:54 | EM13CHS401
RESERVADO | menino-e-o-mundo-animacao-ale-abreu-sem-dialogo-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 21:54 -03 | expira 23:54 | EM13LGG301
RESERVADO | mensagem-urgente-pedindo-codigo-recebido-por-sms-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 21:54 -03 | expira 23:54 | EM13LGG701
RESERVADO | merendeira-terceirizada-escola-ferias-sem-receber-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:54 -03 | expira 23:54 | EM13CHS402
RESERVADO | metalurgicos-acordo-reducao-jornada-crise-fabrica-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:54 -03 | expira 23:54 | EM13CHS401
RESERVADO | metropolizacao-crescimento-mancha-continua-alem-limites-municipais-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:54 -03 | expira 23:54 | EM13CHS301
RESERVADO | migracao-retorno-nordestino-voltando-terra-natal-definitivo-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:54 -03 | expira 23:54 | EM13CHS302
RESERVADO | migracao-sazonal-boia-fria-colheita-cana-acucar-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:54 -03 | expira 23:54 | EM13CHS302
RESERVADO | mineiros-pauta-ventilacao-assembleia-sindicato-carvao-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:54 -03 | expira 23:54 | EM13CHS401
RESERVADO | mineradores-de-criptomoeda-buscam-energia-barata-no-paraguai-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:54 -03 | expira 23:54 | EM13CHS404
RESERVADO | mobilidade-pendular-trabalhador-dormindo-municipio-vizinho-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:54 -03 | expira 23:54 | EM13CHS301
RESERVADO | modernistas-theatro-municipal-fevereiro-1922-oswald-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 21:54 -03 | expira 23:54 | EM13LGG201
RESERVADO | moeda-unica-prometida-para-paises-da-africa-ocidental-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:54 -03 | expira 23:54 | EM13CHS603
RESERVADO | monitoramento-eletronico-tornozeleira-cautelar-alternativa-encarceramento-juiz-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:54 -03 | expira 23:54 | EM13CHS502
RESERVADO | moradores-antigos-recebendo-escritura-e-rede-de-esgoto-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:54 -03 | expira 23:54 | EM13CHS404
RESERVADO | mortalidade-infantil-queda-saneamento-vacinacao-pre-natal-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:54 -03 | expira 23:54 | EM13CHS302
RESERVADO | motorista-aplicativo-bloqueado-nota-passageiros-sem-explicacao-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:54 -03 | expira 23:54 | EM13CHS403
RESERVADO | motorista-onibus-turno-dobrado-hora-extra-terminal-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:54 -03 | expira 23:54 | EM13CHS402
RESERVADO | mototaxi-periferia-onibus-demora-passa-lotado-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:54 -03 | expira 23:54 | EM13CHS303
RESERVADO | movimento-de-moradores-defendendo-cinema-de-rua-contra-demolicao-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:54 -03 | expira 23:54 | EM13CHS502
RESERVADO | mulher-negra-chefe-de-equipe-questionada-em-reuniao-com-clientes-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:54 -03 | expira 23:54 | EM13CHS606
RESERVADO | mulheres-rurais-organizando-feira-de-produtos-sem-atravessador-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:54 -03 | expira 23:54 | EM13CHS502
RESERVADO | museu-comunitario-fotografias-antigas-montado-por-moradores-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:54 -03 | expira 23:54 | EM13CHS103
RESERVADO | museu-estacao-da-luz-palavras-sotaques-reabertura-apos-fogo-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 21:54 -03 | expira 23:54 | EM13LGG101
RESERVADO | museu-nacional-quinta-da-boa-vista-incendio-luzia-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 21:54 -03 | expira 23:54 | EM13CHS101
RESERVADO | museu-oscar-niemeyer-olho-curitiba-curvas-no-enem | Conhecimentos Gerais | a78247431@gmail.com | 2026-12-21 21:54 -03 | expira 23:54 | EM13LGG201
RESERVADO | musica-negra-de-baile-criminalizada-e-depois-tocada-em-comercial-no-enem | Sociologia | a78247431@gmail.com | 2026-12-21 21:54 -03 | expira 23:54 | EM13CHS303
RESERVADO | natalidade-mortalidade-caindo-geracao-apos-geracao-brasil-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:54 -03 | expira 23:54 | EM13CHS302
RESERVADO | navio-com-bandeira-de-outro-pais-atracando-no-porto-de-santos-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:54 -03 | expira 23:54 | EM13CHS404
RESERVADO | nitossolo-londrina-argila-estruturada-brilho-cerosidade-no-enem | Geografia | a78247431@gmail.com | 2026-12-21 21:54 -03 | expira 23:54 | EM13CHS206
