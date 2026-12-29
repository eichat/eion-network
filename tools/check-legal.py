#!/usr/bin/env python3
"""Перевірка перекладу службових сторінок: python3 tools/check-legal.py fr [es …] - рядки, теги, числа, тире."""
import os, re, sys
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'legal')
D = {ord(c): str(i % 10) for z in ('٠١٢٣٤٥٦٧٨٩', '۰۱۲۳۴۵۶۷۸۹', '०१२३४५६७८९', '০১২৩৪৫৬৭৮৯', '๐๑๒๓๔๕๖๗๘๙') for i, c in enumerate(z)}
bad = 0
def nums(t):
    t = re.sub(r'<[^>]+>', ' ', t).translate(D)
    t = re.sub(r'(?<=\d)[.,\s\u00a0\u202f٬٫](?=\d)', '', t)
    return sorted(re.findall(r'\d+', t))
for l in sys.argv[1:]:
    for f in sorted(os.listdir(os.path.join(R, 'en'))):
        p = os.path.join(R, l, f)
        if not os.path.exists(p):
            print(l, f, 'нема файлу'); bad += 1; continue
        en = open(os.path.join(R, 'en', f), encoding='utf-8').read().splitlines()
        tr = []
        for ln in open(p, encoding='utf-8').read().splitlines():
            m = re.fullmatch(r'@(\d+)-(\d+)', ln)
            tr += [None] * (int(m[2]) - int(m[1]) + 1) if m else [ln]
        if len(en) != len(tr):
            print(l, f, f'рядків {len(tr)}, треба {len(en)}'); bad += 1
        for i, (a, b) in enumerate(zip(en, tr), 1):
            if b is None: continue
            e = []
            if not b.strip(): e.append('порожньо')
            if sorted(re.findall(r'<[^>]+>', a)) != sorted(re.findall(r'<[^>]+>', b)): e.append('теги')
            if nums(a) != nums(b): e.append(f'числа {nums(a)} / {nums(b)}')
            if '—' in b or '–' in b: e.append('довге тире')
            if len(re.sub(r'<[^>]+>', '', a)) > 40 and a == b: e.append('не перекладено')
            if len(a) > 200 and len(b) < len(a) * (.25 if l in ('ja', 'zh', 'ko') else .6): e.append(f'закоротко {len(b)}/{len(a)}')
            for w in ('EION', 'Premium', 'EIM', 'Google Play', 'App Store', 'X25519', 'HKDF-SHA256', 'AES-256-GCM', 'DTLS-SRTP', 'support@eion.network'):
                if w in a and w not in b and not (w == 'Premium' and l in ('ar', 'hi', 'bn', 'ja', 'th', 'ko', 'zh')): e.append('нема ' + w)
            if e: print(f'{l}/{f}:{i}', '; '.join(e)); bad += 1
print('помилок:', bad); sys.exit(bool(bad))
