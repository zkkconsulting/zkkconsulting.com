"""Free local SEO audit for this static site. No accounts, no credits.

Checks every public page on disk: title and description length, one H1,
self canonical, valid JSON-LD, image alt text, broken internal links,
duplicate titles/descriptions, sitemap coverage and orphan pages.

    python3 ops/seo_audit.py            # report, exit 1 if any error
    python3 ops/seo_audit.py --indexnow # also ping IndexNow (Bing, Yandex...) with every sitemap URL
"""
import glob, json, os, re, sys, urllib.parse, urllib.request
from html.parser import HTMLParser

SITE = 'https://zkkconsulting.com'
SKIP = ('app/', 'ops/', 'social/', 'node_modules/', '.')
INDEXNOW_KEY = '7c881a0d1cfe4ddd842e8db863aff03e'


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.title, self.desc, self.canon, self.robots = '', None, None, ''
        self.h1, self.links, self.noalt, self.ld = 0, [], 0, []
        self._in, self._buf = None, ''

    def handle_starttag(self, tag, a):
        a = dict(a)
        if tag == 'title' or (tag == 'script' and a.get('type') == 'application/ld+json'):
            self._in, self._buf = tag, ''
        elif tag == 'meta' and a.get('name') == 'description':
            self.desc = a.get('content', '')
        elif tag == 'meta' and a.get('name') == 'robots':
            self.robots = a.get('content', '')
        elif tag == 'link' and a.get('rel') == 'canonical':
            self.canon = a.get('href')
        elif tag == 'h1':
            self.h1 += 1
        elif tag == 'a' and a.get('href'):
            self.links.append(a['href'])
        elif tag == 'img' and a.get('alt') is None:
            self.noalt += 1

    def handle_data(self, d):
        if self._in:
            self._buf += d

    def handle_endtag(self, tag):
        if tag == self._in:
            if tag == 'title':
                self.title = self._buf.strip()
            else:
                self.ld.append(self._buf)
            self._in = None


def url_of(f):
    return '/' + f[:-len('index.html')]


def main():
    files = [f for f in glob.glob('**/index.html', recursive=True) if not f.startswith(SKIP)]
    pages = {}
    for f in files:
        p = Page(); p.feed(open(f, encoding='utf-8').read()); pages[url_of(f)] = p
    sitemap = set(re.findall(r'<loc>' + re.escape(SITE) + r'([^<]*)</loc>', open('sitemap.xml').read()))
    errors, warns, inbound = [], [], {u: 0 for u in pages}

    for u, p in pages.items():
        if 'noindex' in p.robots:  # redirect stubs and private pages
            continue
        title = p.title.replace('&amp;', '&')
        if not title: errors.append(f'{u}: missing title')
        elif len(title) > 60: warns.append(f'{u}: title {len(title)} chars (max 60)')
        if p.desc is None: errors.append(f'{u}: missing meta description')
        elif not 70 <= len(p.desc) <= 160: warns.append(f'{u}: description {len(p.desc)} chars (70-160)')
        if p.h1 != 1: errors.append(f'{u}: {p.h1} H1 tags')
        if 'noindex' not in p.robots:
            if p.canon != SITE + u: errors.append(f'{u}: canonical is {p.canon}')
            if u not in sitemap: warns.append(f'{u}: not in sitemap.xml')
        for block in p.ld:
            try: json.loads(block)
            except ValueError as e: errors.append(f'{u}: invalid JSON-LD ({e})')
        if p.noalt: warns.append(f'{u}: {p.noalt} images without alt')
        for h in p.links:
            h = h.replace(SITE, '')
            if not h.startswith('/') or h.startswith('//'): continue
            path = urllib.parse.unquote(h.split('#')[0].split('?')[0])
            if path.endswith('/') and path not in pages and not os.path.exists(path.lstrip('/') + 'index.html'):
                errors.append(f'{u}: broken link {h}')
            elif not path.endswith('/') and not os.path.exists(path.lstrip('/')):
                errors.append(f'{u}: broken link {h}')
            if path in inbound and path != u: inbound[path] += 1

    for kind in ('title', 'desc'):
        seen = {}
        for u, p in pages.items():
            if 'noindex' not in p.robots: seen.setdefault(getattr(p, kind), []).append(u)
        for v, us in seen.items():
            if v and len(us) > 1: warns.append(f'duplicate {kind}: {", ".join(us)}')
    for u in sitemap - set(pages): errors.append(f'sitemap lists missing page {u}')
    for u, n in inbound.items():
        if n == 0 and u != '/' and u in sitemap: warns.append(f'{u}: orphan (no internal links in)')

    for e in errors: print('ERROR ', e)
    for w in warns: print('WARN  ', w)
    print(f'\n{len(pages)} pages, {len(sitemap)} in sitemap, {len(errors)} errors, {len(warns)} warnings')

    if '--indexnow' in sys.argv:
        body = json.dumps({'host': 'zkkconsulting.com', 'key': INDEXNOW_KEY,
                           'keyLocation': f'{SITE}/{INDEXNOW_KEY}.txt',
                           'urlList': sorted(SITE + u for u in sitemap)}).encode()
        req = urllib.request.Request('https://api.indexnow.org/indexnow', body,
                                     {'Content-Type': 'application/json; charset=utf-8'})
        print('IndexNow:', urllib.request.urlopen(req).status)
    return 1 if errors else 0


if __name__ == '__main__':
    sys.exit(main())
