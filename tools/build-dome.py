#!/usr/bin/env python3
"""Сторінка гри КУПОЛ: /dome/ (англійська) і /<мова>/dome/. Тексти - tools/dome-texts.py і locales/*.json.
Окремо запускати не треба: викликає tools/build-lang-pages.py."""
import json, os, re, html, runpy, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lang_menu import menu as lang_menu, v

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://eion.network'
PLAY = 'https://play.google.com/store/apps/details?id=network.eion.app&amp;referrer=utm_source%3Deion.network%26utm_medium%3Ddome'
NOTO = {'ar': 'Arabic', 'ja': 'JP', 'ko': 'KR', 'zh': 'SC', 'hi': 'Devanagari', 'bn': 'Bengali', 'th': 'Thai'}
LOOKS = 'cossack kunoichi knight flamenca samurai cossackf hussar sari gladiator joan bedouin venice musket snow'.split()
SIZES = {'cossack': 86, 'kunoichi': 76, 'knight': 86, 'flamenca': 78, 'samurai': 86, 'cossackf': 72, 'hussar': 84, 'sari': 76, 'gladiator': 86, 'joan': 75, 'bedouin': 86, 'venice': 84, 'musket': 84, 'snow': 70}
CITY = [('shop', 'shop'), ('bar', 'bar'), ('fort', 'mage'), ('work', 'workshop'), ('dump', 'dump'), ('arena', 'arena'), ('tower', 'tower'), ('yard', 'yard')]


def legal(l):
    """Початок адреси службової сторінки: /de/ - якщо вона вже перекладена."""
    d = os.path.join(ROOT, 'tools', 'legal', l)
    return f'/{l}/' if l == 'uk' or l != 'en' and os.path.isdir(d) and len(os.listdir(d)) == 6 else '/'


def url(l):
    return '/dome/' if l == 'en' else f'/{l}/dome/'


def pair(name, w, h, alt=''):
    return ''.join(f'<img class="dn {t}" data-src="/img/dome/s-{name}-{t}.webp" width="{w}" height="{h}" loading="lazy" decoding="async" alt="{alt}">' for t in ('day', 'night'))


