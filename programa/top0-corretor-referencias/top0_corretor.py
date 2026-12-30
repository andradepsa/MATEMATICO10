#!/usr/bin/env python3
"""TOP0 corretor de referencias: entra no inicio da linha, antes da fila.

Regra (Paulo, 2026-12-29): so corrige se estiver errado, e so referencias.
- Paper aprovado nos gates NAO e tocado: segue direto para a fila.
- Paper barrado por referencia fora do tema: troca por referencia real
  (Crossref/OpenAlex/Europe PMC/DOAJ/PubMed/ERIC/INSPIRE/arXiv, DOI real
  no tema exato), revalida gates oficiais e so entao enfileira.
- So processa pack ja conferido pelo subidor (done_packs): aprovado
  original ja subiu, corretor pega so o barrado, sem duplicar.
- Pacotes de 50: container gzip no KV + indice D1 UNIQUE(slug,code),
  INSERT OR IGNORE; estado retomavel por pack, 2 passes (2o so falhas).
- Postagem nao muda: teto 40/5min total no Worker buffer/relay.
Config por variaveis de ambiente (nenhum segredo neste arquivo):
  TOP0_SHARED, TOP0_STATE, TOP0_KV, TOP0_INGEST_KEY, TOP0_BUFFER_BASE,
  TOP0_CF_ACCOUNT, TOP0_CF_TOKEN, TOP0_PROGRAM_DIR, TOP0_MAILTO,
  TOP0_PREFIX (padrao top0c), TOP0_EXTRA_GLOB (padrao lote-*-*.tar)
Uso: top0_corretor.py [threads]  (provado: 12 threads + gate Crossref)"""
import gzip, json, sys, time, subprocess, tarfile, threading
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor

import os, urllib.request, urllib.error
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, os.environ.get("TOP0_PROGRAM_DIR", str(HERE / "program")))
ACC = os.environ.get("TOP0_CF_ACCOUNT", "")
def req(method, path, body=None, ctype="application/json"):
    r = urllib.request.Request("https://api.cloudflare.com/client/v4" + path,
        data=body, method=method,
        headers={"Authorization": "Bearer " + os.environ.get("TOP0_CF_TOKEN", ""),
                 "Content-Type": ctype})
    try:
        with urllib.request.urlopen(r, timeout=60) as resp:
            return resp.status, json.loads(resp.read() or b"{}")
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read() or b"{}")
import corretor_core as top36_daemon
from corretor_core import correct2

# Crossref polite pool: x-rate-limit-limit=3/1s, x-concurrency-limit=3
# (medido 2026-12-29 22:06 -03; 16 threads sem limite -> HTTP 429).
# Gate global: max 3 consultas simultaneas, inicio >=0.34s entre consultas,
# cache por (query,rows) so de resultado nao-vazio, retry com backoff se vazio.
_orig_crossref = top36_daemon.crossref
_cr_sem = threading.Semaphore(3)
_cr_lock = threading.Lock()
_cr_last = [0.0]
_cr_cache = {}
CR_STATS = {"req": 0, "cache": 0, "vazio": 0}
def _crossref_limitado(query, rows=20):
    key = (query, rows)
    with _cr_lock:
        hit = _cr_cache.get(key)
    if hit is not None:
        CR_STATS["cache"] += 1
        return hit
    for tentativa in range(3):
        with _cr_sem:
            with _cr_lock:
                espera = _cr_last[0] + 0.34 - time.time()
                _cr_last[0] = max(time.time(), _cr_last[0] + 0.34)
            if espera > 0:
                time.sleep(espera)
            CR_STATS["req"] += 1
            items = _orig_crossref(query, rows=rows)
        if items:
            with _cr_lock:
                _cr_cache[key] = items
            return items
        CR_STATS["vazio"] += 1
        time.sleep(1.5 * (tentativa + 1))
    return []
top36_daemon.crossref = _crossref_limitado
from pre_test_article import validate

