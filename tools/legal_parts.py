"""Розбір англійської частини службової сторінки на шматки для перекладу.

Шматок - вміст найменшого блоку (заголовок, абзац, пункт списку, клітинка).
Порядок шматків = порядок рядків у tools/legal/<мова>/<сторінка>.txt.
"""
import re

BLOCK = 'h1|h2|h3|h4|p|li|td|th|summary|figcaption|div|span'
PAGES = ['privacy', 'terms', 'pricing', 'refunds', 'security', 'delete-account']


def section(page_html):
    m = re.search(r'<section id="en" role="main" hidden>\n(.*?)\n</section>', page_html, re.S)
    return m.group(1)


def split(sec):
    """[(текст, чи перекладати)] - склеєні разом дають рівно sec."""
    out, pos = [], 0
    rx = re.compile(r'<(h1|h2|h3|h4|p|li|td|th|summary|figcaption|div)\b[^>]*>((?:(?!<(?:h1|h2|h3|h4|p|li|td|th|ul|ol|table|tr|summary|figcaption|div|svg)\b).)*?)</\1>', re.S)
    for m in rx.finditer(sec):
        t = m.group(2)
        if not re.search(r'[A-Za-z]{2}', re.sub(r'<[^>]+>', '', t)):
            continue
        out.append((sec[pos:m.start(2)], False)); out.append((t, True)); pos = m.end(2)
    out.append((sec[pos:], False))
    return out
