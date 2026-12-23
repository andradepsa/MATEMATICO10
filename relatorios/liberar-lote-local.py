#!/usr/bin/env python3
"""Liberacao local Dragonfly (Paulo 2026-12-22 23:06).
Le o pacote exportado pela pagina (fila local de cada IA), confere de novo o basico,
libera ate 50 por disciplina por rodada, intervalo padrao 5 minutos, nunca tudo de uma vez.
Sem --enviar: simulacao, nao grava nem faz push. Com --enviar e --base apontando para a
pasta com os clones locais dragonfly-<disciplina>, grava em article-inbox e faz um commit/push
por disciplina/lote pelo caminho atual. Se o GitHub avisar/limitar/barrar, para e manda aumentar o intervalo.
Sem chave neste arquivo: usa o git ja autenticado na maquina da IA."""
import argparse, json, re, subprocess, sys, time
from collections import defaultdict
from pathlib import Path
DISC={'Mathematics':'mathematics','Portuguese':'portuguese','English':'english','Chemistry':'chemistry','Physics':'physics','History':'history','Geography':'geography','Biology':'biology','Philosophy':'philosophy','Sociology':'sociology','Literature':'literature','General Knowledge':'general-knowledge','Computer Science':'computer-science','Game':'game'}
def conferir(a):
    e=[]
    if not re.fullmatch(r'[a-z0-9-]{8,100}',a.get('slug','')): e.append('slug')
    if not 30<=len(a.get('title',''))<=160: e.append('title')
    if a.get('discipline') not in DISC: e.append('discipline')
    if a.get('orcid')!='0009-0007-6299-2008': e.append('orcid')
    w=len((a.get('abstract') or '').split())
    if not 150<=w<=250: e.append('abstract')
    if not a.get('sections') or not a.get('references'): e.append('sections/references')
    return e
def main():
    p=argparse.ArgumentParser();p.add_argument('pacote');p.add_argument('--base',default='.');p.add_argument('--intervalo-minutos',type=float,default=5);p.add_argument('--por-disciplina',type=int,default=50);p.add_argument('--enviar',action='store_true');args=p.parse_args()
    if args.por_disciplina>50: sys.exit('Limite: no maximo 50 por disciplina por rodada.')
    dados=json.loads(Path(args.pacote).read_text(encoding='utf-8'));artigos=dados.get('artigos',dados if isinstance(dados,list) else [])
    por=defaultdict(list);rejeitados=[]
    for a in artigos:
        e=conferir(a)
        (rejeitados if e else por[a['discipline']]).append((a,e))
    for a,e in rejeitados: print('REJEITADO na reconferencia:',a.get('slug'),e)
    rodada=1
    while any(por.values()):
        print(f'Rodada {rodada}: ate {args.por_disciplina} por disciplina, intervalo {args.intervalo_minutos} min')
        for disc,lista in list(por.items()):
            lote=[a for a,_ in lista[:args.por_disciplina]];por[disc]=lista[args.por_disciplina:]
            if not lote: continue
            destino=Path(args.base)/f"dragonfly-{DISC[disc]}"/'article-inbox'
            print(disc,len(lote),'->',destino)
            if args.enviar:
                destino.mkdir(parents=True,exist_ok=True)
                for a in lote: (destino/f"{a['slug']}.json").write_text(json.dumps(a,ensure_ascii=False,indent=2),encoding='utf-8')
                repo=destino.parent
                for cmd in [['git','-C',str(repo),'add','article-inbox'],['git','-C',str(repo),'commit','-m',f'Dragonfly lote local {disc} {len(lote)} artigos'],['git','-C',str(repo),'push']]:
                    r=subprocess.run(cmd,capture_output=True,text=True)
                    print(r.stdout,r.stderr)
                    if r.returncode: sys.exit('PAROU: GitHub/git avisou ou barrou. Aumente o intervalo antes de continuar. Nada mais foi liberado.')
        rodada+=1
        if any(por.values()):
            print(f'Aguardando {args.intervalo_minutos} minutos antes da proxima rodada...')
            time.sleep(args.intervalo_minutos*60 if args.enviar else 0)
    print('Fim. Simulacao' if not args.enviar else 'Fim. Lotes enviados pelo caminho atual.')
if __name__=='__main__': main()
