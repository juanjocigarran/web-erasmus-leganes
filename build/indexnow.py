"""Aviso IndexNow (Bing, Yandex, Seznam, Naver…) de las URL cambiadas.

Uso:
  python3 build/indexnow.py --diff BASE HEAD   # URL de los HTML de docs/ cambiados entre dos commits
  python3 build/indexnow.py --staged           # URL de los HTML de docs/ preparados para commit
  python3 build/indexnow.py --all              # todas las URL del sitemap
  Añade --dry-run para ver la lista sin enviarla.

Espera a que GitHub Pages sirva el fichero de clave antes de avisar.
Google no usa IndexNow: para Google sigue valiendo el sitemap.
"""
import json, os, re, subprocess, sys, time, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
DOCS = os.path.join(os.path.dirname(HERE), 'docs')
HOST = 'tinbye.online'
KEY = 'efa08b5cbf79aeae27f878fa429835bf'
KEY_URL = f'https://{HOST}/{KEY}.txt'
ENDPOINT = 'https://api.indexnow.org/indexnow'


def git(*a):
    return subprocess.run(['git', *a], capture_output=True, text=True, check=True).stdout.split('\n')


def to_url(path):
    """docs/es/x/index.html → https://host/es/x/ (None si no es página indexable)."""
    if not path.startswith('docs/') or not path.endswith('.html') or path.endswith('404.html'):
        return None
    full = os.path.join(os.path.dirname(DOCS), path)
    if not os.path.exists(full):
        return None  # borrada: el rastreador verá el 404 por su cuenta
    html = open(full, encoding='utf-8').read()
    if re.search(r'<meta name="robots" content="noindex', html) or 'location.replace' in html:
        return None  # noindex o página de redirección por idioma
    rel = path[len('docs/'):]
    rel = rel[:-len('index.html')] if rel.endswith('index.html') else rel
    return f'https://{HOST}/{rel}'


def from_sitemap():
    xml = open(os.path.join(DOCS, 'sitemap.xml'), encoding='utf-8').read()
    return re.findall(r'<loc>([^<]+)</loc>', xml)


def wait_key(tries=20, pause=15):
    for _ in range(tries):
        try:
            with urllib.request.urlopen(KEY_URL, timeout=20) as r:
                if r.read().decode().strip() == KEY:
                    return True
        except Exception:
            pass
        time.sleep(pause)
    return False


def main(argv):
    dry = '--dry-run' in argv
    if '--all' in argv:
        urls = from_sitemap()
    elif '--staged' in argv:
        urls = [to_url(p) for p in git('diff', '--cached', '--name-only', '--', 'docs')]
    elif '--diff' in argv:
        i = argv.index('--diff')
        base, head = argv[i + 1], argv[i + 2]
        if not base or set(base) == {'0'}:
            print('Sin commit base: no se avisa.'); return 0
        urls = [to_url(p) for p in git('diff', '--name-only', base, head, '--', 'docs')]
    else:
        print(__doc__); return 2
    urls = sorted({u for u in urls if u})
    if not urls:
        print('No hay URL que avisar.'); return 0
    print(f'{len(urls)} URL:'); print('\n'.join(urls))
    if dry:
        return 0
    if not wait_key():
        print(f'La clave {KEY_URL} no responde: no se avisa.'); return 1
    time.sleep(60)  # margen para que GitHub Pages publique el resto del despliegue
    body = json.dumps({'host': HOST, 'key': KEY, 'keyLocation': KEY_URL, 'urlList': urls[:10000]}).encode()
    req = urllib.request.Request(ENDPOINT, data=body, headers={'Content-Type': 'application/json; charset=utf-8'})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            print('IndexNow:', r.status); return 0
    except urllib.error.HTTPError as err:
        print('IndexNow:', err.code, err.read().decode()[:300]); return 0 if err.code in (200, 202) else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
