#!/usr/bin/env python3
"""Fontes de referencias reais p/ corretor (Paulo 2026-12-29: "ache todos").

Antes: so Crossref, sequencial, sleep 0.35/query, 16 threads -> 429 e ~6s/query.
Agora: fontes gratis sem chave em paralelo + cache disco por query + limite
de concorrencia e cooldown 429 por fonte. Sem duplicar: dedup por DOI aqui,
UNIQUE(slug,code) no indice Cloudflare segue igual.

Fontes (testadas 2026-12-29 22:02 -03):
- Crossref        api.crossref.org        200, mas 429 sob 16 threads
- Europe PMC      ebi.ac.uk/europepmc     200 ~1.4s
- DOAJ            doaj.org/api            200 ~1.0s
- OpenAIRE        api.openaire.eu         200 ~2.0s
- PubMed          eutils.ncbi.nlm.nih.gov 200 ~1.0s (esearch+esummary)
- ERIC            api.ies.ed.gov/eric     200 ~2.2s
- INSPIRE-HEP     inspirehep.net/api      200 ~2.5s (Physics)
- arXiv           export.arxiv.org        200 ~12s, 1 req/3s: so fallback
- OpenAlex        api.openalex.org        429 sem chave (orcamento IP, reset
                                          04:21 UTC): cooldown, volta sozinho;
                                          chave gratis do Paulo destrava
- Semantic Scholar api.semanticscholar.org 429 sem chave (IP compartilhado):
                                          cooldown; chave gratis destrava
- DataCite timeout 20s, dblp anti-bot 202, CORE 429 sem chave, SciELO
  articlemeta 404, Google Scholar sem API oficial: fora.
v2 2026-12-29 22:46 -03 (Paulo: muitas fontes, 36 frentes, nao bater limite):
+ HAL, PLOS, CORE, GBIF Literature, zbMATH Open, DataCite, OSTI, Open
Library (todas grátis sem chave, testadas ao vivo; CORE 429 apos poucas
consultas sem chave -> pacing 2s/concorrencia 1/cooldown longo). Fora com
prova: Fatcat/IA Scholar (verify/sem resposta), OSF (sem busca por tema),
NASA NTRS/USGS/dblp/ChemRxiv direto/SciELO/Redalyc (403/bot/404), Archive.org
(qualidade lixo), OpenCitations/Wikidata (sem referencia completa por tema),
BASE/Lens/Europeana (chave/IP). Arquitetura: subconjunto rotativo de 4
fontes por consulta (round-robin global), fallback p/ proximos subconjuntos
e queries so se faltar candidato util; pacing (intervalo minimo) +
concorrencia por fonte; cooldown 429/403/5xx com Retry-After; cache memoria
+ sqlite compartilhado; dedup DOI/url. Fonte nova so entra com database
reconhecido (alias editora/revista/indice ou prefixo DOI do registrante);
sem alias reconhecido, descarta (nao inventa).
database = alias reconhecido da editora quando da, senao o indice onde a
referencia foi achada (europe pmc/doaj/pubmed/eric/arxiv/openalex/...),
todos na theoretical-base-sources.json. Referencia sempre real, DOI real
(ou url limpa ERIC/arXiv), titulo no tema conferido pelo gate depois.
"""
import json, re, sqlite3, threading, time, urllib.parse, urllib.request, urllib.error
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).parent
CACHE_DB = HERE / "fontes-cache.db"
import os
MAILTO = os.environ.get("TOP0_MAILTO", "seu-email@exemplo.com")
UA = {"User-Agent": f"DragonflyCorrecao/1.0 (mailto:{MAILTO})"}

