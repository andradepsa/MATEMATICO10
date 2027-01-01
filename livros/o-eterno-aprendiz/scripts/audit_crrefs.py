#!/usr/bin/env python3
"""Auditoria referencias cruzadas O Eterno Aprendiz.
Uso: python3 scripts/audit_crrefs.py O_Eterno_Aprendiz-V104.tex
Confere: labels v:cap:vers, destinos \\crref{a.b; c.d}, destino inexistente,
auto-referencia, duplicado no mesmo crref, contagens."""
import re, sys, collections, pathlib
path = sys.argv[1] if len(sys.argv) > 1 else "O_Eterno_Aprendiz-V104.tex"
text = pathlib.Path(path).read_text(encoding="utf-8", errors="replace")
# remove comentarios LaTeX (linhas %) para nao contar cabecalho
body = "\n".join(l for l in text.splitlines() if not l.lstrip().startswith("%"))
labels = re.findall(r"\\label\{v:(\d+):(\d+)\}", body)
label_set = set(f"{a}.{b}" for a, b in labels)
dup_labels = [k for k, c in collections.Counter(label_set and [f"{a}.{b}" for a,b in labels]).items() if c > 1]
# versiculo atual por posicao: ultimo label antes de cada crref
events = []
for m in re.finditer(r"\\label\{v:(\d+):(\d+)\}|\\crref\{([^}]*)\}", body):
    if m.group(3) is not None:
        events.append(("crref", m.group(3).strip()))
    else:
        events.append(("label", f"{m.group(1)}.{m.group(2)}"))
cur = None; total = 0; missing = []; selfrefs = []; dups = []
for kind, val in events:
    if kind == "label":
        cur = val; continue
    targets = [t.strip() for t in val.split(";") if t.strip()]
    total += len(targets)
    if len(targets) != len(set(targets)): dups.append((cur, val))
    for t in targets:
        if t not in label_set: missing.append((cur, t))
        if t == cur: selfrefs.append((cur, t))
print(f"arquivo: {path}")
print(f"labels versiculos: {len(labels)} unicos {len(label_set)} duplicados {len(dup_labels)} {dup_labels[:10]}")
print(f"destinos crref: {total}")
print(f"destinos inexistentes: {len(missing)} {missing[:20]}")
print(f"auto-referencias: {len(selfrefs)} {selfrefs[:20]}")
print(f"crref com destino duplicado: {len(dups)} {dups[:10]}")
print("RESULTADO:", "OK" if not (missing or selfrefs or dups or dup_labels) else "ERRO")
