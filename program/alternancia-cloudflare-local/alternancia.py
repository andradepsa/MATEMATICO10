#!/usr/bin/env python3
# Alternancia Cloudflare <-> postador local (Paulo, 2026-12-30).
# Estoque fica no Cloudflare; pega so uma leva pequena por vez, enfileira
# na fila local rumo ao TOP1 e apaga o container do buffer. Postagem ao
# GitHub continua no teto compartilhado 40/5 no total (nunca 40+40).
# Sem chave no codigo: a chave e lida de arquivo local da propria IA.
# Uso: BUFFER_BASE=https://SEU-buffer.SEU.workers.dev \
#      INGEST_KEY_FILE=~/.dragonfly-fila-app/buffer-ingest.key \
#      FILA_HOME=~/.dragonfly-fila-app/dados \
#      python3 alternancia.py --prefix top0- --leva 5 [--test]
import argparse, base64, gzip, json, os, pathlib, struct, subprocess, sys, time
sys.path.insert(0, str(pathlib.Path.home() / '.dragonfly-fila-app'))
from fila_instalada import enqueue as fila_enqueue

BASE = os.environ['BUFFER_BASE'].rstrip('/')
KEY = open(os.path.expanduser(os.environ.get(
    'INGEST_KEY_FILE', '~/.dragonfly-fila-app/buffer-ingest.key'))).read().strip()
FILA_HOME = os.path.expanduser(os.environ.get(
    'FILA_HOME', '~/.dragonfly-fila-app/dados'))
REC = pathlib.Path(__file__).parent / 'recuperados'; REC.mkdir(exist_ok=True)

def req(path, method='GET'):
    for i in range(4):
        p = subprocess.run(['curl', '-sS', '--http1.1', '-X', method,
                            '-H', f'x-ingest-key: {KEY}',
                            '-H', 'user-agent: alternancia',
                            '-w', '\n%{http_code}', BASE + path],
                           capture_output=True, timeout=120)
        if p.returncode == 0:
            body, _, code = p.stdout.rpartition(b'\n')
            return int(code), body
        if i == 3:
            raise RuntimeError(f'curl falhou: {p.stderr[:300]!r}')
        time.sleep(2 * (i + 1))

def parse(buf):
    hlen = struct.unpack('>I', buf[:4])[0]
    header = json.loads(buf[4:4 + hlen])
    arts, pos = [], 4 + hlen  # subs sequenciais; off do header pode errar
    for sub in header['subs']:
        arts += json.loads(gzip.decompress(buf[pos:pos + sub['len']]))
        pos += sub['len']
    return header, arts

def process(c, test=False):
    k = c['k']
    st, body = req(f'/download-container?k={k}')
    if st != 200:
        return {'k': k, 'erro': f'download HTTP {st}'}
    buf = base64.b64decode(json.loads(body)['b64'])
    if len(buf) != c['bytes']:
        return {'k': k, 'erro': f'bytes {len(buf)} != {c["bytes"]}'}
    header, arts = parse(buf)
    if len(arts) != c['papers']:
        return {'k': k, 'erro': f'papers {len(arts)} != {c["papers"]}'}
    (REC / f'{k}.bin').write_bytes(buf)  # copia integra antes de apagar
    up = fila_enqueue(FILA_HOME, arts)   # slug UNIQUE: sem duplicar
    res = {'k': k, 'papers': c['papers'], 'added': up['added'],
           'duplicates': up['duplicates'], 'invalid': up['invalid'],
           'slugs': [a['slug'] for a in arts]}
    if up.get('over_capacity'):
        res['erro'] = 'fila local cheia, container NAO deletado'
        return res
    if up['invalid']:  # preserva e manda para correcao, nao para o TOP1
        inv = {x['slug'] for x in up['invalid']}
        (REC / f'invalidos-{k}.json').write_text(json.dumps(
            [a for a in arts if a['slug'] in inv], ensure_ascii=False))
    if test:
        up2 = fila_enqueue(FILA_HOME, arts)
        res['segunda_passagem'] = {'added': up2['added'],
                                   'duplicates': up2['duplicates']}
    st, body = req(f'/delete-container?k={k}', method='POST')
    res['delete_http'] = st
    if st != 200:
        res['erro'] = 'delete falhou (ja enfileirado, UNIQUE protege)'
    return res

if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--prefix', required=True, help='ex.: top0- ou muse78-')
    ap.add_argument('--leva', type=int, default=5,
                    help='containers por leva (pequeno: 1-20)')
    ap.add_argument('--test', action='store_true',
                    help='testa com 1 container antes de ligar')
    a = ap.parse_args()
    leva = 1 if a.test else max(1, min(20, a.leva))
    st, body = req(f'/containers?prefix={a.prefix}&limit={leva}')
    containers = json.loads(body)['containers'] if st == 200 else []
    print('leva', len(containers), 'containers')
    for c in containers:
        r = process(c, test=a.test)
        print(json.dumps(r, ensure_ascii=False))
        if r.get('erro'):
            print('PAROU:', r['erro']); sys.exit(1)
    print('leva ok; espera a fila local baixar antes da proxima leva')
