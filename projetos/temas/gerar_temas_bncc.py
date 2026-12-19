#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Gerador de temas a partir dos códigos da BNCC — Matemático 10 / Central de Estudos.

O que faz
---------
1. Lê habilidades/códigos BNCC (catálogo embutido + arquivo externo opcional
   JSON/MD/CSV com código, disciplina, ano, objeto e variantes/recortes).
2. Gera temas novos (variante/recorte de cada habilidade).
3. Confere cada tema contra:
   - temas-existentes.md (listagem das trilhas já publicadas);
   - sitemap.xml do site (todas as URLs /projetos/B/);
   - HISTÓRICO permanente (historico-temas-gerados.json): todo tema que já
     foi gerado/entregue e TODOS os temas já existentes no site/sitemap.
   Regra de semelhança = mesma do verificador_tema.py do programinha
   (contenção >= 0,5, Jaccard >= 0,5 ou razão textual >= 0,82).
   Igual ou semelhante = NÃO sai na lista.
4. Saída: lista pronta (Markdown ou JSON) com disciplina, código BNCC, ano,
   objeto de conhecimento, tema, slug sugerido e chave anti-repetição.
5. Registra os temas gerados no histórico (padrão), para nunca repetir:
   rodar de novo gera temas diferentes dos já entregues.

Uso
---
  python3 gerar_temas_bncc.py --quantidade 10
  python3 gerar_temas_bncc.py --disciplina Matemática --quantidade 10
  python3 gerar_temas_bncc.py --codigo EM13MAT101 --quantidade 5 --formato json
  python3 gerar_temas_bncc.py --temas-existentes temas-existentes.md \
      --sitemap ../../sitemap.xml --quantidade 20 --saida lista.md
  python3 gerar_temas_bncc.py --semear-historico \
      --temas-existentes temas-existentes.md --sitemap ../../sitemap.xml
  python3 gerar_temas_bncc.py --autoteste

Semear o histórico importa todos os temas já existentes no site/sitemap
para o histórico. Faça isso sempre que o sitemap crescer: tema que já foi
para o site nunca volta a ser gerado.

