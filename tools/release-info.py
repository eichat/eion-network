#!/usr/bin/env python3
"""Версія, дата, розмір і SHA-256 файлів у блоці «Завантажити» - з опублікованого релізу.

Запускати ПІСЛЯ заливки нових APK/AppImage (суми бере GitHub, номер - з аргументу):
    python3 tools/release-info.py "1.0.0 (466)" && python3 tools/build-lang-pages.py
Якщо оновлено лише один файл: другим аргументом apk або img (Linux: AppImage і .deb) - версія іншого лишається.
"""
import json, os, re, sys, urllib.request

F = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'index.html')
R = json.load(urllib.request.urlopen('https://api.github.com/repos/eichat/eion-network/releases/latest', timeout=30))
A = {a['name']: a for a in R['assets']}
s = open(F, encoding='utf-8').read()


def put(key, val):
    global s
    s, n = re.subn(rf'(<[a-z]+ [^>]*data-rel="{key}"[^>]*>)[^<]*', lambda m: m.group(1) + val, s)
    if n != 1:
        raise SystemExit(f'data-rel="{key}": знайдено {n}')


if len(sys.argv) not in (2, 3) or sys.argv[2:] not in ([], ['apk'], ['img']) or not re.fullmatch(r'\d+\.\d+\.\d+ \(\d+\)', sys.argv[1]):
    raise SystemExit('вкажіть версію: "1.0.0 (466)" [apk|img]')
for key in {'apk': ['apk'], 'img': ['img', 'deb']}.get(''.join(sys.argv[2:]), ['apk', 'img', 'deb']):
    put(key + '-ver', sys.argv[1])
put('date', max(a['updated_at'] for a in A.values())[:10])
for key, name in (('apk', 'EION.apk'), ('img', 'EION-x86_64.AppImage'), ('deb', 'EION_amd64.deb')):
    a = A[name]; algo, h = a['digest'].split(':')
    assert algo == 'sha256' and re.fullmatch(r'[0-9a-f]{64}', h)
    put(key + '-size', f"{a['size'] / 1e6:.0f} MB"); put(key + '-sha', h)
    print(name, h)
open(F, 'w', encoding='utf-8').write(s)