def build(langs, loc):
    T = runpy.run_path(os.path.join(ROOT, 'tools', 'dome-texts.py'))['T']
    index = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
    names = re.findall(r'<a class="lang-opt"[^>]*data-lang="(\w+)">([^<]+)</a>', index)
    icon = re.search(r'data-dl="play" class="btn-primary" rel="noopener">(<svg.*?</svg>)', index).group(1)
    assert sorted(l for l, _ in names) == sorted(langs) == sorted(T)
    alt = ''.join(f'<link rel="alternate" hreflang="{l}" href="{SITE}{url(l)}">\n' for l in langs) + f'<link rel="alternate" hreflang="x-default" href="{SITE}/dome/">'
    others = ' '.join(l for l in langs if l != 'en')
    for l in langs:
        t, c = T[l], {**loc['en'], **loc[l]}
        home = '/' if l == 'en' else f'/{l}/'
        e = lambda k: html.escape(t[k], quote=False)
        q = lambda k: html.escape(t[k])
        game = html.escape(c['nav_dome'])
        btn = f'<a class="btn" data-dl="play" href="{PLAY}" rel="noopener">{icon}Google Play</a>'
        menu = ''.join(f'<li><a href="{home}#{a}">{c[k]}</a></li>' for a, k in (('features', 'nav_features'), ('download', 'nav_download'))) + \
            f'<li><a href="{url(l)}" aria-current="page">{c["nav_dome"]}</a></li>' + \
            ''.join(f'<li><a href="{home}#{a}">{c[k]}</a></li>' for a, k in (('token', 'nav_token'), ('roadmap', 'nav_roadmap'), ('faq', 'nav_faq')))
        menu_html = lang_menu(l, url)
        redirect = '' if l != 'en' else "<script>(function(){var l;try{l=localStorage.getItem('eion_lang')}catch(e){return}l=l||(navigator.language||'en').slice(0,2).toLowerCase();if('" + others + "'.split(' ').indexOf(l)<0)return;location.replace('/'+l+'/dome/'+location.search+location.hash)})();</script>\n"
        noto = f'<link rel="stylesheet" href="/fonts/noto-{l}.css">\n' if l in NOTO else ''
        places = ''.join(f'<div class="place">{pair(img, 480, 640)}<div><h3>{e("n_" + n)}</h3><p>{e(n)}</p></div></div>\n' for n, img in CITY)
        looks = ''.join(f'<img src="/img/dome/l-{x}.webp" width="{SIZES[x]}" height="257" loading="lazy" decoding="async" alt="">' for x in LOOKS)
        styles = ''.join(f'<div><img src="/img/dome/l-{i}.webp" width="{SIZES[i]}" height="257" loading="lazy" alt=""><h3>{e(k)}</h3><p>{e(k + "_p")}</p></div>' for k, i in (('bra', 'gladiator'), ('sho', 'musket'), ('mag', 'venice')))
        page = f'''<!-- Згенеровано tools/build-dome.py - не правити вручну. -->
<!DOCTYPE html>
<html lang="{l}" dir="{'rtl' if l == 'ar' else 'ltr'}">
<head>
<meta charset="UTF-8">
{redirect}<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{q('seo_t')}</title>
<meta name="description" content="{q('seo_d')}">
<link rel="icon" href="/favicon.ico" sizes="32x32">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="canonical" href="{SITE}{url(l)}">
{alt}
<meta property="og:title" content="{q('seo_t')}">
<meta property="og:description" content="{q('seo_d')}">
<meta property="og:image" content="{SITE}/img/og/dome.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:url" content="{SITE}{url(l)}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="EION">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="/fonts/fonts.css">
{noto}<link rel="stylesheet" href="{v("dome.css")}">
<link rel="stylesheet" href="{v("lang.css")}">
</head>
<body>
<nav aria-label="EION"><a class="brand" href="{home}">EION</a><ul class="nav-links" id="navLinks">{menu}</ul>
<div class="nav-right">{menu_html}
<button class="burger" type="button" aria-label="Menu" aria-expanded="false" aria-controls="navLinks"><i></i><i></i><i></i></button></div></nav>
<main>
<section class="hero"><div class="in">
<div><h1>{c['dome_title']}</h1><p class="lead">{c['dome_desc']}</p>{btn}<p class="how">{c['dome_how']}</p></div>
<div class="view">{pair('city', 900, 1170, game + ': ' + q('n_zone1'))}<div class="sw"><button type="button" data-n="0" aria-pressed="true">{e('day')}</button><button type="button" data-n="1" aria-pressed="false">{e('night')}</button></div></div>
</div></section>
<section class="fight"><div class="in">
<div class="stage" aria-hidden="true"><div class="ftr a"></div><div class="ftr b"></div></div>
<div><h2>{e('fight_t')}</h2><p>{e('fight_p')}</p><ul class="costs"><li><b>2</b>{e('step')}</li><li><b>4</b>{e('fist')}</li><li><b>5</b>{e('aim')}</li></ul></div>
</div></section>
<section><div class="in"><h2>{e('st_t')}</h2><div class="styles">{styles}</div></div></section>
<section class="join"><div class="in"><h2>{e('city_t')}</h2><div class="places">
{places}</div></div></section>
<section class="looks"><div class="in"><h2>{e('look_t')}</h2><p>{e('look_p')}</p></div><div class="row" tabindex="0" role="group" aria-label="{q('look_t')}">{looks}</div></section>
<section class="path"><div class="in">
<div><h2>{e('path_t')}</h2><ol><li><h3>{e('n_zone1')}</h3><p>{e('p1')}</p></li><li><h3>{e('gua')}</h3><p>{e('gua_p')}</p></li><li><h3>{e('n_zone2')}</h3><p>{e('p2')}</p></li></ol></div>
<div class="view">{pair('zone', 640, 640, game + ': ' + q('n_zone2'))}</div>
</div></section>
<section class="join"><div class="in qa"><div><h3>{e('q1')}</h3><p>{e('a1')}</p></div><div><h3>{e('q2')}</h3><p>{e('a2')}</p></div></div></section>
<section class="end"><div class="in"><p>{c['dome_how']}</p>{btn}</div></section>
</main>
<footer><a href="{home}">eion.network</a><a href="{legal(l)}privacy/">{c['footer_privacy']}</a><a href="{legal(l)}terms/">{c['footer_terms']}</a><a href="mailto:support@eion.network">{c['footer_support']}</a><div>© 2026 EION</div></footer>
<script src="{v("dome.js")}"></script>
<script src="{v("lang.js")}"></script>
</body>
</html>
'''
        d = os.path.join(ROOT, url(l).strip('/'))
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(page)
    return {l: SITE + url(l) for l in langs}, {l: T[l]['more'] for l in langs}
