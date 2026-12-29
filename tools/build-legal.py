#!/usr/bin/env python3
"""Службові сторінки (політика, умови, ціни…) усіма мовами сайту: /de/privacy/ …

Джерело - англійська частина <сторінка>/index.html; переклади - tools/legal/<мова>/<сторінка>.txt,
рядок на шматок у тому самому порядку, що tools/legal/en/ (рядок «@4-20» - узяти з locales/<мова>.json).
Українська й англійська беруться просто зі сторінки. Змінилось джерело - переклад перестає
збігатися з tools/legal/en/, і збірка каже, які рядки оновити.
    python3 tools/build-legal.py
"""
import html, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lang_menu import menu, v
from legal_parts import PAGES, section, split

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://eion.network'
LANGS = ['en','fr','de','ja','ko','zh','es','ar','pt','ru','tr','hi','vi','uk','id','th','tl','nl','pl','it','bn']
RTL = {'ar'}
FOOT = {'privacy':'footer_privacy','terms':'footer_terms','pricing':'footer_pricing','refunds':'footer_refunds',
  'security':'footer_security','delete-account':'footer_delete'}


def rd(*p):
    return open(os.path.join(ROOT, *p), encoding='utf-8').read()


def href(l, p):
    return f'/{p}/' if l == 'en' else f'/{l}/{p}/'


def tags(t):
    return sorted(re.findall(r'<[^>]+>', t))


def translated(l, page, parts, loc):
    en = rd('tools', 'legal', 'en', f'{page}.txt').splitlines()
    src = [' '.join(t.split()) for t, on in parts if on]
    if en != src:
        bad = [i + 1 for i, (a, b) in enumerate(zip(en, src)) if a != b][:10]
        raise SystemExit(f'{page}: джерело змінилось (рядки {bad}, було {len(en)}, стало {len(src)}) - оновити переклади й tools/legal/en')
    lines = []
    for ln in rd('tools', 'legal', l, f'{page}.txt').splitlines():
        m = re.fullmatch(r'@(\d+)-(\d+)', ln)
        lines += [None] * (int(m[2]) - int(m[1]) + 1) if m else [ln]
    if len(lines) != len(src):
        raise SystemExit(f'{l}/{page}: рядків {len(lines)}, треба {len(src)}')
    out, i = [], 0
    for t, on in parts:
        if not on:
            out.append(t); continue
        v = lines[i]; i += 1
        if v is not None:
            if tags(v) != tags(src[i - 1]):
                raise SystemExit(f'{l}/{page}:{i}: теги не збігаються\n  {src[i-1]}\n  {v}')
            t = v
        out.append(t)
    s = ''.join(out)
    return re.sub(r'(<(\w+)[^>]*\bdata-enc="(\w+)"[^>]*>)(.*?)(</\2>)', lambda m: m[1] + loc.get('enc_' + m[3], m[4]) + m[5], s, flags=re.S)


def ready():
    """Мови, якими готові всі сторінки: лише вони в списку й на головній."""
    return [l for l in LANGS if l in ('en', 'uk') or all(os.path.exists(os.path.join(ROOT, 'tools', 'legal', l, f'{p}.txt')) for p in PAGES)]


def picker(l, page):
    return menu(l, lambda x: href(x, page), ready())


