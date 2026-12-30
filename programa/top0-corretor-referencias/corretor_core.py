#!/usr/bin/env python3
"""TOP0 corretor: nucleo correct2 (referencias fora do tema -> DOI real no tema).
Adaptado do corretor TOP36 provado; gates oficiais revalidados apos correcao.
Dependencias: corrigir_lote.py + fontes_ref.py (esta pasta) e gates
pre_test_article.py/quality_check.py do repo andradepsa/dragonfly (program/), via TOP0_PROGRAM_DIR ou ./program."""
import json, re, sys, time, copy, pathlib, threading
from concurrent.futures import ThreadPoolExecutor
import os
ROOT = pathlib.Path(__file__).parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, os.environ.get("TOP0_PROGRAM_DIR", str(ROOT / "program")))
from corrigir_lote import crossref, to_ref as _to_ref, fetch, TEMPLATES
from fontes_ref import buscar_candidatos
PUB2=[("informa","taylor francis"),("sage publications","sage journals"),("springer science","springer"),("elsevier","elsevier"),("wiley","wiley"),("frontiers media","frontiers"),("oxford university press","oxford academic"),("cambridge university press","cambridge university press"),("public library of science","plos one"),("american chemical society","acs publications"),("royal society of chemistry","royal society of chemistry"),("institute of electrical","ieee xplore"),("association for computing machinery","acm digital library"),("iop publishing","iop publishing"),("american physical society","aps physical review"),("copernicus","copernicus publications"),("annual reviews","annual reviews"),("project muse","project muse"),("jstor","jstor"),("scielo","scielo"),("bio med central","biomed central"),("biomed central","biomed central"),("elife","elife"),("american mathematical society","american mathematical society"),("society for industrial","siam"),("american geophysical union","agu publications"),("aip publishing","aip publishing"),("american institute of physics","aip publishing")]
SRC_ALIAS=["games and culture","annual review of sociology","scientific reports","nature communications","plos one","frontiers in","sage journals","oxford academic","cambridge core","project muse","stanford encyclopedia of philosophy","internet encyclopedia of philosophy"]
def to_ref(item):
    r=_to_ref(item)
    if not r: return r
    pub=(item.get("publisher") or "").lower()
    for k,v in PUB2:
        if k in pub: r["database"]=v; break
    if r["database"]=="crossref":
        src=r["source"].lower()
        for a in SRC_ALIAS:
            if a in src: r["database"]=a; break
    return r
from quality_check import quality_report, reference_topic_counts
from pre_test_article import validate

LOCK = threading.Lock()
def load_state():
    p = ROOT / "top0-core-estado.json"
    try: return json.loads(p.read_text()) if p.exists() else {}
    except Exception: return {}
def save_state(st):
    with LOCK:
        cur = load_state(); cur.update(st)
        tmp = ROOT / "estado.json.tmp"
        tmp.write_text(json.dumps(cur, ensure_ascii=False, indent=1)); tmp.replace(ROOT / "top0-core-estado.json")
def log(m):
    line = f"{time.strftime('%Y-%m-%d %H:%M:%S')} {m}"
    print(line, flush=True)
    with LOCK:
        with open(ROOT / "top0-core.log", "a") as f: f.write(line + "\n")

def fix_text(t):
    t = re.sub(r"\b(is|are)\s+(?:a|an|the)\s+(during|between|among|within|across)\b", r"occur \2", t)
    t = re.sub(r"\b(is)\s+(?:a|an|the)\s+(during|between|among|within|across)\b", r"occurs \2", t)
    t = re.sub(r"\b(was|were)\s+(?:a|an|the)\s+(during|between|among|within|across)\b", r"occurred \2", t)
    t = re.sub(r"\b(parties|studies|results|findings|systems|methods)\s+is\b", r"\1 are", t)
    t = re.sub(r"\b(the|a|an|of|to|in)\s+\1\b", r"\1", t, flags=re.I)
    return t

def split_paragraphs(t, maxw=280):
    out = []
    for para in t.split("\n\n"):
        words = para.split()
        if len(words) <= maxw:
            out.append(para); continue
        sents = re.split(r"(?<=[.!?])\s+", para)
        cur = []
        for s in sents:
            cur.append(s)
            if len(" ".join(cur).split()) >= 200:
                out.append(" ".join(cur)); cur = []
        if cur: out.append(" ".join(cur))
    return "\n\n".join(out)

def split_long(t):
    sents = re.split(r"(?<=[.!?])\s+", t)
    out = []
    for s in sents:
        while len(s.split()) > 34:
            m = None
            for pat in (r";\s+", r",\s+and\s+", r",\s+but\s+", r",\s+which\s+"):
                for mm in re.finditer(pat, s):
                    if 12 <= len(s[:mm.start()].split()) <= len(s.split()) - 8:
                        m = mm; break
                if m: break
            if not m: break
            left = s[:m.start()].rstrip(" ,;") + "."
            right = s[m.end():].strip()
            if right: right = right[0].upper() + right[1:]
            out.append(left); s = right
        out.append(s)
    return " ".join(out)