SHARED = Path(os.environ.get("TOP0_SHARED", str(HERE / "shared")))
KV = os.environ.get("TOP0_KV", "")
KEY = os.environ.get("TOP0_INGEST_KEY", "")
BASE = os.environ.get("TOP0_BUFFER_BASE", "")
STATE = Path(os.environ.get("TOP0_STATE", str(HERE / "top0-correcao-estado.json")))
EXTRA_FILES = sorted(p.name for p in SHARED.glob(os.environ.get("TOP0_EXTRA_GLOB", "lote-*-*.tar")))
LOCK = threading.Lock()

def log(m): print(time.strftime("%Y-%m-%d %H:%M:%S"), m, flush=True)

def state():
    if STATE.exists():
        return json.loads(STATE.read_text())
    return {"seq": 0, "done_packs": [], "pass2_done_packs": [], "falhas_slugs": [],
            "total": 0, "aprovados_orig": 0, "barrados": 0, "corrigidos": 0,
            "falhas": 0, "inserted": 0, "received": 0, "containers": 0,
            "gz_bytes": 0, "motivos": {}, "inserted_slugs": []}

def save(s):
    tmp = STATE.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(s, ensure_ascii=False, indent=1)); tmp.replace(STATE)

def worker_index(kv_key, nbytes, items):
    body = json.dumps({"kv_key": kv_key, "bytes": nbytes, "items": items})
    out = subprocess.run(["curl", "-sS", "--max-time", "60", "-X", "POST", BASE + "/index",
        "-H", f"x-ingest-key: {KEY}", "-H", "content-type: application/json",
        "--data-binary", body], capture_output=True, text=True, timeout=70)
    if out.returncode: raise RuntimeError(f"index curl {out.stderr}")
    return json.loads(out.stdout)

def upload(s, chunk):
    """chunk: lista de payloads corrigidos. Retenta mesmo container se limite."""
    arts = chunk
    items = [{"slug": a["slug"], "code": "", "discipline": a.get("discipline", "")} for a in arts]
    s["seq"] += 1; save(s)
    key = f"{os.environ.get('TOP0_PREFIX', 'top0c')}-{s['seq']:04d}"
    gz = gzip.compress(json.dumps(arts).encode(), 6)
    while True:
        try:
            code, out = req("PUT", f"/accounts/{ACC}/storage/kv/namespaces/{KV}/values/{key}",
                            gz, "application/octet-stream")
            if not out.get("success"):
                raise RuntimeError(f"KV PUT {key} http={code} {out.get('errors')}")
            res = worker_index(key, len(gz), items)
            if not res.get("ok"): raise RuntimeError(f"index {key} {res}")
            break
        except Exception as e:
            log(f"UPLOAD FALHA {key} {type(e).__name__}: {e} — espera 600s e retenta")
            time.sleep(600)
    s.setdefault("inserted_slugs", []).extend(a["slug"] for a in arts)
    s["containers"] += 1; s["gz_bytes"] += len(gz)
    s["inserted"] += res.get("inserted", 0); s["received"] += res.get("received", 0)
    save(s)
    log(f"SUBIU {key} n={len(chunk)} gz={len(gz)} inserted={res.get('inserted')} "
        f"tot_ins={s['inserted']} corrigidos={s['corrigidos']} falhas={s['falhas']}")

def fix_one(x):
    """Retorna (slug, payload_corrigido|None, motivo). Aprovado original: motivo 'aprovado'."""
    try:
        errs = validate(x["payload"])
    except Exception as e:
        errs = [f"exception {type(e).__name__}"]
    if not errs:
        return x["slug"], None, "aprovado"
    try:
        b, info = correct2(x["payload"], "")
    except Exception as e:
        return x["slug"], None, f"exception {type(e).__name__}: {e}"[:160]
    if b is None:
        return x["slug"], None, info[:200]
    b.pop("republish", None); b.pop("code", None)
    e2 = validate(b)
    if e2:
        return x["slug"], None, f"revalidate: {e2[:2]}"[:200]
    return x["slug"], b, info

def sources():
    """(tar_path, prefixo_pack, estado_subidor)"""
    out = []
    for i in range(10):
        out.append((SHARED / f"lote-{i}.tar", f"lote{i}", "geral3-upload-estado.json"))
    for i, f in enumerate(EXTRA_FILES):
        out.append((SHARED / f, f"extra{i}", "extra-upload-estado.json"))
    return out