PUB_ALIAS = [
    ("informa", "taylor francis"), ("taylor", "taylor francis"),
    ("sage publications", "sage journals"), ("sage", "sage journals"),
    ("springer science", "springer"), ("springer", "springer"),
    ("elsevier", "elsevier"), ("wiley", "wiley"), ("frontiers", "frontiers"),
    ("oxford university press", "oxford academic"), ("oxford", "oxford academic"),
    ("cambridge university press", "cambridge university press"),
    ("cambridge", "cambridge university press"),
    ("public library of science", "plos one"), ("plos", "plos one"),
    ("american chemical society", "acs publications"),
    ("royal society of chemistry", "royal society of chemistry"),
    ("institute of electrical", "ieee xplore"), ("ieee", "ieee xplore"),
    ("association for computing machinery", "acm digital library"),
    ("iop publishing", "iop publishing"),
    ("american physical society", "aps physical review"),
    ("copernicus", "copernicus publications"),
    ("annual reviews", "annual reviews"), ("project muse", "project muse"),
    ("jstor", "jstor"), ("scielo", "scielo"),
    ("bio med central", "biomed central"), ("biomed central", "biomed central"),
    ("elife", "elife"),
    ("american mathematical society", "american mathematical society"),
    ("society for industrial", "siam"),
    ("american geophysical union", "agu publications"),
    ("aip publishing", "aip publishing"),
    ("american institute of physics", "aip publishing"),
    ("nature", "nature"), ("mdpi", "mdpi"), ("oecd", "oecd"),
    ("unesco", "unesco"), ("world bank", "world bank"),
]
SRC_ALIAS = ["games and culture", "annual review of sociology",
             "scientific reports", "nature communications", "plos one",
             "frontiers in", "sage journals", "oxford academic",
             "cambridge core", "project muse",
             "stanford encyclopedia of philosophy",
             "internet encyclopedia of philosophy"]

DOI_PREFIX_ALIAS = {
    "10.1016": "elsevier", "10.1007": "springer", "10.1038": "nature",
    "10.1111": "wiley", "10.1002": "wiley", "10.1080": "taylor francis",
    "10.1177": "sage journals", "10.1093": "oxford academic",
    "10.1017": "cambridge university press", "10.1371": "plos one",
    "10.3389": "frontiers", "10.1021": "acs publications",
    "10.1039": "royal society of chemistry", "10.1088": "iop publishing",
    "10.1103": "aps physical review", "10.1063": "aip publishing",
    "10.1109": "ieee xplore", "10.1145": "acm digital library",
    "10.5194": "copernicus publications", "10.1029": "agu publications",
    "10.48550": "arxiv", "10.1101": "biorxiv", "10.31223": "eartharxiv",
    "10.1090": "american mathematical society", "10.1137": "siam",
    "10.2307": "jstor", "10.1353": "project muse", "10.1590": "scielo",
    "10.1186": "biomed central", "10.7554": "elife",
    "10.1146": "annual reviews", "10.1126": "science",
    "10.1073": "pnas", "10.1016/j.cell": "cell",
}
def alias_doi(doi, publisher="", source="", fallback=""):
    a = alias(publisher, source, "")
    if a:
        return a
    d = (doi or "").lower().replace("https://doi.org/", "")
    for pref in sorted(DOI_PREFIX_ALIAS, key=len, reverse=True):
        if d.startswith(pref + "/") or d.startswith(pref):
            return DOI_PREFIX_ALIAS[pref]
    return fallback

# limite de concorrencia por fonte (nao estourar nenhuma)
SEM = {k: threading.Semaphore(n) for k, n in {
    "crossref": 3, "europepmc": 3, "doaj": 3, "openaire": 2, "pubmed": 3,
    "eric": 2, "inspire": 2, "arxiv": 1, "openalex": 2, "semantic": 1,
    "hal": 3, "plos": 3, "core": 1, "gbif": 2, "zbmath": 2,
    "datacite": 2, "osti": 2, "openlibrary": 2}.items()}
# intervalo minimo entre inicios de consulta por fonte (s)
PACE = {"crossref": 0.34, "europepmc": 0.25, "doaj": 0.25, "openaire": 0.5,
        "pubmed": 0.34, "eric": 0.5, "inspire": 0.5, "arxiv": 3.0,
        "openalex": 0.5, "semantic": 1.0, "hal": 0.34, "plos": 0.34,
        "core": 2.0, "gbif": 0.34, "zbmath": 0.5, "datacite": 0.5,
        "osti": 0.5, "openlibrary": 0.5}