def build():
    n = 0
    langs = ready()
    scripts = f'<script src="{v("service.js")}"></script>\n<script src="{v("lang.js")}"></script>'
    for page in PAGES:
        src = rd(page, 'index.html')
        src = re.sub(r'<!--lang-->.*?<!--/lang-->', lambda _: picker('en', page), src, count=1, flags=re.S)
        src = re.sub(r'<link rel="stylesheet" href="/lang\.css[^>]*>\n', '', src)
        src = re.sub(r'<link rel="stylesheet" href="/service\.css[^>]*>', f'<link rel="stylesheet" href="{v("service.css")}">\n<link rel="stylesheet" href="{v("lang.css")}">', src)
        src = re.sub(r'<script src="/service\.js[^>]*></script>(\n<script src="/lang\.js[^>]*></script>)?', scripts, src)
        open(os.path.join(ROOT, page, 'index.html'), 'w', encoding='utf-8').write(src)
        en_sec = section(src)
        uk_sec = re.search(r'<section id="uk" role="main" hidden>\n(.*?)\n</section>', src, re.S).group(1)
        parts = split(en_sec)
        for l in langs:
            if l == 'en':
                continue
            loc = json.loads(rd('locales', 'en.json')); loc.update(json.loads(rd('locales', f'{l}.json')))
            sec = uk_sec if l == 'uk' else translated(l, page, parts, loc)
            sec = re.sub(r'id="([\w-]+)-en"', r'id="\1"', sec)
            sec = re.sub(r'(href="[^"]*#[\w-]+)-en"', r'\1"', sec)
            for x in PAGES:
                sec = sec.replace(f'href="/{x}/', f'href="/{l}/{x}/')
            title = re.sub(r'<[^>]+>', '', re.search(r'<h1[^>]*>(.*?)</h1>', sec, re.S)[1]).strip() + ' - EION'
            first = [t for t, on in split(sec) if on and len(t) > 60] if l != 'uk' else re.findall(r'<p(?: [^>]*)?>(.*?)</p>', sec, re.S)
            desc = html.escape(html.unescape(re.sub(r'<[^>]+>', '', next((t for t in first if len(t) > 60), title))).strip()[:155])
            head = src[:src.index('<body>')]
            head = head.replace('<html lang="en">', f'<html lang="{l}" dir="{"rtl" if l in RTL else "ltr"}">', 1)
            head = re.sub(r'<title>.*?</title>', f'<title>{title}</title>', head)
            head = re.sub(r'(<meta (?:name="description"|property="og:description") content=")[^"]*', lambda m: m[1] + desc, head)
            head = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m[1] + title, head)
            head = re.sub(r'(<link rel="canonical" href="|<meta property="og:url" content=")[^"]*', lambda m: m[1] + SITE + href(l, page), head)
            head = head.replace('/img/og/en.jpg', f'/img/og/{l}.jpg')
            if os.path.exists(os.path.join(ROOT, 'fonts', f'noto-{l}.css')):
                head = head.replace('</head>', f'<link rel="stylesheet" href="/fonts/noto-{l}.css">\n</head>')
            home = f'/{l}/'
            nav = ''.join(f'\n    <li><a href="{u}">{loc[k]}</a></li>' for u, k in (
                (home + '#features', 'nav_features'), (home + '#download', 'nav_download'), (home + 'dome/', 'nav_dome'),
                (href(l, 'pricing'), 'footer_pricing'), (home + '#roadmap', 'nav_roadmap'), (home + '#faq', 'nav_faq')))
            foot = '·'.join([f'<a href="{home}">eion.network</a>'] + [f'<a href="{href(l, x)}">{loc[FOOT[x]]}</a>' for x in PAGES])
            os.makedirs(os.path.join(ROOT, l, page), exist_ok=True)
            open(os.path.join(ROOT, l, page, 'index.html'), 'w', encoding='utf-8').write(
                '<!-- Згенеровано tools/build-legal.py - не правити вручну. -->\n' + head + f'''<body class="lang-{l}">
<nav id="nav"><a class="brand" href="{home}">EION</a>
  <ul class="nav-links" id="navLinks">{nav}
  </ul>
  <div class="nav-right">
    {picker(l, page)}
    <button class="burger" id="burger" type="button" aria-label="Menu" aria-expanded="false" aria-controls="navLinks"><i></i><i></i><i></i></button>
  </div>
</nav>
<div class="wrap">
<div class="glow"></div>
<section role="main">
{sec}
</section>
<footer>
  {foot}
  <p style="margin-top:14px">© 2026 EION</p>
</footer>
</div>
{scripts}
</body>
</html>
''')
            n += 1
    print(f'{n} службових сторінок')
    return n


if __name__ == '__main__':
    build()
