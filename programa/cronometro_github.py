#!/usr/bin/env python3
"""Cronômetro do limite do GitHub Pages (ordem de Paulo, 2026-12-19).

Limite flexível do GitHub Pages: 10 builds/hora por site. Cada push na main
= 1 build. Este programa conta as postagens (commits na main) da última hora
e decide:
- LIBERADO: pode publicar (chegou, publica na hora).
- SEGURADO: perto/acima do limite -> segura e junta o lote; libera sozinho
  quando a janela de 1 hora abrir (cronômetro mostra quanto falta).

Margem de segurança: segura a partir de 8/h (limite 10), para nunca bater.
Intervalo mínimo (ordem de Paulo, 2026-12-19 21:11): 12 minutos entre
postagens (60/12 = no máximo 5 postagens/hora, metade do limite), para
segurar e juntar o lote máximo em cada postagem em vez de postar picado.
Enquanto segurado (intervalo ou limite), nada se perde: e-mail/entrada
ficam na fila juntando e, ao liberar, tudo sai junto num push só
(1 build para o lote inteiro).

Uso:
  cronometro_github.py              # status legível (cronômetro)
  cronometro_github.py --json       # status em JSON
  cronometro_github.py pode         # exit 0 = liberado, exit 3 = segurado
  cronometro_github.py registrar    # anota 1 postagem feita agora (pós-push)
  cronometro_github.py --autoteste  # bateria de testes, sem rede

Contagem: API pública do GitHub (commits da main), com cache local de 5 min
em cronometro-estado.json (o vigia de 30s não queima a cota da API; entre
consultas o cronômetro anda pelo relógio). Postagens registradas localmente
entram na conta na hora, mesmo antes de a API enxergar o push.
Sem rede e sem cache: SEGURA (falha fechada) e tenta de novo no próximo ciclo.
"""
import json, sys, urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

BASE = Path(__file__).resolve().parent
ESTADO = BASE / 'cronometro-estado.json'
REPO = 'andradepsa/MATEMATICO10'
LIMITE = 10          # builds/hora do GitHub Pages (flexível)
SEGURA_EM = 8        # margem de 2: segura antes de chegar no limite
JANELA = 3600        # 1 hora, em segundos
CACHE_SEG = 300      # reconsulta a API no máximo a cada 5 min
INTERVALO = 12 * 60  # 12 min entre postagens: junta lote máximo (<=5/h)
FUSO = timezone(timedelta(hours=-3))  # America/Sao_Paulo


def avaliar(tempos, agora):
    """tempos: datetimes das postagens. agora: datetime. -> dict da decisão.

    Duas travas, vale a que liberar mais tarde:
    1) intervalo: última postagem há menos de 12 min -> segura juntando lote;
    2) limite: 8+ postagens na última hora (margem do limite de 10/h).
    """
    na_janela = sorted(t for t in tempos if 0 <= (agora - t).total_seconds() < JANELA)
    n = len(na_janela)
    passadas = [t for t in tempos if t <= agora]
    ultima = max(passadas) if passadas else None
    libera_intervalo = None
    if ultima and (agora - ultima).total_seconds() < INTERVALO:
        libera_intervalo = ultima + timedelta(seconds=INTERVALO)
    libera_limite = None
    if n >= SEGURA_EM:
        # libera quando saírem da janela as mais antigas até sobrar SEGURA_EM-1
        sair = n - (SEGURA_EM - 1)
        libera_limite = na_janela[sair - 1] + timedelta(seconds=JANELA + 1)
    candidatas = [x for x in (libera_intervalo, libera_limite) if x]
    base = {'postagens_ultima_hora': n, 'limite': LIMITE, 'segura_em': SEGURA_EM,
            'intervalo_minutos': INTERVALO // 60,
            'ultima_postagem': ultima.astimezone(FUSO).isoformat(timespec='seconds') if ultima else None}
    if not candidatas:
        return {**base, 'estado': 'LIBERADO', 'libera_em': None, 'faltam_segundos': 0}
    libera = max(candidatas)
    motivo = ('intervalo de 12min entre postagens, juntando lote máximo'
              if libera_intervalo and libera == libera_intervalo
              else 'limite de 10 postagens/hora (margem: segura em 8)')
    return {**base, 'estado': 'SEGURADO', 'motivo': motivo,
            'libera_em': libera.astimezone(FUSO).isoformat(timespec='seconds'),
            'faltam_segundos': max(0, int((libera - agora).total_seconds()))}