def packs_prontos():
    """pid -> (tar_path, pack_name); so packs ja conferidos pelo subidor."""
    prontos = {}
    cache = {}
    for tar_path, prefix, estado_nome in sources():
        if estado_nome not in cache:
            p = HERE / estado_nome
            cache[estado_nome] = set(json.loads(p.read_text()).get("done_packs", [])) if p.exists() else set()
        for pid in cache[estado_nome]:
            if pid.startswith(prefix + "/"):
                prontos[pid] = (tar_path, pid.split("/", 1)[1])
    return prontos

def process_pack(s, pid, tar_path, pack, threads, only_slugs=None):
    with tarfile.open(tar_path) as t:
        data = json.loads(gzip.decompress(t.extractfile(pack).read()))
    if only_slugs is not None:
        data = [x for x in data if x["slug"] in only_slugs]
    ja = set(s.get("inserted_slugs", []))
    seen, uniq = set(), []
    for x in data:
        if only_slugs is None and x["slug"] in ja: continue
        if x["slug"] in seen: continue
        seen.add(x["slug"]); uniq.append(x)
    buf = []
    with ThreadPoolExecutor(threads) as ex:
        for slug, b, info in ex.map(fix_one, uniq):
            if only_slugs is None:
                s["total"] += 1
            if info == "aprovado":
                if only_slugs is None: s["aprovados_orig"] += 1
                continue
            if only_slugs is None: s["barrados"] += 1
            if b is not None:
                s["corrigidos"] += 1
                if slug in s["falhas_slugs"]: s["falhas_slugs"].remove(slug)
                buf.append(b)
                if len(buf) >= 50:
                    upload(s, buf[:50]); buf = buf[50:]
            else:
                if only_slugs is None:
                    s["falhas"] += 1
                    if slug not in s["falhas_slugs"]: s["falhas_slugs"].append(slug)
                motivo = info.split(":")[0][:60]
                s["motivos"][motivo] = s["motivos"].get(motivo, 0) + 1
    if buf:
        upload(s, buf)
    save(s)
    log(f"PACK {pid} n={len(uniq)} total={s['total']} aprov_orig={s['aprovados_orig']} "
        f"barr={s['barrados']} corrigidos={s['corrigidos']} falhas={s['falhas']} ins={s['inserted']} crossref={CR_STATS}")

def main():
    threads = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    s = state()
    log(f"correcao TOP0 inicio threads={threads} done_packs={len(s['done_packs'])} "
        f"corrigidos={s['corrigidos']} falhas={s['falhas']} ins={s['inserted']}")
    # passe 1: espera subidor extra terminar os packs restantes
    while True:
        prontos = packs_prontos()
        pendentes = [pid for pid in sorted(prontos) if pid not in s["done_packs"]]
        for pid in pendentes:
            tar_path, pack = prontos[pid]
            process_pack(s, pid, tar_path, pack, threads)
            s["done_packs"].append(pid); save(s)
        # total esperado: 100 packs geral3 + packs extra (manifest 55.844)
        extra_estado = HERE / "extra-upload-estado.json"
        extra_total = json.loads(extra_estado.read_text()).get("total", 0) if extra_estado.exists() else 0
        if extra_total >= 55844 and not pendentes:
            break
        if pendentes:
            continue
        log(f"aguardando subidor extra total={extra_total}/55844 done={len(s['done_packs'])}")
        time.sleep(120)
    log(f"passe1 fim corrigidos={s['corrigidos']} falhas={s['falhas']} ins={s['inserted']}")
    # passe 2: retenta so falhas
    falhas = set(s["falhas_slugs"])
    if falhas:
        prontos = packs_prontos()
        for pid in sorted(prontos):
            if pid in s["pass2_done_packs"]: continue
            tar_path, pack = prontos[pid]
            process_pack(s, pid, tar_path, pack, threads, only_slugs=falhas)
            s["pass2_done_packs"].append(pid); save(s)
    log(f"FIM corrigidos={s['corrigidos']} falhas={s['falhas']} inserted={s['inserted']} "
        f"containers={s['containers']} motivos={s['motivos']}")

if __name__ == "__main__":
    main()