_PACE_LOCK = threading.Lock()
_PACE_LAST = {}
def _pace(fonte):
    with _PACE_LOCK:
        start = max(time.time(), _PACE_LAST.get(fonte, 0) + PACE.get(fonte, 0.5))
        _PACE_LAST[fonte] = start
    wait = start - time.time()
    if wait > 0:
        time.sleep(wait)
COOLDOWN = {}          # fonte -> epoch ate quando nao chamar (429)
CD_LOCK = threading.Lock()
ARXIV_LAST = [0.0]
STATS = {}
ST_LOCK = threading.Lock()

def _stat(fonte, ok):
    with ST_LOCK:
        s = STATS.setdefault(fonte, {"ok": 0, "erro": 0, "cache": 0})
        s["ok" if ok else "erro"] += 1

def alias(publisher, source, fallback):
    pub = (publisher or "").lower()
    for k, v in PUB_ALIAS:
        if k in pub:
            return v
    src = (source or "").lower()
    for a in SRC_ALIAS:
        if a in src:
            return a
    return fallback

def mkref(authors, year, title, source, doi, database, url=None):
    title = (title or "").strip().rstrip(".")
    authors = [a.strip() for a in (authors or []) if a and a.strip()]
    if not (title and authors and source and year):
        return None
    try:
        year = int(str(year)[:4])
    except Exception:
        return None
    if not (1900 <= year <= 2026):
        return None
    if len(authors) > 4:
        authors = authors[:4] + ["et al."]
    r = {"authors": "; ".join(authors), "year": year, "title": title,
         "source": str(source).strip(), "database": database}
    doi = (doi or "").strip().replace("https://doi.org/", "")
    if doi and re.fullmatch(r"10\.\d{4,9}/[A-Za-z0-9._;()/:+-]+", doi):
        r["doi"] = doi
        r["source_site"] = "https://doi.org/" + doi
    elif url:
        r["url"] = url
        r["source_site"] = url
    else:
        return None
    return r

def fetch(url, timeout=15):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()

def fetch_json(url, timeout=15):
    return json.loads(fetch(url, timeout))

# ---------- cache disco (query repetida entre papers nao chama rede) ----------
_cache_lock = threading.Lock()
_mem_cache = {}
def _cache_conn():
    c = sqlite3.connect(CACHE_DB, timeout=30)
    c.execute("CREATE TABLE IF NOT EXISTS q (k TEXT PRIMARY KEY, v TEXT, ts REAL)")
    return c

def cache_get(key):
    hit = _mem_cache.get(key)
    if hit is not None:
        return hit
    try:
        with _cache_lock:
            c = _cache_conn()
            row = c.execute("SELECT v FROM q WHERE k=?", (key,)).fetchone()
            c.close()
        refs = json.loads(row[0]) if row else None
        if refs is not None:
            _mem_cache[key] = refs
        return refs
    except Exception:
        return None

def cache_put(key, refs):
    if not refs:
        return
    _mem_cache[key] = refs
    try:
        with _cache_lock:
            c = _cache_conn()
            c.execute("INSERT OR REPLACE INTO q VALUES (?,?,?)",
                      (key, json.dumps(refs), time.time()))
            c.commit(); c.close()
    except Exception:
        pass

# ---------- fontes ----------
def f_crossref(query, rows=30):
    q = urllib.parse.urlencode({"query.bibliographic": query, "rows": rows,
        "select": "DOI,title,author,published,container-title,publisher,type",
        "mailto": MAILTO})
    d = fetch_json(f"https://api.crossref.org/works?{q}")
    out = []
    for it in d["message"]["items"]:
        year = None
        for k in ("published", "published-print", "published-online", "issued"):
            try:
                year = it[k]["date-parts"][0][0]; break
            except Exception:
                pass
        authors = []
        for au in it.get("author", []):
            fam, given = au.get("family", "").strip(), au.get("given", "").strip()
            if fam:
                authors.append(f"{fam}, {given[0]}." if given else fam)
        source = (it.get("container-title") or [""])[0] or it.get("publisher", "")
        r = mkref(authors, year, (it.get("title") or [""])[0], source,
                  it.get("DOI"), alias(it.get("publisher"), source, "crossref"))
        if r:
            out.append(r)
    return out

