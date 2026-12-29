"""Перемикач мови, однаковий на всіх сторінках. Мови, їхній порядок і написи беремо з головної."""
import hashlib, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_index = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
NAMES = re.findall(r'<a class="lang-opt"[^>]*data-lang="(\w+)">([^<]+)</a>', _index)
LABELS = dict(re.findall(r"(\w+):'([^']+)'", re.search(r'LANG_LABELS *= *\{(.*?)\}', _index)[1]))


def menu(cur, url, only=None):
    items = ''.join(
        f'<a class="lang-opt{" active" if l == cur else ""}" href="{url(l)}" hreflang="{l}" lang="{l}" data-lang="{l}"{" aria-current=true" if l == cur else ""}>{n}</a>'
        for l, n in NAMES if not only or l in only)
    return (f'<!--lang--><div class="lang-switcher" id="langSwitcher"><button class="lang-toggle" type="button" aria-expanded="false" aria-controls="langDropdown" aria-label="Language">'
            f'🌐 <span>{LABELS[cur]}</span> <i class="arrow-icon">▼</i></button><div class="lang-dropdown" id="langDropdown">{items}</div></div><!--/lang-->')


def v(name):
    """Адреса файла з міткою вмісту: після зміни браузер бере новий, а не запам'ятований."""
    return f'/{name}?v=' + hashlib.md5(open(os.path.join(ROOT, name), 'rb').read()).hexdigest()[:8]
