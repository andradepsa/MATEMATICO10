#!/usr/bin/env python3
"""Chegada automática: entrada-json/*.json|*.zip -> valida -> gera -> publica.
Sem IA, sem token: roda no GitHub Actions a cada push em entrada-json/.
Aprovado vira projetos/B/<slug>.html + sitemap.xml; entrada arquivada em
entrada-json/processados/. Reprovado/duplicado/tema semelhante: não publica,
arquivado em entrada-json/reprovados/ com o motivo no relatório.
Uso: automatico.py [--repo RAIZ] (padrão: pasta acima de programa/)"""
import argparse, json, shutil, subprocess, sys, tempfile
from datetime import datetime, timezone
from pathlib import Path

def main():
    a = argparse.ArgumentParser(); a.add_argument('--repo', default=None); x = a.parse_args()
    repo = Path(x.repo).resolve() if x.repo else Path(__file__).resolve().parent.parent
    entrada = repo / 'entrada-json'
    arquivos = sorted([*entrada.glob('*.json'), *entrada.glob('*.zip')])
    # ultimo-relatorio.json é saída, não entrada
    arquivos = [f for f in arquivos if f.name != 'ultimo-relatorio.json']
    if not arquivos:
        print('AUTOMATICO: nada na entrada'); return 0
    carimbo = datetime.now(timezone.utc).strftime('%Y%m%d-%H%M%S')
    with tempfile.TemporaryDirectory() as td:
        out = Path(td) / 'publish'
        r = subprocess.run([sys.executable, str(Path(__file__).parent / 'publicar_lote.py'),
                            '--sitemap', str(repo / 'sitemap.xml'), '--out', str(out),
                            *[str(f) for f in arquivos]], capture_output=True, text=True)
        print(r.stdout, end=''); print(r.stderr, end='', file=sys.stderr)
        if r.returncode != 0:
            print('AUTOMATICO: falha no lote, entradas preservadas'); return r.returncode
        rel = json.loads(Path(str(out) + '.relatorio.json').read_text(encoding='utf-8'))
        aprovados = rel.get('aprovados', [])
        if aprovados:
            destino = repo / 'projetos' / 'B'; destino.mkdir(parents=True, exist_ok=True)
            for ap in aprovados:
                shutil.copy2(out / 'projetos' / 'B' / f"{ap['slug']}.html", destino / f"{ap['slug']}.html")
            shutil.copy2(out / 'sitemap.xml', repo / 'sitemap.xml')
        rel['quando_utc'] = carimbo
        rel['entradas'] = [f.name for f in arquivos]
        (entrada / 'ultimo-relatorio.json').write_text(
            json.dumps(rel, ensure_ascii=False, indent=1), encoding='utf-8')
        # arquiva entradas: pacote com algum aprovado -> processados; só reprovado -> reprovados
        nomes_ok = {ap['slug'] for ap in aprovados}
        for f in arquivos:
            tem_ok = f.suffix == '.zip' and bool(aprovados) or f.stem in nomes_ok
            pasta = entrada / ('processados' if tem_ok else 'reprovados') / carimbo
            pasta.mkdir(parents=True, exist_ok=True)
            shutil.move(str(f), pasta / f.name)
    print(f"AUTOMATICO: {len(aprovados)} publicados, "
          f"{len(rel.get('reprovados_ou_duplicados', []))} barrados, fila zerada")
    for ap in aprovados: print('PUBLICADO', ap['url'])
    return 0

if __name__ == '__main__':
    sys.exit(main())