def f_europepmc(query, rows=30):
    q = urllib.parse.urlencode({"query": query, "format": "json",
                                "pageSize": rows, "resultType": "core"})
    d = fetch_json(f"https://www.ebi.ac.uk/europepmc/webservices/rest/search?{q}")
    out = []
    for it in d.get("resultList", {}).get("result", []):
        authors = [a.get("fullName", "") for a in
                   it.get("authorList", {}).get("author", [])]
        journal = (it.get("journalInfo", {}).get("journal", {}) or {}).get("title", "")
        r = mkref(authors, it.get("pubYear"), it.get("title"), journal,
                  it.get("doi"), alias("", journal, "europe pmc"))
        if r:
            out.append(r)
    return out

def f_doaj(query, rows=30):
    d = fetch_json(f"https://doaj.org/api/search/articles/"
                   f"{urllib.parse.quote(query)}?pageSize={rows}")
    out = []
    for it in d.get("results", []):
        b = it.get("bibjson", {})
        doi = next((i["id"] for i in b.get("identifier", [])
                    if i.get("type") == "doi"), "")
        journal = b.get("journal", {}) or {}
        r = mkref([a.get("name", "") for a in b.get("author", [])],
                  b.get("year"), b.get("title"), journal.get("title", ""),
                  doi, alias(journal.get("publisher"), journal.get("title"), "doaj"))
        if r:
            out.append(r)
    return out

def _dollar(v):
    if isinstance(v, dict):
        return v.get("$", "")
    return v or ""

def f_openaire(query, rows=30):
    q = urllib.parse.urlencode({"title": query, "size": rows, "format": "json"})
    d = fetch_json(f"https://api.openaire.eu/search/publications?{q}", timeout=10)
    results = d.get("response", {}).get("results", {}).get("result", [])
    if isinstance(results, dict):
        results = [results]
    out = []
    for it in results:
        try:
            res = it["metadata"]["oaf:entity"]["oaf:result"]
        except Exception:
            continue
        creators = res.get("creator", [])
        if isinstance(creators, dict):
            creators = [creators]
        authors = [_dollar(c) for c in creators]
        blob = json.dumps(res)
        m = re.search(r"10\.\d{4,9}/[^\s\"\\]+", blob)
        journal = _dollar(res.get("journal"))
        r = mkref(authors, _dollar(res.get("dateofacceptance")),
                  _dollar(res.get("title")), journal or _dollar(res.get("publisher")),
                  m.group(0).rstrip(".,)") if m else "",
                  alias(_dollar(res.get("publisher")), journal, ""))
        # OpenAIRE nao esta na base teorica: so fica se editora/revista
        # reconhecida (database honesto, sem inventar indice)
        if r and r["database"]:
            out.append(r)
    return out

def f_pubmed(query, rows=30):
    q = urllib.parse.urlencode({"db": "pubmed", "term": query,
                                "retmax": rows, "retmode": "json"})
    ids = fetch_json("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
                     f"esearch.fcgi?{q}")["esearchresult"]["idlist"]
    if not ids:
        return []
    d = fetch_json("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi"
                   f"?db=pubmed&id={','.join(ids)}&retmode=json")
    out = []
    for uid in ids:
        it = d.get("result", {}).get(uid, {})
        doi = next((a["value"] for a in it.get("articleids", [])
                    if a.get("idtype") == "doi"), "")
        r = mkref([a.get("name", "") for a in it.get("authors", [])],
                  it.get("pubdate"), it.get("title"),
                  it.get("fulljournalname") or it.get("source"), doi,
                  alias("", it.get("fulljournalname"), "pubmed"))
        if r:
            out.append(r)
    return out

