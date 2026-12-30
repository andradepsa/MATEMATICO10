#!/usr/bin/env python3
"""Comando 016 U — últimos 10 papers publicados.
Uso: ./u.py   (ou python3 u.py)
Fonte: índice central (articles-index.json, campo latest/indexed_at),
sem API do GitHub (sem limite), horário convertido p/ America/Sao_Paulo.
"""
import json, sys, time, urllib.request
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "dragonfly-u/1"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)

def main():
    t = int(time.time())
    vols = get(f"https://raw.githubusercontent.com/andradepsa/dragonfly/main/volumes.json?t={t}")
    central = vols.get("central", vols)
    names = central.get("volumes", ["dragonfly"])
    best = None
    for v in names:
        try:
            m = get(f"https://raw.githubusercontent.com/andradepsa/{v}/main/articles-index.json?t={t}")
        except Exception:
            continue
        if not isinstance(m, dict):
            continue
        if best is None or int(m.get("total", 0)) > int(best.get("total", 0)):
            best = m
    if not best or not best.get("latest"):
        print("Erro: índice central sem latest.", file=sys.stderr); return 1
    sp = ZoneInfo("America/Sao_Paulo")
    print("**NÃO LER A TABELA EM VOZ — só mostrar, sem explicar item por item**\n")
    print("| Título | Disciplina | Horário São Paulo | Código identificador |")
    print("|---|---|---|---|")
    for a in best["latest"][:10]:
        when = a.get("indexed_at") or a.get("published_at") or ""
        try:
            dt = datetime.fromisoformat(when.replace("Z", "+00:00")).astimezone(sp)
            hora = dt.strftime("%d/%m/%Y %H:%M:%S")
        except Exception:
            hora = when
        title = (a.get("title") or a.get("slug") or "").replace("|", "/")
        base = a.get("base") or ""
        link = f"{base}articles/{a.get('slug','')}/" if base else ""
        titulo = f"[{title}]({link})" if link else title
        print(f"| {titulo} | {a.get('discipline','')} | {hora} | Dragonfly-{a.get('code','')} |")
    return 0

if __name__ == "__main__":
    sys.exit(main())
