#!/usr/bin/env python3
"""Verificador de tema por SEMELHANÇA (não só igual).
Compara slug+título do JSON com temas das trilhas existentes no sitemap.
Normaliza: acento, stopwords, radical leve, sinônimos EN->PT.
Bloqueia se contenção>=0.5 ou Jaccard>=0.5 ou razão textual>=0.82."""
import re, unicodedata
from difflib import SequenceMatcher
STOP={'a','o','e','de','do','da','dos','das','em','no','na','nos','nas','para','com','por','ao','aos','um','uma','que','se','enem','matematico','10','trilha','trilhas','passo','guia','tema','the','and','of','to','in','on','for','with'}
SIN={'present':'presente','perfect':'perfeito','passive':'passiva','voice':'voz','reported':'indireto','speech':'discurso','simple':'simples','past':'passado','future':'futuro','continuous':'continuo','modal':'modais','verbs':'verbos','verb':'verbo','linking':'ligacao','words':'palavras','word':'palavra','cognates':'cognatos','reading':'leitura','writing':'escrita','listening':'escuta','phrasal':'frasal','conditional':'condicional','question':'pergunta','questions':'perguntas','tags':'etiquetas','reported-speech':'discurso-indireto','comparatives':'comparativos','comparative':'comparativo','superlatives':'superlativo','superlative':'superlativo','conditionals':'condicional','conditional':'condicional','relative':'relativas','clauses':'oracoes','clause':'oracao','false':'falsos','friends':'cognatos','friend':'cognato','gerund':'gerundio','infinitive':'infinitivo','articles':'artigos','article':'artigo','pronouns':'pronomes','pronoun':'pronome','prepositions':'preposicoes','preposition':'preposicao','quantifiers':'quantificadores'}
DISC={'matematica','portugues','portugu','ingles','ingl','quimica','fisica','historia','geografia','biologia','filosofia','sociologia','literatura','conhecimentos','gerais','informatica','mat','geometria','algebra'}
def norm_tokens(texto):
    t=unicodedata.normalize('NFKD',str(texto).lower())
    t=''.join(c for c in t if not unicodedata.combining(c))
    toks=[]
    for w in re.split(r'[^a-z0-9]+',t):
        if not w or w in STOP: continue
        w=SIN.get(w,w)
        for suf in ('coes','cao','mente','idades','idade','adores','adora','ador','ismo','ista','ivas','iva','ivos','ivo','adas','ada','ados','ado','oes','ao','es','s'):
            if len(w)>5 and w.endswith(suf): w=w[:-len(suf)]; break
        if w not in STOP and len(w)>2: toks.append(w)
    return toks
def temas_existentes(sitemap_xml):
    temas=[]
    for loc in re.findall(r'<loc>([^<]+)</loc>',sitemap_xml):
        m=re.search(r'/projetos/B/(.+)$',loc)
        if not m: continue
        slug=m.group(1).strip('/')
        toks=norm_tokens(slug)
        toks=[t for t in toks if t not in DISC]
        if toks: temas.append((slug,set(toks),' '.join(toks)))
    return temas
def verificar_tema(slug,titulo,sitemap_xml,temas=None):
    """Retorna (bloqueado, motivo, mais_parecido, score)."""
    # slug e título separados: título longo não dilui tema do slug
    r1=_verificar(set(norm_tokens(slug)),temas,sitemap_xml)
    if r1[0]: return r1
    return _verificar(set(norm_tokens(titulo)),temas,sitemap_xml)
def _verificar(novo,temas,sitemap_xml):
    novo={t for t in novo if t not in DISC}
    if not novo: return (True,'tema vazio','',0.0)
    texto=' '.join(sorted(novo)); melhor=(0.0,'',0.0,0.0,0.0,0,0)
    for eslug,etoks,etexto in (temas if temas is not None else temas_existentes(sitemap_xml)):
        if not etoks: continue
        inter=len(novo&etoks)
        if not inter: continue
        cont=inter/min(len(novo),len(etoks)); jac=inter/len(novo|etoks)
        raz=SequenceMatcher(None,texto,' '.join(sorted(etoks))).ratio()
        score=max(cont,jac,raz)
        if score>melhor[0]: melhor=(score,eslug,cont,jac,raz,inter,len(etoks))
    score,eslug,cont,jac,raz,inter,netoks=melhor
    bloqueado=(cont>=0.5 and (inter>=2 or len(novo)==1 or netoks==1)) or jac>=0.5 or raz>=0.82
    motivo=(f'tema semelhante a trilha existente {eslug} (contenção {cont:.2f}, jaccard {jac:.2f}, razão {raz:.2f})' if bloqueado else '')
    return (bloqueado,motivo,eslug,round(score,3))
if __name__=="__main__":
    # Uso à parte (NÃO integrado ao programa de publicação):
    #   python3 verificador_tema.py sitemap.xml arquivo.json [outro.json ...]
    #   python3 verificador_tema.py sitemap.xml --slug meu-slug --titulo "Meu título"
    # Sai com código 1 se algum tema for barrado (igual/parecido com o site), 0 se todos passarem.
    import sys,pathlib,json
    args=sys.argv[1:]
    if not args:
        print(__doc__); raise SystemExit(2)
    sm=pathlib.Path(args[0]).read_text(encoding="utf-8"); temas=temas_existentes(sm)
    barrado=False
    if "--slug" in args:
        slug=args[args.index("--slug")+1]
        titulo=args[args.index("--titulo")+1] if "--titulo" in args else slug
        r=verificar_tema(slug,titulo,sm,temas); print(slug,r); barrado=r[0]
    else:
        for a in args[1:]:
            d=json.loads(pathlib.Path(a).read_text(encoding="utf-8"))
            r=verificar_tema(d.get("slug",""),d.get("titulo",""),sm,temas)
            print(a,r); barrado=barrado or r[0]
    raise SystemExit(1 if barrado else 0)