def f_eric(query, rows=30):
    q = urllib.parse.urlencode({"search": query, "rows": rows, "format": "json"})
    d = fetch_json(f"https://api.ies.ed.gov/eric/?{q}", timeout=20)
    out = []
    for it in d.get("response", {}).get("docs", []):
        r = mkref(it.get("author", []), it.get("publicationdateyear"),
                  it.get("title"), it.get("source") or "ERIC", "",
                  "eric", url=f"https://eric.ed.gov/?id={it.get('id','')}")
        if r:
            out.append(r)
    return out

def f_inspire(query, rows=30):
    q = urllib.parse.urlencode({"q": query, "size": rows,
        "fields": "titles,authors,publication_info,dois,document_type"})
    d = fetch_json(f"https://inspirehep.net/api/literature?{q}")
    out = []
    for hit in d.get("hits", {}).get("hits", []):
        m = hit.get("metadata", {})
        pi = (m.get("publication_info") or [{}])[0]
        r = mkref([a.get("full_name", "") for a in m.get("authors", [])],
                  pi.get("year"), (m.get("titles") or [{}])[0].get("title"),
                  pi.get("journal_title") or "INSPIRE-HEP",
                  (m.get("dois") or [{}])[0].get("value"),
                  alias("", pi.get("journal_title"), "inspire-hep"))
        if r:
            out.append(r)
    return out

def f_arxiv(query, rows=30):
    # arXiv pede 1 req / 3s
    with CD_LOCK:
        wait = 3.0 - (time.time() - ARXIV_LAST[0])
        if wait > 0:
            time.sleep(wait)
        ARXIV_LAST[0] = time.time()
    q = urllib.parse.urlencode({"search_query": f"all:{query}",
                                "max_results": rows})
    root = ET.fromstring(fetch(f"http://export.arxiv.org/api/query?{q}", timeout=25))
    ns = {"a": "http://www.w3.org/2005/Atom", "x": "http://arxiv.org/schemas/atom"}
    out = []
    for e in root.findall("a:entry", ns):
        title = " ".join((e.findtext("a:title", "", ns) or "").split())
        authors = [a.findtext("a:name", "", ns) for a in e.findall("a:author", ns)]
        year = (e.findtext("a:published", "", ns) or "")[:4]
        doi = e.findtext("x:doi", "", ns)
        aid = (e.findtext("a:id", "", ns) or "").rsplit("/", 1)[-1]
        journal = e.findtext("x:journal_ref", "", ns) or "arXiv"
        r = mkref(authors, year, title, journal, doi,
                  alias("", journal, "arxiv"),
                  url=f"https://arxiv.org/abs/{aid}" if aid else None)
        if r:
            out.append(r)
    return out

def f_openalex(query, rows=30):
    q = urllib.parse.urlencode({"search": query, "per-page": rows,
        "mailto": MAILTO,
        "select": "id,doi,title,authorships,publication_year,primary_location,type"})
    d = fetch_json(f"https://api.openalex.org/works?{q}")
    out = []
    for it in d.get("results", []):
        loc = it.get("primary_location") or {}
        src = loc.get("source") or {}
        r = mkref([(a.get("author") or {}).get("display_name", "")
                   for a in it.get("authorships", [])],
                  it.get("publication_year"), it.get("title"),
                  src.get("display_name") or "OpenAlex", it.get("doi"),
                  alias(src.get("host_organization_name"),
                        src.get("display_name"), "openalex"))
        if r:
            out.append(r)
    return out

def f_semantic(query, rows=30):
    q = urllib.parse.urlencode({"query": query, "limit": rows,
        "fields": "title,authors,year,venue,externalIds,publicationVenue"})
    d = fetch_json(f"https://api.semanticscholar.org/graph/v1/paper/search?{q}")
    out = []
    for it in d.get("data", []) or []:
        venue = (it.get("publicationVenue") or {}).get("name") or it.get("venue")
        pub = (it.get("publicationVenue") or {}).get("publisher")
        r = mkref([a.get("name", "") for a in it.get("authors", [])],
                  it.get("year"), it.get("title"), venue or "Semantic Scholar",
                  (it.get("externalIds") or {}).get("DOI"),
                  alias(pub, venue, "semantic scholar"))
        if r:
            out.append(r)
    return out


