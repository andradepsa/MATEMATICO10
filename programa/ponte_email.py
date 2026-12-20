#!/usr/bin/env python3
"""Ponte e-mail -> entrada-json -> automatico.py (sem IA no meio).
Uso: ponte_email.py
- Procura no Gmail anexos .zip/.json da equipe ainda não processados
  (estado em ponte-estado.json, ao lado deste arquivo).
- Baixa para ponte-teste/entrada-json/, busca o sitemap.xml ao vivo,
  roda programa/automatico.py (valida schema+tema, gera aprovados).
- Saída: imprime NADA (sem novidade) ou NOVO + resumo JSON.
  Quem chama só faz o push das páginas aprovadas + sitemap e confere ao vivo.
Zip não vai para o GitHub (binário); só HTML aprovado, sitemap e relatório."""
import fcntl, json, shutil, subprocess, sys
from pathlib import Path

BASE = Path(__file__).resolve().parent
ESTADO = BASE / 'ponte-estado.json'
REPO = BASE / 'ponte-teste'
GMAIL = '/opt/hatch/bin/hatch_gws_cli'
EQUIPE = {'andradepsageral@gmail.com','andradepsageral3@gmail.com',
          '10matematico10@gmail.com','ccbuirapuru@gmail.com','a78247431@gmail.com'}

def run(*args):
    r = subprocess.run(args, capture_output=True, text=True)
    if r.returncode != 0:
        print('PONTE ERRO', ' '.join(args), r.stderr[-500:], file=sys.stderr); sys.exit(r.returncode)
    return r.stdout

def main():
    estado = json.loads(ESTADO.read_text()) if ESTADO.exists() else {'processados': []}
    feitos = set(estado['processados'])
    out = run(GMAIL, 'gmail', '+triage', '--query',
              'has:attachment (filename:zip OR filename:json) after:2026/12/19',
              '--max', '50', '--format', 'json')
    msgs = [m for m in json.loads(out)['messages']
            if m['id'] not in feitos and m['from'].split('<')[-1].strip('> ') in EQUIPE]
    if not msgs:
        print('NADA'); return 0
    # repo local limpo, sitemap ao vivo
    if REPO.exists(): shutil.rmtree(REPO)
    (REPO / 'entrada-json').mkdir(parents=True)
    (REPO / 'programa').mkdir(); (REPO / 'projetos' / 'B').mkdir(parents=True)
    for f in ('automatico.py','publicar_lote.py','gerar_pagina.py','verificador_tema.py'):
        shutil.copy2(BASE / f, REPO / 'programa' / f)
    run('curl','-fsSL','-A','Mozilla/5.0','-o',str(REPO/'sitemap.xml'),'https://www.matematico10.com.br/sitemap.xml')
    # baixa anexos
    refs = []
    for m in msgs:
        detalhe = json.loads(run(GMAIL, 'gmail', '+read', '--id', m['id'], '--format', 'json'))
        msg0 = detalhe['messages'][0] if 'messages' in detalhe else detalhe
        for a in msg0.get('attachments', []):
            if a['filename'].lower().endswith(('.zip', '.json')):
                refs.append(a['download_reference'])
    for i in range(0, len(refs), 20):  # gmail aceita no max. 20 refs/chamada
        run(GMAIL, 'gmail', '+save-attachment', '--dir', str(REPO / 'entrada-json'),
            *[x for r in refs[i:i+20] for x in ('--ref', r)])
    r = subprocess.run([sys.executable, str(REPO / 'programa' / 'automatico.py'),
                        '--repo', str(REPO)], capture_output=True, text=True)
    print(r.stdout, end=''); print(r.stderr, end='', file=sys.stderr)
    if r.returncode != 0:
        print('PONTE: automatico falhou, estado não avançado'); return r.returncode
    rel = json.loads((REPO / 'entrada-json' / 'ultimo-relatorio.json').read_text())
    rel['mensagens'] = [{'id': m['id'], 'de': m['from'], 'assunto': m.get('subject','')} for m in msgs]
    (BASE / 'ponte-ultimo.json').write_text(json.dumps(rel, ensure_ascii=False, indent=1))
    estado['processados'] = sorted(feitos | {m['id'] for m in msgs})
    ESTADO.write_text(json.dumps(estado, indent=1))
    print('NOVO', len(msgs), 'mensagens,', len(rel.get('aprovados', [])), 'aprovados,',
          len(rel.get('reprovados_ou_duplicados', [])), 'barrados')
    for ap in rel.get('aprovados', []): print('PUBLICAR', ap['url'])
    return 0

if __name__ == '__main__':
    # trava: hook (30s) + cron de seguranca nunca rodam juntos nem apagam a fila um do outro;
    # quem chega depois espera a vez e drena o que tiver chegado entretanto.
    _lock = open(BASE / 'ponte.lock', 'w')
    fcntl.flock(_lock, fcntl.LOCK_EX)
    sys.exit(main())
