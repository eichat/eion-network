#!/usr/bin/env python3
"""Шрифти Noto для писемностей, яких нема в Onest, - на своєму сайті, а не з Google.

Беремо лише знаки, що є в текстах сайту цією мовою; новий знак, якого тут нема,
браузер покаже системним шрифтом. Запускати після зміни текстів ar/ja/ko/zh/hi/bn/th:
    python3 tools/fetch-noto.py
"""
import json, os, re, urllib.parse, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FAM = {'ar': 'Arabic', 'ja': 'JP', 'ko': 'KR', 'zh': 'SC', 'hi': 'Devanagari', 'bn': 'Bengali', 'th': 'Thai'}
UA = {'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64; rv:140.0) Gecko/20100101 Firefox/140.0'}


def get(u):
    return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60).read()


for l, f in FAM.items():
    txt = open(os.path.join(ROOT, 'locales', l + '.json'), encoding='utf-8').read()
    p = os.path.join(ROOT, l, 'dome', 'index.html')
    if os.path.exists(p):
        txt += open(p, encoding='utf-8').read()
    fam = 'https://fonts.googleapis.com/css2?family=Noto+Sans+' + f + ':wght@400..700&display=swap'
    css = ['/* Noto Sans, ліцензія OFL. Згенеровано tools/fetch-noto.py */']
    if l in ('ja', 'ko', 'zh'):
        ch = sorted({c for c in txt if ord(c) > 0x2E7F and ord(c) < 0x1F000})
        parts = [ch[i:i + 400] for i in range(0, len(ch), 400)]
        urls = [(fam + '&text=' + urllib.parse.quote(''.join(c)), c) for c in parts]
    else:  # складне письмо: потрібні лігатури, тож беремо цілий набір писемності
        urls = [(fam, None)]
    total = 0
    for i, (u, chars) in enumerate(urls):
        s = get(u).decode()
        blocks = re.findall(r'(?:/\* ([\w\-]+) \*/\s*)?@font-face \{(.*?)\}', s, re.S)
        if chars is None:
            blocks = [b for b in blocks if b[0] == {'ar': 'arabic', 'hi': 'devanagari', 'bn': 'bengali', 'th': 'thai'}[l]]
        assert len(blocks) == 1, (l, len(blocks))
        body = blocks[0][1]
        src = re.search(r"url\((https://fonts\.gstatic\.com/[^)]+)\)", body)[1]
        data = get(src)
        assert data[:4] == b'wOF2', l
        name = f'noto-{l}{i if len(urls) > 1 else ""}.woff2'
        open(os.path.join(ROOT, 'fonts', name), 'wb').write(data); total += len(data)
        rng = ', '.join(f'U+{ord(c):X}' for c in chars) if chars else re.search(r'unicode-range: ([^;]+);', body)[1]
        css.append(f"@font-face {{ font-family: 'Noto Sans {f}'; font-weight: 400 700; font-display: swap; src: url({name}) format('woff2'); unicode-range: {rng}; }}")
    open(os.path.join(ROOT, 'fonts', f'noto-{l}.css'), 'w', encoding='utf-8').write('\n'.join(css) + '\n')
    print(l, len(urls), total // 1024, 'КБ')