def _ler_estado():
    try:
        return json.loads(ESTADO.read_text())
    except Exception:
        return {'consultado_em': None, 'commits': [], 'registradas': []}


def _gravar_estado(e):
    ESTADO.write_text(json.dumps(e, ensure_ascii=False, indent=1))


def _consultar_api():
    req = urllib.request.Request(
        f'https://api.github.com/repos/{REPO}/commits?per_page=50',
        headers={'Accept': 'application/vnd.github+json', 'User-Agent': 'matematico10-cronometro'})
    with urllib.request.urlopen(req, timeout=15) as r:
        dados = json.load(r)
    return [c['commit']['author']['date'] for c in dados]


def status(agora=None, forcar=False):
    agora = agora or datetime.now(timezone.utc)
    e = _ler_estado()
    consultado = e.get('consultado_em')
    fresco = False
    if consultado and not forcar:
        idade = (agora - datetime.fromisoformat(consultado)).total_seconds()
        fresco = idade < CACHE_SEG
    if not fresco:
        try:
            e['commits'] = _consultar_api()
            e['consultado_em'] = agora.isoformat(timespec='seconds')
            _gravar_estado(e)
        except Exception as ex:
            if not e.get('commits'):
                return {'estado': 'SEGURADO', 'motivo': f'sem contagem (API falhou: {ex})',
                        'postagens_ultima_hora': None, 'limite': LIMITE,
                        'segura_em': SEGURA_EM, 'libera_em': None, 'faltam_segundos': None}
            # com cache velho: decide pelo cache (conservador, só segura a mais)
    tempos = []
    for iso in e.get('commits', []) + e.get('registradas', []):
        try:
            tempos.append(datetime.fromisoformat(iso.replace('Z', '+00:00')))
        except Exception:
            pass
    # registrada local que a API já enxerga não conta duas vezes (mesmo minuto)
    tempos = sorted(set(tempos))
    d = avaliar(tempos, agora)
    d['consultado_em'] = e.get('consultado_em')
    pausa = BASE / 'PAUSADO-POSTAGEM.txt'
    if pausa.exists():
        d['pausado'] = (pausa.read_text().strip().splitlines() or ['pausado'])[0]
        if d['estado'] == 'LIBERADO':
            d['estado'] = 'PAUSADO'
    return d


def registrar(agora=None):
    agora = agora or datetime.now(timezone.utc)
    e = _ler_estado()
    e.setdefault('registradas', []).append(agora.isoformat(timespec='seconds'))
    # poda: só a última hora importa
    e['registradas'] = [t for t in e['registradas']
                        if (agora - datetime.fromisoformat(t)).total_seconds() < JANELA]
    _gravar_estado(e)
    return status(agora)


def _fmt(d):
    if d['estado'] == 'PAUSADO':
        return (f"CRONOMETRO PAUSADO: {d['postagens_ultima_hora']}/{d['limite']} "
                f"na última hora — {d.get('pausado', 'postagem pausada')}")
    if d['estado'] == 'LIBERADO':
        return (f"CRONOMETRO LIBERADO: {d['postagens_ultima_hora']}/{d['limite']} "
                f"postagens na última hora (segura em {d['segura_em']}, "
                f"intervalo {d.get('intervalo_minutos', 12)}min) — pode publicar o lote junto")
    if d.get('faltam_segundos') is None:
        return f"CRONOMETRO SEGURADO: {d.get('motivo', 'sem contagem')} — lote junto na fila"
    m, s = divmod(d['faltam_segundos'], 60)
    hora = datetime.fromisoformat(d['libera_em']).strftime('%H:%M:%S')
    return (f"CRONOMETRO SEGURADO: {d['postagens_ultima_hora']}/{d['limite']} "
            f"postagens na última hora — {d.get('motivo', 'segurado')}; "
            f"lote junto na fila, libera às {hora} (faltam {m}min{s:02d}s)")