def f_hal(query, rows=30):
    q = urllib.parse.urlencode({"q": query, "rows": rows, "wt": "json",
        "fl": "title_s,authFullName_s,producedDateY_i,doiId_s,journalTitle_s,journalPublisher_s,uri_s"})
    d = fetch_json(f"https://api.archives-ouvertes.fr/search/?{q}")
    out = []
    for it in d.get("response", {}).get("docs", []):
        title = (it.get("title_s") or [""])[0]
        journal = it.get("journalTitle_s") or ""
        doi = it.get("doiId_s") or ""
        r = mkref(it.get("authFullName_s", []), it.get("producedDateY_i"),
                  title, journal or "HAL", doi,
                  alias_doi(doi, it.get("journalPublisher_s"), journal, ""),
                  url=it.get("uri_s"))
        if r and r["database"]:
            out.append(r)
    return out

def f_plos(query, rows=30):
    q = urllib.parse.urlencode({"q": query, "rows": rows, "wt": "json",
        "fl": "id,title,author,publication_date,journal"})
    d = fetch_json(f"https://api.plos.org/search?{q}")
    out = []
    for it in d.get("response", {}).get("docs", []):
        r = mkref(it.get("author", []), it.get("publication_date"),
                  it.get("title"), it.get("journal") or "PLOS ONE",
                  it.get("id"), "plos one")
        if r:
            out.append(r)
    return out

def f_core(query, rows=30):
    q = urllib.parse.urlencode({"q": query, "limit": min(rows, 20)})
    d = fetch_json(f"https://api.core.ac.uk/v3/search/works?{q}", timeout=20)
    out = []
    for it in d.get("results", []) or []:
        journals = it.get("journals") or []
        journal = journals[0].get("title", "") if journals and isinstance(journals[0], dict) else ""
        doi = it.get("doi") or ""
        r = mkref([a.get("name", "") for a in it.get("authors", [])],
                  it.get("yearPublished") or it.get("publishedDate"),
                  it.get("title"), journal or it.get("publisher") or "CORE",
                  doi, alias_doi(doi, it.get("publisher"), journal, ""))
        if r and r["database"]:
            out.append(r)
    return out

def f_gbif(query, rows=30):
    q = urllib.parse.urlencode({"q": query, "limit": rows})
    d = fetch_json(f"https://api.gbif.org/v1/literature/search?{q}")
    out = []
    for it in d.get("results", []) or []:
        authors = [f"{a.get('lastName','')}, {a.get('firstName','')}".strip(", ")
                   for a in it.get("authors", [])]
        doi = ""
        for t in it.get("tags", []) or []:
            if isinstance(t, str) and t.startswith("gbifDOI:"):
                doi = t.split(":", 1)[1]
        src = it.get("publisher") or "GBIF"
        r = mkref(authors, it.get("year"), it.get("title"), src, doi, "gbif",
                  url=(it.get("websites") or [None])[0])
        if r:
            out.append(r)
    return out

def f_zbmath(query, rows=30):
    q = urllib.parse.urlencode({"search_string": query,
                                "results_per_page": min(rows, 20)})
    d = fetch_json(f"https://api.zbmath.org/v1/document/_search?{q}", timeout=20)
    out = []
    for it in d.get("result") or []:
        authors = [a.get("name", "") for a in
                   (it.get("contributors") or {}).get("authors", [])]
        title = it.get("title") or {}
        if isinstance(title, dict):
            title = title.get("title", "")
        doi = next((l.get("identifier") for l in it.get("links", []) or []
                    if l.get("type") == "doi"), "")
        src = it.get("source") or {}
        series = (src.get("series") or [{}])[0] if isinstance(src, dict) else {}
        journal = series.get("title") or "zbMATH Open"
        year = it.get("year") or (src.get("year") if isinstance(src, dict) else None)
        r = mkref(authors, year, title, journal, doi, "zbmath",
                  url=f"https://zbmath.org/{it.get('identifier','')}" if it.get("identifier") else None)
        if r:
            out.append(r)
    return out