Observação: o resumo da habilidade é paráfrase de trabalho. Antes de
produzir o JSON da página, confira o texto oficial da habilidade pelo
código (ver bncc-oficial.md e codificacao-bncc.md nesta pasta).
Código inventado reprova.
"""
import argparse
import csv
import hashlib
import importlib.util
import json
import random
import re
import sys
import unicodedata
from collections import defaultdict
from datetime import date
from difflib import SequenceMatcher
from pathlib import Path

AQUI = Path(__file__).resolve().parent
HISTORICO_PADRAO = AQUI / "historico-temas-gerados.json"

DISCIPLINAS_13 = [
    "Matemática", "Português", "Inglês", "Química", "Física", "História",
    "Geografia", "Biologia", "Filosofia", "Sociologia", "Literatura",
    "Conhecimentos Gerais", "Informática",
]

# ---------------------------------------------------------------------------
# Catálogo de habilidades BNCC (código, disciplina da Central, ano/série,
# objeto de conhecimento, resumo da habilidade, variantes/recortes de tema).
# Recorte novo de verdade = outro objeto, contexto, problema ou nível.
# ---------------------------------------------------------------------------
CATALOGO = [
    # Matemática -----------------------------------------------------------
    ("EM13MAT101", "Matemática", "EM", "Matemática financeira",
     "Interpretar situações econômicas e financeiras (juros, inflação, impostos).",
     ["Inflação acumulada em doze meses e perda do poder de compra do salário mínimo",
      "Imposto embutido no preço da prateleira e cálculo do valor sem tributo",
      "Cartão de crédito parcelado com juros e custo efetivo da compra da geladeira",
      "Reajuste do aluguel pelo índice anual e conferência do boleto do inquilino"]),
    ("EM13MAT102", "Matemática", "EM", "Funções e modelagem",
     "Resolver problemas com funções e modelagem de situações reais.",
     ["Tarifa de corrida por aplicativo com bandeirada e preço por quilômetro rodado",
      "Conta de água por faixas de consumo e leitura do hidrômetro da casa",
      "Enchimento de caixa d'água com vazão constante e tempo até transbordar",
      "Desconto progressivo em loja de roupas conforme a quantidade de peças"]),
    ("EF07MA18", "Matemática", "7º ano EF", "Equações do 1º grau",
     "Resolver equação polinomial do 1º grau em problemas do cotidiano.",
     ["Idade do pai e do filho daqui a alguns anos montando a equação certa",
      "Troco da feira com cédulas de dois valores e quantidade total de notas",
      "Perímetro do terreno retangular quando um lado mede o dobro do outro",
      "Assinatura mensal com taxa fixa e franquia de dados do plano de celular"]),
    ("EF09MA13", "Matemática", "9º ano EF", "Probabilidade",
     "Calcular probabilidade de eventos em experimentos aleatórios.",
     ["Sorteio de brindes na festa da escola sem reposição dos bilhetes",
      "Chuva no fim de semana combinando a previsão de sábado e de domingo",
      "Dado viciado em jogo de tabuleiro e frequência observada nos lançamentos",
      "Senha de quatro algarismos distintos e chance de acertar na primeira tentativa"]),
    ("EM13MAT405", "Matemática", "EM", "Estatística e gráficos",
     "Interpretar medidas estatísticas e gráficos em pesquisas.",
     ["Mediana de salários em empresa com um executivo ganhando muito mais",
      "Gráfico de barras cortado em propaganda e impressão exagerada de crescimento",
      "Amostra de eleitores só de um bairro e margem de erro da pesquisa",
      "Nota média da turma antes e depois da recuperação dos alunos faltosos"]),
    # Português ------------------------------------------------------------
    ("EM13LP01", "Português", "EM", "Relação texto e contexto",
     "Relacionar o texto com suas condições de produção e circulação.",
     ["Manchete de jornal antigo e o que ela revela da época em que circulou",
      "Propaganda de rádio dos anos cinquenta e o público que ela queria atingir",
      "Postagem apagada de rede social e o efeito do contexto na interpretação",
      "Carta de leitor publicada e editada e o que a edição muda no sentido"]),
    ("EF69LP44", "Português", "6º–9º EF", "Coesão e coerência",
     "Usar recursos de coesão referencial e sequencial na escrita.",
     ["Pronome que aponta para a pessoa errada e confusão na notícia curta",
      "Conectivo trocado que inverte a relação de causa numa explicação escolar",
      "Repetição do mesmo substantivo e troca por sinônimo sem perder a referência",
      "Parágrafo sem frase de ligação e salto brusco entre duas ideias"]),
    ("EM13LP05", "Português", "EM", "Variação linguística",
     "Analisar a variação linguística e combater preconceito linguístico.",
     ["Sotaque do interior em entrevista de emprego e julgamento do entrevistador",
      "Gíria de grupo de mensagens levada para a redação do vestibular",
      "Fala de pescadores registrada em documentário e legenda que corrige sem necessidade",
      "Atendimento em repartição pública e linguagem simples para o cidadão entender"]),
    ("EF89LP03", "Português", "8º–9º EF", "Argumentação",
     "Analisar teses, argumentos e contra-argumentos em textos opinativos.",
     ["Editorial que defende fechar a biblioteca aos domingos e suas razões",
      "Comentário de leitor que ataca a pessoa em vez de responder ao argumento",
      "Pesquisa citada sem fonte num texto de opinião sobre celular na escola",
      "Contra-argumento forte reconhecido antes da conclusão do artigo"]),
    # Inglês ---------------------------------------------------------------
    ("EM13LGG101", "Inglês", "EM", "Leitura em língua inglesa",
     "Compreender textos em inglês de diferentes gêneros e contextos.",
     ["Reading airport departure boards and finding the right gate under time pressure",
      "Understanding medicine leaflet warnings written in short English sentences",
      "Following a recipe video in English with quantities in cups and ounces",
      "Reading hotel reviews in English and separating fact from opinion"]),
    ("EF06LI19", "Inglês", "6º ano EF", "Vocabulário e contexto",
     "Utilizar o conhecimento lexical para compreender textos em inglês.",
     ["Guessing unknown words in a school poster from pictures and cognates",
      "False friends on a restaurant menu that change the order completely",
      "Word families in a weather forecast and predicting tomorrow in English",
      "Compound words on product labels and what each part contributes"]),
    ("EM13LGG401", "Inglês", "EM", "Inglês e cultura digital",
     "Analisar textos em inglês que circulam em ambientes digitais.",
     ["Hashtags in English during a football final and how meaning spreads",
      "Short video captions in English and slang that dictionaries miss",
      "Online game instructions in English and teamwork vocabulary in chat",
      "Streaming series subtitles and jokes that only work in English"]),
    ("EF09LI08", "Inglês", "9º ano EF", "Estratégias de leitura",
     "Usar estratégias de leitura (skimming, scanning, inferência) em inglês.",
     ["Scanning a train timetable in English to catch the last connection",
      "Skimming three news headlines in English to choose the relevant story",
      "Inferring the writer opinion from adjectives in a film review",
      "Using titles and first lines to predict a science text in English"]),
    # Química --------------------------------------------------------------
    ("EM13CNT101", "Química", "EM", "Transformações químicas",
     "Analisar transformações e conservações em processos químicos.",
     ["Ferrugem no portão da praia e por que a pintura precisa de retoque",
      "Bolo que cresce no forno e o gás liberado pelo fermento químico",
      "Vela acesa em pote fechado e o momento em que a chama apaga",
      "Limpeza de panela queimada com bicarbonato e vinagre borbulhando"]),
    ("EM13CNT202", "Química", "EM", "Matéria e energia",
     "Analisar matéria e energia em fenômenos naturais e tecnológicos.",
     ["Gelo que derrete na caixa de isopor e troca de calor com o ambiente",
      "Panela de pressão cozinhando feijão mais rápido que a panela comum",
      "Perfume que se espalha pela sala e movimento das partículas no ar",
      "Água da chaleira fervendo em cidade alta comparada com a do litoral"]),
    ("EM13CNT104", "Química", "EM", "Química e sociedade",
     "Avaliar benefícios e riscos de aplicações químicas na sociedade.",
     ["Agrotóxico na horta caseira e prazo de espera antes da colheita",
      "Cloro na caixa d'água da escola e dose segura para beber",
      "Produto de limpeza misturado no banheiro e gás perigoso formado",
      "Conservante no pão de forma e validade longa na prateleira do mercado"]),
    ("EM13CNT303", "Química", "EM", "Divulgação científica",
     "Interpretar textos de divulgação científica sobre temas químicos.",
     ["Notícia sobre plástico que some no mar e o que o estudo realmente mostrou",
      "Vídeo viral de experiência com refrigerante e exagero na conclusão",
      "Rótulo de cosmético com nome científico comum e promessa milagrosa",
      "Reportagem sobre novo combustível e comparação justa com a gasolina"]),
    # Física ---------------------------------------------------------------
    ("EM13CNT203", "Física", "EM", "Energia e conservação",
     "Avaliar energia em sistemas naturais e tecnológicos.",
     ["Bicicleta descendo a ladeira e freio esquentando na mão do ciclista",
      "Chuveiro elétrico no inverno e aumento da conta de luz da família",
      "Bolinha de gude na rampa de papelão e altura alcançada do outro lado",
      "Gerador da feira livre a diesel e custo por hora de funcionamento"]),
    ("EM13CNT103", "Física", "EM", "Radiação e ondas",
     "Utilizar conhecimento sobre radiações e ondas em situações reais.",
     ["Protetor solar reaplicado depois do banho de mar e tempo de proteção",
      "Sinal de celular fraco dentro do elevador de concreto armado",
      "Eco no ginásio vazio e distância até a parede do fundo",
      "Forno de micro-ondas esquentando a borda do prato mais que o centro"]),
    ("EF09CI03", "Física", "9º ano EF", "Eletricidade no cotidiano",
     "Identificar e classificar equipamentos elétricos e consumo de energia.",
     ["Geladeira antiga ligada o dia todo e consumo mensal estimado",
      "Lâmpada de LED trocada no corredor e economia ao fim do ano",
      "Benjamim com muitos aparelhos e aquecimento da tomada da sala",
      "Ar-condicionado do quarto e selo de eficiência na etiqueta da loja"]),
    ("EM13CNT204", "Física", "EM", "Movimento e forças",
     "Elaborar explicações sobre movimento e interações em sistemas físicos.",
     ["Ônibus freando de repente e passageiro lançado para a frente do corredor",
      "Caixa pesada empurrada no piso áspero e força para começar a mover",
      "Pêndulo do relógio antigo e tempo de cada balanço completo",
      "Bola chutada em curva e desvio durante o voo até o gol"]),
    # História -------------------------------------------------------------
    ("EM13CHS101", "História", "EM", "Fontes históricas",
     "Identificar, analisar e comparar diferentes fontes e narrativas históricas.",
     ["Fotografia de rua antiga e o que fica fora do enquadramento escolhido",
      "Depoimento de morador sobre a enchente confrontado com o jornal da época",
      "Moeda gasta encontrada no quintal e pistas sobre quem a usou",
      "Mapa escolar antigo com fronteiras diferentes das atuais do país"]),
    ("EM13CHS103", "História", "EM", "Hipóteses e processos históricos",
     "Elaborar hipóteses e argumentos sobre processos históricos.",
     ["Por que a feira mudou de praça e evidências nos arquivos da prefeitura",
      "Crescimento rápido do bairro depois da chegada da estação de trem",
      "Desaparecimento do cinema de rua com a chegada da televisão nas casas",
      "Nome indígena mantido no rio mesmo depois da fundação da cidade"]),
    ("EF09HI01", "História", "9º ano EF", "Brasil republicano",
     "Descrever processos da história republicana brasileira.",
     ["Voto feminino conquistado e primeira eleição com mulheres nas urnas",
      "Capital transferida para o interior e operários que construíram a cidade",
      "Rádio levando notícias do governo para fazendas sem jornal impresso",
      "Greve geral de operários e jornada de oito horas como reivindicação"]),
    ("EM13CHS203", "História", "EM", "Interpretações em disputa",
     "Contrastar interpretações sobre um mesmo processo histórico.",
     ["Mesmo monumento visto como homenagem por uns e ofensa por outros",
      "Livro didático de décadas diferentes contando a mesma guerra",
      "Feriado municipal celebrado e questionado por grupos da mesma cidade",
      "Nome de rua trocado e debate entre moradores antigos e novos"]),
    # Geografia ------------------------------------------------------------
    ("EM13CHS106", "Geografia", "EM", "Linguagem cartográfica",
     "Utilizar linguagem cartográfica e geotecnologias para analisar o espaço.",
     ["Mapa de calor dos casos de dengue e quarteirões mais atingidos do bairro",
      "Rota do ônibus desenhada no aplicativo e trechos sem ponto de parada",
      "Imagem de satélite da represa em ano seco comparada com ano chuvoso",
      "Escala do mapa da trilha e distância real até a cachoeira"]),
    ("EM13CHS206", "Geografia", "EM", "Produção do espaço",
     "Analisar a ocupação humana e a produção do espaço geográfico.",
     ["Loteamento novo na saída da cidade e chegada tardia do saneamento",
      "Mercado municipal reformado e vendedores deslocados para a calçada",
      "Parque criado onde era depósito de entulho e uso pelos moradores",
      "Rua comercial que vira polo de bares e conflito com vizinhos"]),
    ("EF07GE02", "Geografia", "7º ano EF", "Território brasileiro",
     "Analisar a formação territorial e regional do Brasil.",
     ["Fronteira seca com cidade vizinha de outro país e comércio dos dois lados",
      "Rio que separa dois estados e ponte que liga as margens",
      "Fuso horário diferente na ligação para parente do outro extremo do país",
      "Capital estadual longe do interior e dificuldade de acesso a serviços"]),
    ("EM13CHS304", "Geografia", "EM", "Impactos socioambientais",
     "Analisar impactos socioambientais de atividades econômicas.",
     ["Poeira da mineradora sobre as casas e reclamação dos moradores próximos",
      "Plantação irrigada no sertão e nível do rio depois da captação",
      "Porto ampliado e pescadores artesanais afastados do cais antigo",
      "Lixão fechado e catadores que perderam a fonte de renda diária"]),
    # Biologia -------------------------------------------------------------
    ("EM13CNT105", "Biologia", "EM", "Dinâmica da vida",
     "Analisar a dinâmica da vida e a evolução dos seres vivos.",
     ["Mariposas claras e escuras em cidade industrial ao longo das décadas",
      "Bactéria que resiste ao antibiótico depois de tratamento interrompido",
      "Bico de pássaro em ilha seca comparado com o de ilha chuvosa",
      "Planta do cerrado que rebrota depois da queimada controlada"]),
    ("EM13CNT201", "Biologia", "EM", "Evolução e biodiversidade",
     "Analisar teorias evolutivas e a diversidade da vida.",
     ["Fóssil de peixe com nadadeiras fortes encontrado longe do mar atual",
      "Cachorro de raça selecionado por criadores e problemas de saúde herdados",
      "Mosquito que passa a picar durante o dia em bairro muito iluminado",
      "Semente levada pelo vento que coloniza terreno baldio da cidade"]),
    ("EF09CI09", "Biologia", "9º ano EF", "Hereditariedade",
     "Discutir hereditariedade e transmissão de características.",
     ["Cor dos olhos dos filhos de casal com olhos castanhos e avós claros",
      "Tipo sanguíneo do bebê e compatibilidade com o dos pais",
      "Planta de ervilha alta cruzada com baixa e altura da geração seguinte",
      "Doença rara na família e aconselhamento antes da gravidez"]),
    ("EM13CNT206", "Biologia", "EM", "Saúde e ambiente",
     "Discutir saúde, ambiente e qualidade de vida.",
     ["Água parada no pneu do quintal e criadouro do mosquito da dengue",
      "Fumaça de queimada na época seca e crises de asma no posto de saúde",
      "Horta comunitária no terreno vazio e alimentação das famílias do entorno",
      "Barulho constante da avenida e sono dos moradores dos prédios próximos"]),
    # Filosofia ------------------------------------------------------------
    ("EM13CHS402", "Filosofia", "EM", "Ideias filosóficas",
     "Analisar e criticar ideias filosóficas de diferentes tradições.",
     ["Mentira piedosa para proteger amigo e limite do dever de dizer a verdade",
      "Liberdade de escolher a profissão contra a expectativa da família",
      "Justiça na divisão de tarefas de casa entre irmãos de idades diferentes",
      "Felicidade prometida pela compra nova e tédio poucos dias depois"]),
    ("EM13CHS406", "Filosofia", "EM", "Verdade e conhecimento",
     "Analisar e criticar a compreensão de verdade e conhecimento.",
     ["Boato repetido no grupo da família até parecer fato confirmado",
      "Opinião de especialista contra experiência pessoal num debate de bairro",
      "Foto fora de contexto que muda o sentido de um acontecimento real",
      "Certeza dos sentidos enganada por ilusão de ótica no desenho"]),
    ("EM13CHS501", "Filosofia", "EM", "Ética e política",
     "Analisar fundamentos éticos e políticos da vida em sociedade.",
     ["Furar a fila do posto de saúde com justificativa de urgência pessoal",
      "Voto vendido por cesta básica e consequência para o bairro inteiro",
      "Denúncia anônima de irregularidade e proteção de quem denuncia",
      "Regra da escola que pune todos pela falta de um aluno só"]),
    ("EM13CHS601", "Filosofia", "EM", "Estética e cultura",
     "Analisar questões estéticas e culturais em diferentes contextos.",
     ["Grafite autorizado no muro da escola e pichação apagada no dia seguinte",
      "Música considerada barulho pelos pais e identidade pelos adolescentes",
      "Prédio antigo demolido para estacionamento e memória da rua perdida",
      "Filtro de foto que padroniza rostos e noção de beleza nas redes"]),
    # Sociologia -----------------------------------------------------------
    ("EM13CHS401", "Sociologia", "EM", "Grupos e classes sociais",
     "Identificar e analisar relações entre sujeitos, grupos e classes sociais.",
     ["Entregador de aplicativo sem vínculo e risco assumido sozinho no trânsito",
      "Moradores de condomínio fechado e trabalhadores que entram pela portaria de serviço",
      "Festa de formatura cara e alunos que desistem de participar do evento",
      "Time de várzea do bairro como espaço de pertencimento dos jovens"]),
    ("EM13CHS303", "Sociologia", "EM", "Trabalho e sociedade",
     "Debater trabalho, emprego e transformações sociais.",
     ["Caixa de supermercado substituído por autoatendimento e destino dos funcionários",
      "Trabalho remoto de programador e fronteira borrada com a vida doméstica",
      "Feirante que aceita pagamento por aplicativo e muda a relação com clientes",
      "Jovem aprendiz na oficina e primeira experiência de carteira assinada"]),
    ("EM13CHS302", "Sociologia", "EM", "Relações sociais e poder",
     "Analisar criticamente relações entre diferentes grupos sociais.",
     ["Associação de moradores que fala em nome de quem nunca foi ouvido",
      "Influenciador local que decide qual comércio do bairro fica famoso",
      "Conselho escolar com vagas para pais que quase nunca comparecem",
      "Grupo de mensagens do condomínio e regras criadas sem votação"]),
    ("EM13CHS404", "Sociologia", "EM", "Trabalho e desigualdade",
     "Identificar e discutir múltiplos aspectos do trabalho e da desigualdade.",
     ["Diarista que atravessa a cidade de ônibus antes do amanhecer",
      "Estágio não remunerado que só quem tem apoio familiar consegue aceitar",
      "Vendedor ambulante removido da calçada em operação de fiscalização",
      "Aposentado que volta a trabalhar para completar a renda do mês"]),
    # Literatura -----------------------------------------------------------
    ("EM13LGG601", "Literatura", "EM", "Leitura literária",
     "Apropriar-se do patrimônio literário e fruir textos literários.",
     ["Conto curto lido em voz alta e silêncio da turma no final inesperado",
      "Poema decorado na infância que ganha outro sentido na vida adulta",
      "Romance emprestado da biblioteca com anotações de leitores anteriores",
      "Cordel vendido na feira e rima que ajuda a memorizar a história"]),
    ("EM13LP48", "Literatura", "EM", "Literatura e sociedade",
     "Analisar relações entre literatura, sociedade e história.",
     ["Personagem retirante em romance e seca real que inspirou o autor",
      "Crônica de jornal sobre o bonde e costumes da cidade da época",
      "Poesia de protesto censurada e circulação clandestina entre estudantes",
      "Autora esquecida redescoberta por pesquisadoras um século depois"]),
    ("EF69LP49", "Literatura", "6º–9º EF", "Gêneros literários",
     "Ler e compreender gêneros literários diversos.",
     ["Fábula com animais falantes e moral que nem sempre combina com a história",
      "Lenda urbana contada no acampamento e medo que atravessa gerações",
      "Soneto de amor com palavras antigas traduzido para a fala de hoje",
      "História em quadrinhos sem balões e leitura só pelas imagens"]),
    ("EM13LGG602", "Literatura", "EM", "Produção literária",
     "Produzir textos literários e paródias com intencionalidade estética.",
     ["Paródia de poema famoso trocando o tema para a vida escolar atual",
      "Final alternativo para conto conhecido mantendo a voz do narrador",
      "Diário fictício de personagem secundário que quase não aparece no romance",
      "Poema concreto desenhado com palavras no formato do objeto descrito"]),
    # Conhecimentos Gerais -------------------------------------------------
    ("CG01", "Conhecimentos Gerais", "EM", "Conhecimento e mundo",
     "Valorizar e utilizar conhecimentos historicamente construídos.",
     ["Calendário de vacinação explicado para avós que desconfiam da campanha",
      "Previsão do tempo da televisão e decisão do agricultor de plantar",
      "Manual do eletrodoméstico lido antes do primeiro uso na cozinha",
      "Placa de obra pública e prazo prometido para entrega da ponte"]),
    ("CG07", "Conhecimentos Gerais", "EM", "Argumentação e cidadania",
     "Argumentar com base em fatos, dados e informações confiáveis.",
     ["Audiência pública sobre a praça e moradores defendendo usos diferentes",
      "Reclamação formal na ouvidoria com protocolo e prazo de resposta",
      "Debate na escola sobre merenda com dados de custo e nutrição",
      "Abaixo-assinado do bairro conferido assinatura por assinatura"]),
    ("CG10", "Conhecimentos Gerais", "EM", "Responsabilidade e cidadania",
     "Agir com autonomia, responsabilidade e respeito aos direitos humanos.",
     ["Achado de carteira na rua e entrega no balcão da loja próxima",
      "Coleta seletiva do prédio separada mesmo sem fiscalização do síndico",
      "Voluntariado no mutirão de limpeza do córrego do bairro",
      "Respeito ao lugar reservado no ônibus em horário de pico"]),
    ("EM13CHS301", "Conhecimentos Gerais", "EM", "Hábitos e práticas sociais",
     "Problematizar hábitos e práticas individuais e coletivos.",
     ["Desperdício de comida na cantina e campanha dos próprios alunos",
      "Celular na mesa durante o almoço de domingo em família",
      "Compra por impulso em liquidação relâmpago anunciada no aplicativo",
      "Economia de água no banho durante racionamento na cidade"]),
    # Informática ----------------------------------------------------------
    ("EM13LGG701", "Informática", "EM", "Cultura digital",
     "Explorar tecnologias digitais de informação e comunicação.",
     ["Senha repetida em vários sites e vazamento que compromete todas as contas",
      "Arquivo importante salvo só no celular perdido durante a viagem",
      "Atualização do aplicativo que muda os botões e confunde os usuários idosos",
      "Wi-fi público da praça e risco de acessar o banco conectado nele"]),
    ("EM13LGG702", "Informática", "EM", "Impactos da tecnologia",
     "Avaliar impactos das tecnologias digitais na vida social.",
     ["Entrega por aplicativo e restaurante pequeno dependente da taxa da plataforma",
      "Aula gravada assistida em velocidade dobrada na véspera da prova",
      "Mapa digital que manda o motorista por rua interditada pela obra",
      "Atendimento automático que não entende sotaque do cliente idoso"]),
    ("EM13LGG704", "Informática", "EM", "Uso crítico de tecnologias",
     "Apropriar-se criticamente das tecnologias digitais.",
     ["Vídeo manipulado de político compartilhado antes da checagem dos fatos",
      "Anúncio personalizado depois de conversa perto do celular desligado",
      "Termos de uso aceitos sem leitura e dados coletados pelo aplicativo gratuito",
      "Foto de criança postada pelos pais e exposição sem consentimento futuro"]),
    ("CG05", "Informática", "EM", "Cultura digital (competência geral 5)",
     "Compreender, utilizar e criar tecnologias digitais de forma crítica.",
     ["Planilha simples para controlar gastos da cantina da escola",
      "Formulário online de inscrição com campo obrigatório mal explicado",
      "Cópia de segurança das fotos da família em dois lugares diferentes",
      "Mensagem de golpe imitando o banco e sinais para reconhecer a fraude"]),
]

CODIGO_RE = re.compile(r"\b(?:EI\d{2}[A-Z]{2}\d{2}|EF\d{2}[A-Z]{2}\d{2}|EM13(?:[A-Z]{3}\d{3}|LP\d{2})|CG\d{2})\b")


def sem_acento(texto):
    t = unicodedata.normalize("NFKD", str(texto).lower())
    return "".join(c for c in t if not unicodedata.combining(c))


def slugificar(texto):
    s = re.sub(r"[^a-z0-9]+", "-", sem_acento(texto)).strip("-")
    return s[:90].strip("-")


# ---------------------------------------------------------------------------
# Normalização/semelhança: importa do verificador_tema.py do programinha
# quando ele está no repo (programa/verificador_tema.py); senão usa cópia
# interna com as MESMAS regras e limiares.
# ---------------------------------------------------------------------------
def _carregar_verificador():
    candidatos = [
        AQUI / "verificador_tema.py",
        AQUI / ".." / ".." / "programa" / "verificador_tema.py",
        AQUI / ".." / "programa" / "verificador_tema.py",
        Path.cwd() / "programa" / "verificador_tema.py",
    ]
    for caminho in candidatos:
        try:
            caminho = caminho.resolve()
            if caminho.is_file():
                spec = importlib.util.spec_from_file_location("verificador_tema", caminho)
                modulo = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(modulo)
                return modulo.norm_tokens, set(modulo.DISC), str(caminho)
        except Exception:
            continue
    return None, None, None


_NORM_EXT, _DISC_EXT, VERIFICADOR_USADO = _carregar_verificador()

_STOP = {"a", "o", "e", "de", "do", "da", "dos", "das", "em", "no", "na", "nos",
         "nas", "para", "com", "por", "ao", "aos", "um", "uma", "que", "se",
         "enem", "matematico", "10", "trilha", "trilhas", "passo", "guia",
         "tema", "the", "and", "of", "to", "in", "on", "for", "with"}
_SIN = {"present": "presente", "perfect": "perfeito", "passive": "passiva",
        "voice": "voz", "reported": "indireto", "speech": "discurso",
        "simple": "simples", "past": "passado", "future": "futuro",
        "continuous": "continuo", "modal": "modais", "verbs": "verbos",
        "verb": "verbo", "reading": "leitura", "writing": "escrita",
        "listening": "escuta", "conditional": "condicional",
        "question": "pergunta", "questions": "perguntas",
        "comparatives": "comparativos", "comparative": "comparativo",
        "superlatives": "superlativo", "superlative": "superlativo",
        "conditionals": "condicional", "relative": "relativas",
        "clauses": "oracoes", "clause": "oracao", "false": "falsos",
        "friends": "cognatos", "friend": "cognato", "gerund": "gerundio",
        "infinitive": "infinitivo", "articles": "artigos", "article": "artigo",
        "pronouns": "pronomes", "pronoun": "pronome",
        "prepositions": "preposicoes", "preposition": "preposicao",
        "quantifiers": "quantificadores", "cognates": "cognatos",
        "linking": "ligacao", "words": "palavras", "word": "palavra",
        "phrasal": "frasal", "tags": "etiquetas"}
_DISC = {"matematica", "portugues", "portugu", "ingles", "ingl", "quimica",
         "fisica", "historia", "geografia", "biologia", "filosofia",
         "sociologia", "literatura", "conhecimentos", "gerais",
         "informatica", "mat", "geometria", "algebra"}


def _norm_interno(texto):
    toks = []
    for w in re.split(r"[^a-z0-9]+", sem_acento(texto)):
        if not w or w in _STOP:
            continue
        w = _SIN.get(w, w)
        for suf in ("coes", "cao", "mente", "idades", "idade", "adores",
                    "adora", "ador", "ismo", "ista", "ivas", "iva", "ivos",
                    "ivo", "adas", "ada", "ados", "ado", "oes", "ao", "es", "s"):
            if len(w) > 5 and w.endswith(suf):
                w = w[:-len(suf)]
                break
        if w not in _STOP and len(w) > 2:
            toks.append(w)
    return toks


norm_tokens = _NORM_EXT or _norm_interno
DISC = _DISC_EXT or _DISC


def tokens_tema(texto):
    return {t for t in norm_tokens(texto) if t not in DISC}


class Bloqueio:
    """Índice invertido de temas proibidos (existentes + histórico).

    Mesma regra do verificador_tema.py: bloqueia se contenção >= 0,5
    (com pelo menos 2 tokens em comum, ou tema de 1 token), Jaccard >= 0,5
    ou razão textual >= 0,82. O índice só acelera: só compara com quem
    compartilha token.
    """

    def __init__(self):
        self.slugs = set()
        self.chaves = set()
        self.indice = defaultdict(list)   # token -> [(slug, frozenset tokens)]
        self.total = 0

    def adicionar(self, slug, titulo="", chave=""):
        # slug EXATO (sem truncar): histórico guarda todos os temas do
        # site/sitemap como eles são; alias slugificado pega candidato truncado
        slug = str(slug).strip().lower().strip("/")
        if not slug:
            return False
        if chave:
            self.chaves.add(chave)
        if slug in self.slugs:
            return False
        self.slugs.add(slug)
        self.slugs.add(slugificar(slug))
        toks = tokens_tema(slug)
        if titulo:
            toks = toks | tokens_tema(titulo)
        if toks:
            item = (slug, frozenset(toks))
            for t in toks:
                self.indice[t].append(item)
        self.total += 1
        return True

    def verificar(self, slug, titulo="", chave=""):
        """Retorna (bloqueado, motivo, mais_parecido, score)."""
        slug = str(slug).strip().lower().strip("/")
        if slug in self.slugs or slugificar(slug) in self.slugs:
            return True, "slug já existe no site/histórico", slug, 1.0
        if chave and chave in self.chaves:
            return True, "chave disciplina+código+objeto+recorte já foi gerada", slug, 1.0
        for texto in (slug, titulo):
            if not texto:
                continue
            novo = tokens_tema(texto)
            if not novo:
                return True, "tema vazio", "", 0.0
            candidatos = {}
            for t in novo:
                for eslug, etoks in self.indice.get(t, ()):  # só quem compartilha token
                    candidatos[eslug] = etoks
            texto_novo = " ".join(sorted(novo))
            melhor = (0.0, "", 0.0, 0.0, 0.0, 0, 0)
            for eslug, etoks in candidatos.items():
                inter = len(novo & etoks)
                if not inter:
                    continue
                cont = inter / min(len(novo), len(etoks))
                jac = inter / len(novo | etoks)
                raz = SequenceMatcher(None, texto_novo, " ".join(sorted(etoks))).ratio()
                score = max(cont, jac, raz)
                if score > melhor[0]:
                    melhor = (score, eslug, cont, jac, raz, inter, len(etoks))
            score, eslug, cont, jac, raz, inter, netoks = melhor
            bloqueado = ((cont >= 0.5 and (inter >= 2 or len(novo) == 1 or netoks == 1))
                         or jac >= 0.5 or raz >= 0.82)
            if bloqueado:
                motivo = (f"tema semelhante a existente/histórico {eslug} "
                          f"(contenção {cont:.2f}, jaccard {jac:.2f}, razão {raz:.2f})")
                return True, motivo, eslug, round(score, 3)
        return False, "", "", 0.0


# ---------------------------------------------------------------------------
# Leitura das fontes de temas proibidos
# ---------------------------------------------------------------------------
def slugs_de_temas_existentes(caminho):
    """Lê temas-existentes.md (linhas '- slug') ou qualquer .md/.txt de slugs."""
    slugs = []
    for linha in Path(caminho).read_text(encoding="utf-8", errors="ignore").splitlines():
        m = re.match(r"\s*[-*]\s+`?([a-z0-9][a-z0-9\-]{2,})`?\s*$", linha.strip())
        if m:
            slugs.append(m.group(1))
    return slugs


def slugs_de_sitemap(caminho):
    xml = Path(caminho).read_text(encoding="utf-8", errors="ignore")
    slugs = []
    for loc in re.findall(r"<loc>([^<]+)</loc>", xml):
        m = re.search(r"/projetos/B/(.+)$", loc.strip())
        if m:
            slugs.append(m.group(1).strip("/"))
    return slugs


def carregar_historico(caminho):
    caminho = Path(caminho)
    if not caminho.is_file():
        return []
    dados = json.loads(caminho.read_text(encoding="utf-8"))
    if isinstance(dados, dict):
        dados = dados.get("temas", [])
    return [d for d in dados if isinstance(d, dict) and d.get("slug")]


def salvar_historico(caminho, registros):
    caminho = Path(caminho)
    caminho.parent.mkdir(parents=True, exist_ok=True)
    # ordena por slug p/ diff estável; escrita atômica via arquivo temporário
    registros = sorted(registros, key=lambda r: r["slug"])
    tmp = caminho.with_suffix(caminho.suffix + ".tmp")
    # um registro por linha: arquivo menor e diff limpo no GitHub
    linhas = ",\n".join(json.dumps(r, ensure_ascii=False, sort_keys=True)
                         for r in registros)
    tmp.write_text("[\n" + linhas + "\n]\n", encoding="utf-8")
    tmp.replace(caminho)


def chave_anti_repeticao(disciplina, codigo, objeto, recorte):
    base = "|".join(sem_acento(x).strip() for x in (disciplina, codigo, objeto, recorte))
    return hashlib.sha256(base.encode("utf-8")).hexdigest()[:16]


# ---------------------------------------------------------------------------
# Leitura de habilidades externas (JSON / MD / CSV)
# ---------------------------------------------------------------------------
def habilidades_externas(caminho):
    caminho = Path(caminho)
    texto = caminho.read_text(encoding="utf-8", errors="ignore")
    saida = []
    if caminho.suffix.lower() == ".json":
        for item in json.loads(texto):
            saida.append((
                item["codigo"], item["disciplina"], item.get("ano", "EM"),
                item.get("objeto", ""), item.get("habilidade", ""),
                list(item.get("variantes") or item.get("recortes") or []),
            ))
    elif caminho.suffix.lower() == ".csv":
        for linha in csv.DictReader(texto.splitlines()):
            variantes = [v.strip() for v in (linha.get("variantes") or "").split(";") if v.strip()]
            saida.append((linha["codigo"], linha["disciplina"], linha.get("ano", "EM"),
                          linha.get("objeto", ""), linha.get("habilidade", ""), variantes))
    else:  # MD/TXT: linhas "CODIGO | Disciplina | Ano | Objeto | variante; variante"
        for linha in texto.splitlines():
            m = CODIGO_RE.search(linha)
            if not m or "|" not in linha:
                continue
            partes = [p.strip() for p in linha.strip(" |-").split("|")]
            if len(partes) >= 5:
                variantes = [v.strip() for v in partes[4].split(";") if v.strip()]
                saida.append((m.group(0), partes[1], partes[2], partes[3], "", variantes))
    return [h for h in saida if h[5]]


# ---------------------------------------------------------------------------
# Geração
# ---------------------------------------------------------------------------
def gerar(quantidade, disciplina=None, codigo=None, ano=None, bloqueio=None,
          catalogo=None, semente=19):
    bloqueio = bloqueio or Bloqueio()
    catalogo = list(catalogo if catalogo is not None else CATALOGO)
    if disciplina:
        alvo = sem_acento(disciplina)
        catalogo = [h for h in catalogo if sem_acento(h[1]) == alvo]
    if codigo:
        catalogo = [h for h in catalogo if h[0].upper() == codigo.upper()]
    if ano:
        catalogo = [h for h in catalogo if ano.lower() in h[2].lower()]

    candidatos = []
    for cod, disc, ano_h, objeto, habilidade, variantes in catalogo:
        for recorte in variantes:
            candidatos.append((cod, disc, ano_h, objeto, habilidade, recorte))
    # ordem determinística embaralhada: mesma semente = mesma lista;
    # histórico diferente = temas diferentes (os já gerados estão bloqueados)
    random.Random(semente).shuffle(candidatos)
    # intercala disciplinas p/ lista mista não vir de uma matéria só
    if not disciplina:
        por_disc = defaultdict(list)
        for c in candidatos:
            por_disc[c[1]].append(c)
        candidatos = []
        while any(por_disc.values()):
            for disc in DISCIPLINAS_13:
                if por_disc.get(disc):
                    candidatos.append(por_disc[disc].pop(0))

    aprovados, barrados = [], []
    tentados = set()
    por_disciplina = defaultdict(int)
    # rodadas: 1º no máximo 1 por disciplina, depois 2, 3... (lista mista
    # cobre as 13 antes de repetir matéria; com filtro, rodada não limita)
    rodada = 1
    while len(aprovados) < quantidade and len(tentados) < len(candidatos):
        avancou = False
        for cod, disc, ano_h, objeto, habilidade, recorte in candidatos:
            if len(aprovados) >= quantidade:
                break
            slug = slugificar(recorte) + "-no-enem"
            if slug in tentados:
                continue
            if not disciplina and por_disciplina[disc] >= rodada:
                continue
            tentados.add(slug)
            avancou = True
            tema = recorte[0].upper() + recorte[1:]
            chave = chave_anti_repeticao(disc, cod, objeto, recorte)
            bloqueado, motivo, parecido, score = bloqueio.verificar(slug, tema, chave)
            if bloqueado:
                barrados.append({"tema": tema, "slug": slug, "codigo_bncc": cod,
                                 "disciplina": disc, "motivo": motivo})
                continue
            registro = {
                "tema": tema, "slug": slug, "disciplina": disc,
                "codigo_bncc": cod, "ano": ano_h, "objeto": objeto,
                "habilidade_resumo": habilidade, "recorte": recorte,
                "chave_anti_repeticao": chave,
            }
            aprovados.append(registro)
            por_disciplina[disc] += 1
            bloqueio.adicionar(slug, tema, chave)  # não repete na própria lista
        rodada += 1
        if not avancou and rodada > len(candidatos):
            break
    return aprovados, barrados


def formatar_md(aprovados, barrados, fontes):
    linhas = ["# Temas novos gerados a partir da BNCC — lista pronta", "",
              f"Gerados: {len(aprovados)} · Barrados por repetição/semelhança "
              f"nesta rodada: {len(barrados)} · Conferido contra: {fontes}", "",
              "| # | Disciplina | Código BNCC | Ano | Tema | Slug sugerido |",
              "|---|---|---|---|---|---|"]
    for i, r in enumerate(aprovados, 1):
        linhas.append(f"| {i} | {r['disciplina']} | {r['codigo_bncc']} | {r['ano']} "
                      f"| {r['tema']} | `{r['slug']}` |")
    linhas += ["", "Regra: tema igual/semelhante a existente ou ao histórico não entra. "
               "Antes de produzir o JSON, conferir o texto oficial da habilidade pelo código."]
    return "\n".join(linhas) + "\n"


# ---------------------------------------------------------------------------
# Autoteste rigoroso
# ---------------------------------------------------------------------------
def autoteste():
    import tempfile
    falhas = []

    def conferir(nome, condicao, detalhe=""):
        print(("OK   " if condicao else "FALHA") + f" {nome}" + (f" — {detalhe}" if detalhe else ""))
        if not condicao:
            falhas.append(nome)

    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        # fontes falsas: listagem + sitemap + histórico com tema já entregue
        (tmp / "temas-existentes.md").write_text(
            "# existentes\n- inflacao-acumulada-em-doze-meses-e-perda-do-poder-de-compra-do-salario-minimo-no-enem\n"
            "- romantismo-no-enem\n", encoding="utf-8")
        (tmp / "sitemap.xml").write_text(
            "<urlset><url><loc>https://www.matematico10.com.br/projetos/B/romantismo-no-enem</loc></url>"
            "<url><loc>https://www.matematico10.com.br/projetos/B/guerra-fria-no-enem</loc></url></urlset>",
            encoding="utf-8")
        historico = tmp / "historico.json"
        salvar_historico(historico, [{"slug": "tarifa-de-corrida-por-aplicativo-com-bandeirada-e-preco-por-quilometro-rodado-no-enem",
                                      "origem": "gerado", "codigo_bncc": "EM13MAT102"}])

        def montar_bloqueio():
            b = Bloqueio()
            for s in slugs_de_temas_existentes(tmp / "temas-existentes.md"):
                b.adicionar(s)
            for s in slugs_de_sitemap(tmp / "sitemap.xml"):
                b.adicionar(s)
            for r in carregar_historico(historico):
                b.adicionar(r["slug"], r.get("tema", ""), r.get("chave_anti_repeticao", ""))
            return b

        b = montar_bloqueio()
        conferir("lê temas-existentes.md", "romantismo-no-enem" in b.slugs)
        conferir("lê sitemap.xml", "guerra-fria-no-enem" in b.slugs)
        conferir("lê histórico", any("tarifa-de-corrida" in s for s in b.slugs))
        conferir("bloqueia slug igual", b.verificar("romantismo-no-enem", "Romantismo")[0])
        conferir("bloqueia tema semelhante (mesmo recorte, título mexido)",
                 b.verificar("inflacao-e-perda-do-poder-de-compra-no-enem",
                             "Inflação e perda do poder de compra")[0])
        conferir("bloqueia tema já gerado no histórico",
                 b.verificar("tarifa-de-corrida-por-aplicativo-no-enem",
                             "Tarifa de corrida por aplicativo")[0])
        conferir("libera tema realmente novo",
                 not b.verificar("horta-escolar-e-medidas-de-canteiro-no-enem",
                                 "Horta escolar e medidas de canteiro")[0])

        # geração: quantidade, disciplina, sem repetir entre si nem com fontes
        aprovados, barrados = gerar(13, bloqueio=montar_bloqueio())
        conferir("gera 13 temas", len(aprovados) == 13, f"gerou {len(aprovados)}")
        conferir("13 disciplinas representadas",
                 len({r['disciplina'] for r in aprovados}) == 13,
                 str(sorted({r['disciplina'] for r in aprovados})))
        conferir("sem slug repetido na lista",
                 len({r['slug'] for r in aprovados}) == len(aprovados))
        conferir("todo tema tem código BNCC válido",
                 all(CODIGO_RE.fullmatch(r['codigo_bncc']) for r in aprovados))
        b2 = montar_bloqueio()
        conferir("nenhum gerado colide com existente/histórico",
                 all(not b2.verificar(r['slug'], r['tema'], r['chave_anti_repeticao'])[0]
                     for r in aprovados))

        # histórico: registrar e rodar de novo = temas diferentes, nunca repete
        registros = carregar_historico(historico)
        registros += [{**r, "origem": "gerado", "data": str(date.today())} for r in aprovados]
        salvar_historico(historico, registros)
        aprovados2, _ = gerar(13, bloqueio=montar_bloqueio())
        conferir("2ª rodada gera outros 13", len(aprovados2) == 13)
        conferir("2ª rodada não repete a 1ª",
                 not ({r['slug'] for r in aprovados} & {r['slug'] for r in aprovados2}))

        # semear histórico com todos os existentes do site/sitemap
        registros = carregar_historico(historico)
        ja = {r["slug"] for r in registros}
        for s in slugs_de_temas_existentes(tmp / "temas-existentes.md") + slugs_de_sitemap(tmp / "sitemap.xml"):
            if s not in ja:
                registros.append({"slug": s, "origem": "site/sitemap"})
                ja.add(s)
        salvar_historico(historico, registros)
        conferir("histórico semeado com existentes do site",
                 {"romantismo-no-enem", "guerra-fria-no-enem"} <=
                 {r["slug"] for r in carregar_historico(historico)})

        # filtros e formato
        so_mat, _ = gerar(5, disciplina="Matemática", bloqueio=montar_bloqueio())
        conferir("filtro por disciplina", len(so_mat) == 5 and
                 all(r['disciplina'] == "Matemática" for r in so_mat))
        so_cod, _ = gerar(3, codigo="EM13MAT101", bloqueio=montar_bloqueio())
        conferir("filtro por código BNCC", len(so_cod) == 3 and
                 all(r['codigo_bncc'] == "EM13MAT101" for r in so_cod))
        conferir("saída JSON válida", bool(json.loads(json.dumps(aprovados))))
        conferir("saída MD com tabela", "| Código BNCC |" in formatar_md(aprovados, barrados, "teste"))

    print(f"\nAUTOTESTE: {'PASSOU' if not falhas else 'FALHOU: ' + ', '.join(falhas)}")
    return 0 if not falhas else 1


# ---------------------------------------------------------------------------
def main(argv=None):
    p = argparse.ArgumentParser(description="Gera temas novos a partir dos códigos da BNCC, sem repetir.")
    p.add_argument("--quantidade", type=int, default=10)
    p.add_argument("--disciplina", help="uma das 13 da Central de Estudos")
    p.add_argument("--codigo", help="código BNCC, ex.: EM13MAT101")
    p.add_argument("--ano", help="ano/série alvo, ex.: EM, 7º ano EF")
    p.add_argument("--habilidades", help="arquivo externo JSON/MD/CSV de habilidades")
    p.add_argument("--temas-existentes", action="append", default=[],
                   help="temas-existentes.md (pode repetir)")
    p.add_argument("--sitemap", action="append", default=[],
                   help="sitemap.xml do site (pode repetir)")
    p.add_argument("--historico", default=str(HISTORICO_PADRAO),
                   help="histórico permanente de temas já gerados/existentes")
    p.add_argument("--sem-registrar", action="store_true",
                   help="não grava os gerados no histórico (só simula)")
    p.add_argument("--semear-historico", action="store_true",
                   help="importa todos os temas existentes (listagem+sitemap) para o histórico")
    p.add_argument("--formato", choices=["md", "json"], default="md")
    p.add_argument("--saida", help="arquivo de saída da lista pronta")
    p.add_argument("--semente", type=int, default=19)
    p.add_argument("--autoteste", action="store_true")
    args = p.parse_args(argv)

    if args.autoteste:
        return autoteste()

    # fontes padrão quando existirem ao lado / no repo
    temas_existentes = list(args.temas_existentes)
    sitemaps = list(args.sitemap)
    if not temas_existentes:
        for cand in (AQUI / "temas-existentes.md",
                     AQUI / ".." / ".." / "programa" / "temas-existentes.md"):
            if cand.is_file():
                temas_existentes.append(str(cand))
                break
    if not sitemaps:
        for cand in (AQUI / ".." / ".." / "sitemap.xml", AQUI / "sitemap.xml"):
            if cand.is_file():
                sitemaps.append(str(cand))
                break

    historico = carregar_historico(args.historico)
    slugs_existentes = []
    for caminho in temas_existentes:
        slugs_existentes += slugs_de_temas_existentes(caminho)
    for caminho in sitemaps:
        slugs_existentes += slugs_de_sitemap(caminho)

    if args.semear_historico:
        ja = {r["slug"] for r in historico}
        novos = 0
        for slug in slugs_existentes:
            slug = str(slug).strip().lower().strip("/")  # exato, sem truncar
            if slug and slug not in ja:
                historico.append({"slug": slug, "origem": "site/sitemap",
                                  "data": str(date.today())})
                ja.add(slug)
                novos += 1
        salvar_historico(args.historico, historico)
        print(f"Histórico semeado: +{novos} temas existentes do site/sitemap; "
              f"total no histórico: {len(historico)} ({args.historico})",
              file=sys.stderr)
        if args.quantidade <= 0:
            return 0

    bloqueio = Bloqueio()
    for slug in slugs_existentes:
        bloqueio.adicionar(slug)
    for r in historico:
        bloqueio.adicionar(r["slug"], r.get("tema", ""), r.get("chave_anti_repeticao", ""))

    catalogo = list(CATALOGO)
    if args.habilidades:
        catalogo += habilidades_externas(args.habilidades)

    aprovados, barrados = gerar(args.quantidade, args.disciplina, args.codigo,
                                args.ano, bloqueio, catalogo, args.semente)
    fontes = (f"{len(set(slugs_existentes))} temas existentes (listagem/sitemap) + "
              f"{len(historico)} no histórico"
              + (f" · verificador: {VERIFICADOR_USADO}" if VERIFICADOR_USADO
                 else " · verificador: regra interna idêntica à do verificador_tema.py"))
    if args.formato == "json":
        saida = json.dumps({"gerados": aprovados, "barrados": barrados,
                            "conferido_contra": fontes},
                           ensure_ascii=False, indent=2) + "\n"
    else:
        saida = formatar_md(aprovados, barrados, fontes)

    if args.saida:
        Path(args.saida).write_text(saida, encoding="utf-8")
        print(f"Lista pronta em {args.saida}: {len(aprovados)} temas, "
              f"{len(barrados)} barrados por repetição/semelhança.", file=sys.stderr)
    else:
        sys.stdout.write(saida)

    if aprovados and not args.sem_registrar:
        historico += [{**r, "origem": "gerado", "data": str(date.today())}
                      for r in aprovados]
        salvar_historico(args.historico, historico)
        print(f"Histórico atualizado: {len(historico)} temas registrados "
              f"({args.historico}). Rodar de novo não repete estes.",
              file=sys.stderr)
    if len(aprovados) < args.quantidade:
        print(f"ATENÇÃO: só {len(aprovados)}/{args.quantidade} temas novos "
              f"no catálogo para esse filtro; amplie variantes/habilidades.",
              file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
