#!/usr/bin/env python3
"""Мовні сторінки для пошуку: /uk/index.html, /ru/index.html … з index.html.

Пошук бачить лише те, що в HTML: переклад, який JS підставляє в браузері,
індексується погано. Тут переклад вписується в сторінку наперед (тексти
data-i18n, FAQ, мова, заголовок, опис, canonical). Плюс sitemap.xml.
Запуск після будь-якої зміни index.html або locales/*.json:
    python3 tools/build-lang-pages.py
"""
import json, os, re, html, runpy

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://eion.network'
LANGS = ['en','fr','de','ja','ko','zh','es','ar','pt','ru','tr','hi','vi','uk','id','th','tl','nl','pl','it','bn']
RTL = {'ar'}
OTHER_PAGES = ['privacy', 'terms', 'pricing', 'refunds', 'security', 'delete-account']


def url(l):
    return f'{SITE}/' if l == 'en' else f'{SITE}/{l}/'


def replace_inner(s, attr, t):
    """Вміст елементів з attr="ключ" - на t[ключ] (з урахуванням вкладених тегів)."""
    out, pos = [], 0
    for m in re.finditer(r'<([a-zA-Z0-9]+)\b[^>]*\b' + attr + r'="([^"]+)"[^>]*>', s):
        if m.start() < pos:
            continue
        tag, key = m.group(1).lower(), m.group(2)
        if key not in t or not isinstance(t[key], str):
            continue
        i, depth = m.end(), 1
        rx = re.compile(r'<(/?)' + tag + r'\b[^>]*?(/?)>', re.I)
        while depth:
            n = rx.search(s, i)
            if not n:
                raise SystemExit(f'не закрито <{tag}> для {key}')
            if n.group(1):
                depth -= 1
            elif not n.group(2):
                depth += 1
            i = n.end()
            end_inner = n.start()
        out.append(s[pos:m.end()]); out.append(t[key]); pos = end_inner
    out.append(s[pos:])
    return ''.join(out)


def strip(x):
    return html.unescape(re.sub(r'<[^>]+>', ' ', x)).replace('  ', ' ').strip()


def sub1(s, pat, rep):
    s2, n = re.subn(pat, lambda _: rep, s, count=1)
    if n != 1:
        raise SystemExit(f'не знайдено: {pat}')
    return s2


def main():
    src = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
    loc = {l: json.load(open(os.path.join(ROOT, 'locales', f'{l}.json'), encoding='utf-8')) for l in LANGS}
    legal = runpy.run_path(os.path.join(ROOT, 'tools', 'build-legal.py'))
    for l in LANGS:
        if l == 'en':
            continue
        t = dict(loc['en']); t.update(loc[l])
        s = replace_inner(src, 'data-i18n', t)
        s = re.sub(r'alt="[^"]*" data-alt="(\w+)"', lambda m: f'alt="EION: {html.escape(t[m[1]])}" data-alt="{m[1]}"', s)
        faq = ''.join(
            f'\n    <details class="faq-item">\n      <summary class="faq-q">{f["q"]}<span class="arrow" aria-hidden="true">+</span></summary>\n      <div class="faq-a">{f["a"]}</div>\n    </details>'
            for i, f in enumerate(t.get('faq', [])))
        s = sub1(s, r'<div class="faq-list" id="faqList"></div>', f'<div class="faq-list" id="faqList">{faq}</div>')
        title = html.escape(t['seo_title']); desc = html.escape(t['seo_desc'])
        s = sub1(s, r'<html lang="en" dir="ltr">', f'<html lang="{l}" dir="{"rtl" if l in RTL else "ltr"}">')
        s = sub1(s, r'<title>[^<]*</title>', f'<title>{title}</title>')
        s = sub1(s, r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{desc}">')
        s = sub1(s, r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{title}">')
        s = sub1(s, r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{desc}">')
        s = sub1(s, r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{url(l)}">')
        s = sub1(s, r'<script>/\*root-lang\*/.*?</script>\n', '')
        s = sub1(s, r'/img/og/en\.jpg', f'/img/og/{l}.jpg')
        s = sub1(s, r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{url(l)}">')
        s = sub1(s, r'<script>\n', f'<script>window.EION_PAGE_LANG = {json.dumps(l)};</script>\n<script>\n')
        if l in ('uk', 'ru'):  # знімки застосунку є трьома мовами
            s = s.replace('/img/app/en-', f'/img/app/{l}-')
        if l in legal['ready']():
            for p in OTHER_PAGES:
                s = s.replace(f'href="/{p}/"', f'href="/{l}/{p}/"')
        s = sub1(s, r'href="/dome/"', f'href="/{l}/dome/"')
        s = s.replace('<body>', f'<body class="lang-{l}">', 1)
        os.makedirs(os.path.join(ROOT, l), exist_ok=True)
        open(os.path.join(ROOT, l, 'index.html'), 'w', encoding='utf-8').write(
            f'<!-- Згенеровано tools/build-lang-pages.py з index.html - не правити вручну. -->\n' + s)

    alts = ''.join(f'\n    <xhtml:link rel="alternate" hreflang="{l}" href="{url(l)}"/>' for l in LANGS) + \
        f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{SITE}/"/>'
    dome, _ = runpy.run_path(os.path.join(ROOT, 'tools', 'build-dome.py'))['build'](LANGS, loc)
    dalts = ''.join(f'\n    <xhtml:link rel="alternate" hreflang="{l}" href="{u}"/>' for l, u in dome.items()) + \
        f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{SITE}/dome/"/>'
    items = [f'  <url>\n    <loc>{url(l)}</loc>{alts}\n  </url>' for l in LANGS]
    items += [f'  <url>\n    <loc>{u}</loc>{dalts}\n  </url>' for u in dome.values()]
    legal['build']()
    for p in OTHER_PAGES:
        us = {l: SITE + legal['href'](l, p) for l in legal['ready']()}
        a = ''.join(f'\n    <xhtml:link rel="alternate" hreflang="{l}" href="{u}"/>' for l, u in us.items()) + \
            f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{SITE}/{p}/"/>'
        items += [f'  <url>\n    <loc>{u}</loc>{a}\n  </url>' for u in us.values()]
    open(os.path.join(ROOT, 'sitemap.xml'), 'w', encoding='utf-8').write(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
        + '\n'.join(items) + '\n</urlset>\n')
    print(f'{len(LANGS) - 1} мовних сторінок + sitemap.xml')


if __name__ == '__main__':
    main()