def f_datacite(query, rows=30):
    q = urllib.parse.urlencode({"query": query, "page[size]": min(rows, 20),
                                "resource-type-id": "journal-article"})
    d = fetch_json(f"https://api.datacite.org/dois?{q}", timeout=6)
    out = []
    for it in d.get("data", []) or []:
        a = it.get("attributes", {})
        titles = a.get("titles") or [{}]
        cont = a.get("container") or {}
        journal = cont.get("title") or a.get("publisher") or "DataCite"
        doi = a.get("doi") or it.get("id")
        r = mkref([c.get("name", "") for c in a.get("creators", [])],
                  a.get("publicationYear"), titles[0].get("title"),
                  journal, doi,
                  alias_doi(doi, a.get("publisher"), journal, ""))
        if r and r["database"]:
            out.append(r)
    return out

def f_osti(query, rows=30):
    q = urllib.parse.urlencode({"title": query, "rows": min(rows, 20)})
    d = fetch_json(f"https://www.osti.gov/api/v1/records?{q}", timeout=20)
    out = []
    for it in d if isinstance(d, list) else []:
        if it.get("product_type") not in ("Journal Article", "Conference", "Book"):
            continue
        journal = it.get("journal_name") or ""
        if not journal:
            continue
        authors = [re.sub(r"\s*\[.*\]\s*$", "", a) for a in it.get("authors", [])]
        doi = it.get("doi") or ""
        r = mkref(authors, it.get("publication_date"), it.get("title"),
                  journal, doi, alias_doi(doi, "", journal, ""))
        if r and r["database"]:
            out.append(r)
    return out

def f_openlibrary(query, rows=30):
    q = urllib.parse.urlencode({"q": query, "limit": min(rows, 20),
        "fields": "title,author_name,first_publish_year,publisher,key,doi"})
    d = fetch_json(f"https://openlibrary.org/search.json?{q}", timeout=20)
    out = []
    for it in d.get("docs", []) or []:
        pubs = it.get("publisher") or []
        pub = pubs[0] if pubs else ""
        db = alias(pub, "", "")
        if not db:
            continue
        doi = (it.get("doi") or [""])[0]
        r = mkref(it.get("author_name", []), it.get("first_publish_year"),
                  it.get("title"), pub, doi, db,
                  url="https://openlibrary.org" + it["key"] if it.get("key") else None)
        if r:
            out.append(r)
    return out

FONTES = {"crossref": f_crossref, "europepmc": f_europepmc, "doaj": f_doaj,
          "openaire": f_openaire, "pubmed": f_pubmed, "eric": f_eric,
          "inspire": f_inspire, "arxiv": f_arxiv, "openalex": f_openalex,
          "semantic": f_semantic, "hal": f_hal, "plos": f_plos,
          "core": f_core, "gbif": f_gbif, "zbmath": f_zbmath,
          "datacite": f_datacite, "osti": f_osti,
          "openlibrary": f_openlibrary}

def _buscar_fonte(fonte, query):
    key = f"{fonte}|{query.lower().strip()}"
    cached = cache_get(key)
    if cached is not None:
        with ST_LOCK:
            STATS.setdefault(fonte, {"ok": 0, "erro": 0, "cache": 0})["cache"] += 1
        return cached
    with CD_LOCK:
        if COOLDOWN.get(fonte, 0) > time.time():
            return []
    _pace(fonte)
    with SEM[fonte]:
        with CD_LOCK:
            if COOLDOWN.get(fonte, 0) > time.time():
                return []
        try:
            refs = FONTES[fonte](query)
            _stat(fonte, True)
            cache_put(key, refs)
            return refs
        except urllib.error.HTTPError as e:
            _stat(fonte, False)
            if e.code == 404:
                return []  # sem resultado (ex. zbMATH), nao e limite
            if e.code in (429, 403) or e.code >= 500:
                retry = 120 if e.code == 429 else 300 if e.code == 403 else 60
                try:
                    retry = min(int(e.headers.get("Retry-After") or retry), 3600)
                except Exception:
                    pass
                with CD_LOCK:
                    COOLDOWN[fonte] = time.time() + retry
            return []
        except Exception:
            _stat(fonte, False)
            return []