def autoteste():
    agora = datetime(2026, 12, 20, 0, 6, 0, tzinfo=timezone.utc)
    def ha(minutos):
        return agora - timedelta(minutes=minutos)
    casos = []
    def caso(nome, tempos, estado, n, faltam=None):
        d = avaliar(tempos, agora)
        ok = d['estado'] == estado and d['postagens_ultima_hora'] == n
        if faltam is not None:
            ok = ok and d['faltam_segundos'] == faltam
        casos.append((nome, ok, d))
    caso('zero postagem libera', [], 'LIBERADO', 0, 0)
    caso('ultima ha 1min segura 12min', [ha(1)], 'SEGURADO', 1, 11 * 60)
    caso('ultima ha 11min falta 1min', [ha(11)], 'SEGURADO', 1, 60)
    caso('ultima ha 11min59s falta 1s', [agora - timedelta(seconds=719)], 'SEGURADO', 1, 1)
    caso('ultima ha exatos 12min libera', [ha(12)], 'LIBERADO', 1, 0)
    caso('7 na hora, ultima ha 15min, libera', [ha(m) for m in range(15, 50, 5)], 'LIBERADO', 7, 0)
    caso('7 na hora, ultima ha 5min, intervalo segura', [ha(m) for m in range(5, 40, 5)],
         'SEGURADO', 7, 7 * 60)
    caso('8 na hora segura pelo limite', [ha(m) for m in range(15, 55, 5)],
         'SEGURADO', 8, 10 * 60 + 1)
    # 8 postagens, mais antiga há 40min: libera quando ela sair (20min+1s)
    caso('cronômetro 8x', [ha(40)] + [ha(m) for m in range(5, 40, 5)],
         'SEGURADO', 8, 20 * 60 + 1)
    # caso real 2026-12-19 21:06: 14 postagens em 42min -> segura
    caso('real 14/h segura', [ha(m) for m in (44, 42, 39, 38, 35, 35, 31, 27, 23, 7, 5, 4, 2, 2)],
         'SEGURADO', 14)
    # 14: libera quando saírem 7; 7ª mais antiga há 35min -> faltam 25min+1s
    caso('cronômetro 14x', [ha(m) for m in (44, 42, 39, 38, 36, 36, 35, 27, 23, 7, 5, 4, 2, 2)],
         'SEGURADO', 14, 25 * 60 + 1)
    caso('velha fora da janela não conta', [ha(61), ha(90), ha(15)], 'LIBERADO', 1, 0)
    caso('exatamente 60min já saiu', [ha(60)] * 8, 'LIBERADO', 0, 0)
    caso('futura não conta', [agora + timedelta(minutes=5)] * 9, 'LIBERADO', 0, 0)
    caso('10 no limite segura', [ha(m) for m in range(2, 22, 2)], 'SEGURADO', 10)
    falhas = [c for c in casos if not c[1]]
    for nome, ok, d in casos:
        print(('OK  ' if ok else 'FALHA'), nome, '->', d['estado'], d['postagens_ultima_hora'],
              'faltam', d['faltam_segundos'])
    print(f"AUTOTESTE {len(casos) - len(falhas)}/{len(casos)}")
    return 1 if falhas else 0


def main(argv):
    if '--autoteste' in argv:
        return autoteste()
    if 'registrar' in argv:
        d = registrar(); print(_fmt(d)); return 0
    d = status(forcar='--forcar' in argv)
    if '--json' in argv:
        print(json.dumps(d, ensure_ascii=False))
    else:
        print(_fmt(d))
    if 'pode' in argv:
        return 0 if d['estado'] == 'LIBERADO' else 3
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
