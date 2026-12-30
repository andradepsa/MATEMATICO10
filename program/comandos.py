#!/usr/bin/env python3
"""Programinhas dos comandos 000-016. Uso: comandos.py <000|001|...|016|letra> [link]
Automático: mede/mostra sozinho. Depende IA: imprime o que falta (não inventa)."""
import json,os,re,sqlite3,subprocess,sys,time,urllib.request
from datetime import datetime
from zoneinfo import ZoneInfo
SP=ZoneInfo("America/Sao_Paulo")
README="https://raw.githubusercontent.com/andradepsa/MATEMATICO10/main/relatorios/README-COMPLETO.md"
def get(u,raw=False):
 r=urllib.request.Request(u,headers={"User-Agent":"dragonfly-comandos/1"})
 with urllib.request.urlopen(r,timeout=30) as x:
  d=x.read(); return d.decode('utf-8','ignore') if raw else json.loads(d)
def tabela():
 txt=get(README+f"?t={int(time.time())}",raw=True); out=[]; seen=set()
 for l in txt.splitlines():
  if l.startswith("| **0"):
   n=l.split("**")[1]
   if n not in seen: seen.add(n); out.append(l)
 print("**NÃO LER A TABELA EM VOZ — só mostrar, sem explicar item por item**\n")
 out.sort(key=lambda l:int(re.search(r"\*\*(\d+)\*\*",l).group(1)))
 print("| Número | Comando | O que faz |\n|---|---|---|"); print("\n".join(out))
def fila():
 db=os.path.expanduser("~/.dragonfly-fila-app/dados/fila.db"); c=sqlite3.connect(f"file:{db}?mode=ro",uri=True)
 try: return dict(c.execute("select status,count(*) from queue group by status").fetchall())
 except Exception as e: return {"erro":str(e)}
def proc(p):
 o=[l for l in subprocess.run(["pgrep","-af",p],capture_output=True,text=True).stdout.splitlines() if "comandos.py" not in l and "bash --norc" not in l]
 return o[0] if o else ""
def vols(): return get(f"https://raw.githubusercontent.com/andradepsa/dragonfly/main/volumes.json?t={int(time.time())}")
def main():
 a=sys.argv[1].upper() if len(sys.argv)>1 else "010"; arg=sys.argv[2] if len(sys.argv)>2 else ""
 alias={"I":"002","C":"003","H":"004","V":"006","A":"007","L":"010","E":"011","HD":"012","HDV":"013","R":"014","M":"015","U":"016"}
 a=alias.get(a,a.zfill(3) if a.isdigit() else a)
 if a in("000","010"): tabela()
 elif a=="001": print("001 depende IA: ler documentação e executar; estado fila:",fila())
 elif a=="002": print("002 depende IA: continua/fala mais (conversa).")
 elif a=="003": print("003 parcial automático — fila:",fila(),"| daemon:",bool(proc("fila_instalada")),"vigia:",bool(proc("vigia.sh")),"| resto depende IA (6 perguntas por trabalho).")
 elif a=="004": print("004: IA para; postadores seguem — daemon:",bool(proc("fila_instalada")),"vigia:",bool(proc("vigia.sh")))
 elif a in("005","008","009"):
  if not arg: print(a,"precisa link"); return 1
  try:
   req=urllib.request.Request(arg,headers={"User-Agent":"dragonfly-comandos/1"})
   with urllib.request.urlopen(req,timeout=30) as x: body=x.read(200000).decode('utf-8','ignore'); print(a,arg,"HTTP",x.status,"bytes-amostra",len(body))
  except Exception as e: print(a,arg,"ERRO",e)
 elif a=="006": print("V daemon:",proc("fila_instalada") or "MORTO","\nvigia:",proc("vigia.sh") or "MORTO","\nTOP0:",proc("top0_par") or "sem processo","\nfila:",fila())
 elif a=="007": print("007 depende IA: atualizar documentação; fonte:",README)
 elif a=="011":
  print("**NÃO LER A TABELA EM VOZ — só mostrar**\n"); print(f"E medido {datetime.now(SP):%d/%m/%Y %H:%M} America/Sao_Paulo"); print("fila local:",fila())
  p=os.path.expanduser("~/.dragonfly-fila-app/dados/last-send.json")
  print("última subida:",open(p).read()[:300] if os.path.exists(p) else "sem registro")
  print("daemon+vigia:",bool(proc("fila_instalada")),bool(proc("vigia.sh")),"| Cloudflare/espaço/cota: depende IA medir (não chamar vazio).")
 elif a in("012","013"):
  v=vols(); print("**NÃO LER A TABELA EM VOZ — só mostrar**\n"); print(json.dumps(v,ensure_ascii=False)[:3000])
  print("(tamanhos HD ao vivo: página https://andradepsa.github.io/fly/hd.html)")
 elif a=="014": print("014 parcial: relatório auditores https://andradepsa.github.io/fly/tops.html | quarentena depende IA.")
 elif a=="015": print("015 depende IA: ver mensagens das conexões (programa não lê conversa).")
 elif a=="016":
  here=os.path.join(os.path.dirname(os.path.abspath(__file__)),"u.py")
  if not os.path.exists(here): here=os.path.expanduser("~/workspace/dragonfly/cmd016/u.py")
  return subprocess.run([sys.executable,here]).returncode
 else: print("comando desconhecido",a); return 1
 return 0
if __name__=="__main__": sys.exit(main())