def fontes_da_disciplina(discipline):
    base = ["crossref", "doaj", "openaire", "hal", "core", "datacite",
            "openalex", "semantic"]
    d = (discipline or "").lower()
    if d in ("biology", "chemistry", "general knowledge", "geography"):
        base += ["europepmc", "pubmed", "plos"]
    if d in ("biology", "geography"):
        base += ["gbif"]
    if d in ("portuguese", "english", "literature", "history", "philosophy",
             "sociology", "general knowledge", "mathematics", "game",
             "computer science"):
        base += ["eric", "openlibrary"]
    if d == "mathematics":
        base += ["zbmath"]
    if d in ("physics", "chemistry", "geography"):
        base += ["osti"]
    if d == "physics":
        base += ["inspire", "europepmc", "plos"]
    return base

_RR = [0]
_RR_LOCK = threading.Lock()
def _subconjuntos(fontes, tamanho=4):
    """Round-robin global: cada chamada comeca num ponto diferente do pool,
    subconjuntos de `tamanho` fontes; fallback cobre o resto do pool."""
    with _RR_LOCK:
        start = _RR[0] % len(fontes)
        _RR[0] += tamanho
    # fontes lentas/em cooldown so no fallback, nao travam o 1o subconjunto
    lentas = {"core", "datacite", "openaire", "openalex", "semantic"}
    rapidas = [f for f in fontes if f not in lentas]
    devagar = [f for f in fontes if f in lentas]
    start = start % max(1, len(rapidas))
    rot = rapidas[start:] + rapidas[:start]
    subs = [rot[i:i + tamanho] for i in range(0, len(rot), tamanho)]
    subs += [devagar[i:i + tamanho] for i in range(0, len(devagar), tamanho)]
    return subs

def buscar_candidatos(queries, discipline, need, existing_dois, topic_words=None):
    """queries em ordem; fontes em paralelo por query; para quando basta
    candidato UTIL (titulo com palavra do tema, se topic_words dado).
    Retorna candidatos dedup por DOI/url, fora dos existing."""
    candidates, seen = [], set()
    fontes = fontes_da_disciplina(discipline)

    def uteis():
        if not topic_words:
            return len(candidates)
        n = 0
        for r in candidates:
            stems = {w[:6] for w in re.findall(r"[a-z]+", r["title"].lower())
                     if len(w) >= 4}
            if stems & topic_words:
                n += 1
        return n

    for query in queries:
        if uteis() >= need + 8:
            break
        if not query or not query.strip():
            continue
        for subset in _subconjuntos(fontes, 4):
            if uteis() >= need + 8:
                break
            with ThreadPoolExecutor(len(subset)) as ex:
                for refs in ex.map(lambda f: _buscar_fonte(f, query), subset):
                    for r in refs:
                        k = (r.get("doi") or r.get("url") or "").lower()
                        if not k or k in seen or k in existing_dois:
                            continue
                        seen.add(k)
                        candidates.append(r)
        # fallback lento so se ainda falta (Math/Physics/CS/Game)
        if uteis() < need and (discipline or "").lower() in (
                "mathematics", "physics", "computer science", "game"):
            for r in _buscar_fonte("arxiv", query):
                k = (r.get("doi") or r.get("url") or "").lower()
                if k and k not in seen and k not in existing_dois:
                    seen.add(k)
                    candidates.append(r)
    return candidates

if __name__ == "__main__":
    import sys
    t = time.time()
    c = buscar_candidatos([" ".join(sys.argv[2:]) or "photosynthesis light"],
                          sys.argv[1] if len(sys.argv) > 1 else "Biology", 9, set())
    print(f"{len(c)} candidatos em {time.time()-t:.1f}s stats={STATS}")
    for r in c[:8]:
        print("-", r["database"], r["year"], r["title"][:80], r.get("doi", r.get("url")))