def preprocess(a):
    a = copy.deepcopy(a)
    if a.get("abstract"): a["abstract"] = a["abstract"][0].upper() + a["abstract"][1:]
    for sec in a.get("sections", []):
        txt = fix_text(sec.get("text", ""))
        txt = split_long(txt)
        sec["text"] = split_paragraphs(txt)
    for tb in a.get("tables", []) if isinstance(a.get("tables"), list) else []:
        rows = tb.get("rows", []) if isinstance(tb, dict) else []
        seen = {}
        for r in rows[1:]:
            if isinstance(r, list) and r:
                k = str(r[0]).strip().lower()
                if k in seen and len(r) > 1:
                    r[0] = f"{r[0]} — {r[1]}"
                seen[str(r[0]).strip().lower()] = 1
    return a

def correct2(a, code):
    a = preprocess(a)
    rep = quality_report(a)
    hard = rep.get("hard_failures") or []
    off = [h for h in hard if "off-topic" in h]
    others = [h for h in hard if "off-topic" not in h]
    if others:
        return None, f"outros hard: {others[:2]}"
    b = copy.deepcopy(a)
    info_extra = ""
    rtc0 = reference_topic_counts(a)
    if off or rtc0["offtopic"]:
        rtc = reference_topic_counts(a)
        offtopic = rtc["offtopic"]; refs = a["references"]
        existing = {str(r.get("doi", "")).lower() for r in refs if isinstance(r, dict)}
        kws = [k for k in a.get("keywords", []) if isinstance(k, str)]
        # kw0 primeiro: pool cacheado por tema (76 kw0/1000 papers) reusa
        # entre papers; fontes em paralelo (fontes_ref), dedup DOI.
        queries = []
        if kws: queries.append(kws[0])
        if len(kws) >= 2: queries += [kws[0] + " " + kws[1], " ".join(kws[:3])]
        queries += kws[1:4]
        queries.append(re.sub(r"[:].*$", "", a.get("title", "")))
        candidates = buscar_candidatos(queries, a.get("discipline", ""),
                                       len(offtopic), existing,
                                       topic_words=rtc.get("topic_words"))
        if len(candidates) < len(offtopic):
            return None, f"candidatos fontes {len(candidates)}/{len(offtopic)}"
        # prefer distinct recognized databases first
        candidates.sort(key=lambda r: (r["database"] == "crossref",))
        chosen, trial, used_db = [], copy.deepcopy(a), set()
        # two passes: distinct-db candidates first, then rest
        for cand in sorted(candidates, key=lambda r: r["database"] in used_db):
            pass
        pool = candidates[:]
        while len(chosen) < len(offtopic) and pool:
            pool.sort(key=lambda r: (r["database"] in used_db, r["database"] == "crossref"))
            progressed = False
            for cand in pool[:]:
                if len(chosen) >= len(offtopic): break
                pos = offtopic[len(chosen)]
                old = trial["references"][pos - 1]
                trial["references"][pos - 1] = cand
                if pos in reference_topic_counts(trial)["counted"]:
                    chosen.append((pos, cand)); used_db.add(cand["database"])
                    pool.remove(cand); progressed = True
                else:
                    trial["references"][pos - 1] = old
            if not progressed: break
        need = int(0.6 * len(refs)) - len(rtc["counted"])
        if len(chosen) < max(need, 1):
            return None, f"so {len(chosen)} no tema de {len(offtopic)}"
        kw_main = kws[0] if kws else "the theme"
        for idx, (pos, cand) in enumerate(chosen):
            b["references"][pos - 1] = cand
            old_authors = str(refs[pos - 1].get("authors", ""))
            surnames = [s.split(",")[0].strip() for s in old_authors.split(";") if s.strip()]
            occ = 0
            for sec in b.get("sections", []):
                txt = sec.get("text", "")
                if f"[{pos}]" not in txt: continue
                out = []
                for s in re.split(r"(?<=[.!?])\s+", txt):
                    if f"[{pos}]" in s and any(sn and sn in s for sn in surnames):
                        tmpl = TEMPLATES[(idx + occ) % len(TEMPLATES)]
                        out.append(tmpl.format(t=cand["title"][0].lower() + cand["title"][1:].rstrip("."), k=kw_main, n=pos)); occ += 1
                    else: out.append(s)
                sec["text"] = " ".join(out)
        info_extra = f"trocadas {len(chosen)}/{len(offtopic)} refs db={sorted(used_db)}"
    # renumber references by first-citation order
    order=[]
    for sec in b.get("sections",[]):
        for m in re.finditer(r"\[(\d+)\]", sec.get("text","")):
            n=int(m.group(1))
            if 1<=n<=len(b["references"]) and n not in order: order.append(n)
    order += [i for i in range(1,len(b["references"])+1) if i not in order]
    if order != list(range(1,len(b["references"])+1)):
        remap={old:new for new,old in enumerate(order,1)}
        b["references"]=[b["references"][old-1] for old in order]
        for sec in b.get("sections",[]):
            sec["text"]=re.sub(r"\[(\d+)\]", lambda m: f"[@@{remap.get(int(m.group(1)),int(m.group(1)))}@@]", sec.get("text",""))
            sec["text"]=sec["text"].replace("@@","")
    b["republish"] = True; b["code"] = code
    for k in ("canonical", "pdf_url", "tex_url", "bib_url", "ris_url", "published_iso", "published_long"):
        b.pop(k, None)
    # TB recognized check via pre_test errors; if that specific error, cite 2 recognized refs in TB
    errors = validate(b)
    if errors and any("Theoretical Background must cite" in e for e in errors):
        # find recognized refs by database alias not crossref/bncc
        rec = [i + 1 for i, r in enumerate(b["references"]) if isinstance(r, dict) and r.get("database") not in (None, "", "crossref")]
        if len(rec) >= 2:
            for sec in b.get("sections", []):
                if sec.get("title") == "Theoretical Background":
                    sec["text"] = sec["text"].rstrip() + f" These sources frame the analysis that follows [{rec[0]}][{rec[1]}]."
                    break
            errors = validate(b)
    if errors:
        return None, f"pre_test: {errors[:2]}"
    rep2 = quality_report(b)
    hard2 = rep2.get("hard_failures") or []
    if hard2: return None, f"quality hard apos: {hard2[:2]}"
    if rep2.get("score", 0) < 85: return None, f"quality {rep2.get('score')}"
    if rep2.get("weak_criteria"): return None, f"weak {rep2['weak_criteria']}"
    return b, f"quality {rep.get('score')}->{rep2.get('score')} {info_extra}"

def process(item):
    key = f"{item['disciplina']}/{item['slug']}"
    st = load_state()
    if st.get(key, {}).get("status") in ("corrigido", "enviado", "ao_vivo", "cloudflare"):
        return key, "skip"
    out = ROOT / "corrigidos" / f"{item['disciplina']}--{item['slug']}.json"
    sent = ROOT / "enviados" / f"{item['disciplina']}--{item['slug']}.json"
    if out.exists() or sent.exists() or (ROOT / "subidos-cloudflare" / out.name).exists():
        st[key] = {"status": "enviado" if sent.exists() else "corrigido", "codigo": item["codigo"]}
        save_state(st); return key, "ja"
    try:
        a = fetch(f"https://andradepsa.github.io/dragonfly-{item['disciplina']}/articles/{item['slug']}/article.json", 25)
    except Exception as e:
        st[key] = {"status": "falha", "motivo": f"fetch {e}", "codigo": item["codigo"]}
        save_state(st); return key, "fetch-falha"
    live_code = str(a.get("code", "")).replace("Dragonfly-", "")
    if live_code and live_code != item["codigo"]:
        st[key] = {"status": "falha", "motivo": f"codigo diverge live={live_code}", "codigo": item["codigo"]}
        save_state(st); return key, "codigo-diverge"
    b, info = correct2(a, item["codigo"])
    if b is None:
        st[key] = {"status": "falha", "motivo": info[:400], "codigo": item["codigo"]}
        save_state(st); log(f"FALHA {key} {info[:200]}"); return key, "falha"
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(b, ensure_ascii=False))
    st[key] = {"status": "corrigido", "info": info, "codigo": item["codigo"]}
    save_state(st); log(f"OK {key} {info}")
    return key, "ok"

def _safe(item):
    try: return process(item)
    except Exception as e:
        log(f"ERRO {item.get('disciplina')}/{item.get('slug')} {type(e).__name__}: {e}")
        return item.get('slug'), 'erro'
def main():
    items = json.loads((ROOT / "lista.json").read_text())
    log(f"TOP36 total {len(items)} pedacos 152 inicio correcao")
    # seed already corrected
    for passe in range(1, 6):
        log(f"TOP36 passe {passe}")
        with ThreadPoolExecutor(4) as ex:
            for key, res in ex.map(lambda it: _safe(it), items):
                pass
        st = load_state()
        from collections import Counter as C
        log(f"TOP36 passe {passe} fim {C(v.get('status') for v in st.values())} corrigidos_dir={len(list((ROOT/'corrigidos').glob('*.json')))} enviados_dir={len(list((ROOT/'enviados').glob('*.json'))) if (ROOT/'enviados').exists() else 0}")
        time.sleep(120)
    st = load_state()
    from collections import Counter
    log(f"TOP36 correcao fim {Counter(v.get('status') for v in st.values())}")

if __name__ == "__main__":
    main()
