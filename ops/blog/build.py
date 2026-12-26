"""Build /blogs/ (index + one page per post) from ops/blog/posts/*.md.

Run from anywhere:  python3 ops/blog/build.py
A post file is front matter between --- lines, then a small Markdown body:
## headings, paragraphs, "1. " lists, **bold**, [text](url). Slug = file name minus the date prefix.
Optional seo_title / seo_desc set the search title (43 characters or fewer) and description (160 or fewer)
when the headline or summary is longer. The headline and summary on the page don't change.
Nav and footer are copied from an existing guide page, so they always match the rest of the site.
"""
import html, json, math, pathlib, re
from datetime import date

ROOT = pathlib.Path(__file__).resolve().parents[2]
POSTS = ROOT / 'ops/blog/posts'
TEMPLATE = ROOT / 'insights/when-do-you-need-market-research/index.html'
SITE = 'https://zkkconsulting.com'
CSS_V = 25

AUTHORS = {
    'jad': ('Jad Haddad', 'Co-Founder', '/team/#jad'),
    'zolomon': ('Zolomon Kaliser', 'Founder', '/team/#zolomon'),
}
FILTERS = ['All Briefings', 'Weekly News Digest', 'Capital & M&A', 'Medtech & FDA', 'Tech & IP Strategy']
# Short NYT-style section names shown in the bar (the filter still matches the full category)
LABELS = {'All Briefings': 'All', 'Weekly News Digest': 'Weekly', 'Capital & M&A': 'Economy', 'Medtech & FDA': 'Health & FDA', 'Tech & IP Strategy': 'Tech & IP'}


def img(pid, w, extra=''):
    return f'https://images.unsplash.com/{pid}?{extra + "&" if extra else ""}auto=format&fit=crop&w={w}&q=80'


def srcset(pid, extra=''):
    return ', '.join(f'{img(pid, w, extra)} {w}w' for w in (800, 1200, 1800, 2400))


def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)
    return re.sub(r'\[(.+?)\]\((.+?)\)', r'<a href="\2">\1</a>', s)


def md(body):
    out, items = [], []
    def flush():
        if items: out.append('<ol>' + ''.join(f'<li>{i}</li>' for i in items) + '</ol>'); items.clear()
    for line in body.strip().splitlines():
        line = line.strip()
        if not line: flush(); continue
        m = re.match(r'\d+\.\s+(.*)', line)
        if m: items.append(inline(m[1])); continue
        flush()
        out.append(f'<h2>{inline(line[3:])}</h2>' if line.startswith('## ') else f'<p>{inline(line)}</p>')
    flush()
    return '\n'.join(out)


def load(path):
    _, front, body = path.read_text().split('---\n', 2)
    p = {'source': []}
    for line in front.strip().splitlines():
        k, v = (x.strip() for x in line.split(':', 1))
        if k == 'source': p['source'].append(v)
        else: p[k] = v
    p['slug'] = re.sub(r'^\d{4}-\d{2}-\d{2}-', '', path.stem)
    p['url'] = f'/blogs/{p["slug"]}/'
    p['body_html'] = md(body)
    p['words'] = len(re.sub(r'<[^>]+>', ' ', p['body_html']).split())
    p['minutes'] = max(1, math.ceil(p['words'] / 230))
    p['name'], p['role'], p['profile'] = AUTHORS[p['author']]
    for k in ('written', 'published'):
        d = date.fromisoformat(p[k]); p[k + '_h'] = f'{d:%B} {d.day}, {d.year}'
    return p


def head_html(tpl, title, desc, canonical, image, ld):
    start = tpl.split('<title>')[0]
    links = tpl[tpl.index('  <link rel="icon"'):tpl.index('  <script type="application/ld+json">')]
    links = links.replace('prose.css?v=20261113a">', f'prose.css?v=20261113a">\n  <link rel="stylesheet" href="/assets/blog.css?v={CSS_V}">')
    t = html.escape(f'{title} | ZKK Consulting'); d = html.escape(desc)
    return f'''{start}<title>{t}</title>
  <meta name="description" content="{d}" />
  <meta name="robots" content="max-image-preview:large" />
  <link rel="canonical" href="{SITE}{canonical}" />
  <meta property="og:type" content="article" />
  <meta property="og:site_name" content="ZKK Consulting" />
  <meta property="og:title" content="{t}" />
  <meta property="og:description" content="{d}" />
  <meta property="og:url" content="{SITE}{canonical}" />
  <meta property="og:image" content="{image}" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="{t}" />
  <meta name="twitter:description" content="{d}" />
  <meta name="twitter:image" content="{image}" />
  <meta name="author" content="ZKK Consulting" />
  <meta name="theme-color" content="#0B132B" />
{links}  <script type="application/ld+json">
{ld}
  </script>
</head>
'''


def page(tpl, head, main):
    body = '<body class="light-pg blog-pg">' + tpl.split('<body class="light-pg">', 1)[1].split('<main id="main">', 1)[0]
    return head + body + main + tpl.split('</main>', 1)[1]


def short_date(iso):
    d = date.fromisoformat(iso)
    return f'{d:%B} {d.day}, {d.year}' if d.month in (5, 6, 7) else f'{d:%b}. {d.day}, {d.year}'


def pic(p, w, eager=False, sizes=None):
    e = html.escape
    extra = p.get('image_params', '')
    pos = f' style="object-position:{p["image_pos"]}"' if p.get('image_pos') else ''
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    ss = f' srcset="{srcset(p["image"], extra)}" sizes="{sizes}"' if sizes else ''
    return f'<img src="{img(p["image"], w, extra)}"{ss} alt="{e(p["image_alt"])}" width="{w}" height="{w * 2 // 3}" {load}{pos}>'


def byline(p, link=False):
    e = html.escape
    more = f' <a class="bl-more" href="{p["profile"]}">Read more <span aria-hidden="true">&rarr;</span></a>' if link else ''
    return f'<p class="bl-by">By <strong>{e(p["name"])}</strong>, {e(p["role"])}, ZKK&nbsp;Consulting{more}</p>'


def dates(p):
    return (f'<p class="bl-when"><span>Written: <time datetime="{p["written"]}">{short_date(p["written"])}</time></span>'
            f'<span class="bl-dot" aria-hidden="true">|</span><span>Published: <time datetime="{p["published"]}">{short_date(p["published"])}</time></span>'
            f'<span class="bl-dot" aria-hidden="true">&middot;</span><span>{p["minutes"]} min read</span></p>')


def inline_figure(p):
    """Optional second photo, placed before the article's third section heading."""
    if not p.get('inline'):
        return p['body_html']
    e = html.escape
    q = {'image': p['inline'], 'image_alt': p['inline_alt'], 'image_params': p.get('inline_params', ''), 'image_pos': p.get('inline_pos', '')}
    fig = (f'<figure class="bl-infig">{pic(q, 1400, sizes="(max-width: 860px) 100vw, 720px")}'
           f'<figcaption>{e(p["inline_alt"])}. <span>Source: Unsplash</span></figcaption></figure>\n')
    parts = p['body_html'].split('<h2>')
    if len(parts) < 4:
        return p['body_html'] + '\n' + fig
    return '<h2>'.join(parts[:3]) + fig + '<h2>' + '<h2>'.join(parts[3:])


def article(tpl, p, posts):
    e = html.escape
    extra = p.get('image_params', '')
    ld = json.dumps({
        '@context': 'https://schema.org', '@type': 'BlogPosting', 'headline': p['title'], 'description': p['summary'],
        'datePublished': p['published'], 'dateCreated': p['written'], 'dateModified': p['published'],
        'articleSection': p['category'], 'wordCount': p['words'], 'mainEntityOfPage': SITE + p['url'],
        'isPartOf': {'@type': 'Blog', 'name': 'ZKK Insights & Briefings', 'url': SITE + '/blogs/'},
        'author': {'@type': 'Person', '@id': SITE + p['profile'], 'name': p['name'], 'jobTitle': p['role'], 'url': SITE + p['profile']},
        'publisher': {'@type': 'Organization', '@id': SITE + '/#org', 'name': 'ZKK Consulting'},
        'image': img(p['image'], 1600, extra)}, indent=2, ensure_ascii=False)
    rail = ''.join(
        f'<li><a class="bl-rail-item" href="{q["url"]}"><span class="bl-rail-text"><span class="bl-kick">{e(q["category"])}</span>'
        f'<span class="bl-rail-h">{e(q["title"])}</span><span class="bl-rail-d">{short_date(q["published"])}</span></span>'
        f'<span class="bl-rail-img">{pic(q, 300)}</span></a></li>' for q in posts if q is not p)
    cad = '' if p['cadence'] == p['category'] else f' <span class="bl-cad">{e(p["cadence"])}</span>'
    main = f'''<main id="main">
  <section class="bl-art">
    <div class="bl-art-grid">
      <div class="bl-main">
        <header class="bl-ahead">
          <p class="bl-kick"><a href="/blogs/">{e(p["category"])}</a>{cad}</p>
          <h1>{e(p["title"])}</h1>
          <p class="bl-dek">{e(p["summary"])}</p>
          <div class="bl-meta">
            {byline(p, link=True)}
            {dates(p)}
          </div>
        </header>
        <figure class="bl-fig">
          {pic(p, 1600, eager=True, sizes="(max-width: 860px) 100vw, 780px")}
          <figcaption>{e(p["image_alt"])}. <span>Source: Unsplash</span></figcaption>
        </figure>
        <article class="bl-body">
{inline_figure(p)}
        </article>
        <aside class="bl-cta" aria-labelledby="bl-cta-h">
          <p class="bl-cta-k">From ZKK Consulting</p>
          <h2 id="bl-cta-h">Facing a decision like this?</h2>
          <p>{e(p["cta"])} Every project is scoped up front at one fixed price.</p>
          <p class="bl-cta-row"><a href="/contact/" class="bl-btn">Book a Free Discovery Call <span aria-hidden="true">&rarr;</span></a><a href="/about/" class="bl-link">About ZKK</a></p>
        </aside>
        <div class="bl-sources"><small>Sources: {"; ".join(e(s) for s in p["source"])}.</small></div>
      </div>
      <aside class="bl-rail" aria-labelledby="bl-rail-h">
        <div class="bl-rail-in">
          <h2 id="bl-rail-h" class="bl-rule-h">Latest from ZKK Insights</h2>
          <ol class="bl-rail-list">{rail}</ol>
          <a class="bl-rail-all" href="/blogs/">All briefings <span aria-hidden="true">&rarr;</span></a>
        </div>
      </aside>
    </div>
  </section>
  </main>'''
    return page(tpl, head_html(tpl, p.get('seo_title', p['title']), p.get('seo_desc', p['summary']), p['url'], img(p['image'], 1200, extra), ld), main)


def story(p, lead=False, size='m4'):
    e = html.escape
    meta = f'{byline(p)}\n          {dates(p)}'
    if lead:
        return f'''<article class="bl-story bl-lead" data-cat="{e(p["category"])}">
        <div class="bl-lead-text">
          <p class="bl-kick">{e(p["category"])}</p>
          <h2><a href="{p["url"]}">{e(p["title"])}</a></h2>
          <p class="bl-dek">{e(p["summary"])}</p>
          {meta}
        </div>
        <a class="bl-lead-img" href="{p["url"]}" tabindex="-1" aria-hidden="true">{pic(p, 1400, eager=True, sizes="(max-width: 860px) 100vw, 760px")}</a>
      </article>'''
    # text-only slots still carry the photo so a filtered section never shows a story without one
    img_html = f'<a class="bl-story-img" href="{p["url"]}" tabindex="-1" aria-hidden="true">{pic(p, 1200 if size in ("xl", "h", "t") else 600)}</a>'
    dek = '' if size == 's' else f'<p class="bl-dek">{e(p["summary"])}</p>'
    return f'''<article class="bl-story bl-{size}" data-cat="{e(p["category"])}">
        {img_html}
        <div class="bl-story-text">
          <p class="bl-kick">{e(p["category"])}</p>
          <h3><a href="{p["url"]}">{e(p["title"])}</a></h3>
          {dek}
          {meta}
        </div>
      </article>'''


# Section-front pattern, NYT style: a big story with two stacked briefs, then three uneven
# columns (photo, text only, photo), then a full-width horizontal story. Repeats every 7.
PATTERN = ['xl', 's', 's', 'm5', 't', 'm4', 'h']


def index(tpl, posts):
    lead = next(p for p in posts if p['cadence'] == 'Weekly News Digest')
    rest = [p for p in posts if p is not lead]
    d = date.fromisoformat(posts[0]['published'])
    tabs = ''.join(f'<li><button type="button" class="bl-tab" data-filter="{"" if i == 0 else html.escape(f)}" aria-pressed="{"true" if i == 0 else "false"}">{html.escape(LABELS[f])}</button></li>' for i, f in enumerate(FILTERS))
    ld = json.dumps({'@context': 'https://schema.org', '@type': 'Blog', 'name': 'ZKK Insights & Briefings', 'url': SITE + '/blogs/',
                     'publisher': {'@type': 'Organization', '@id': SITE + '/#org', 'name': 'ZKK Consulting'}}, indent=2)
    main = f'''<main id="main">
  <section class="bl-front">
    <div class="bl-wrap">
      <header class="bl-mast">
        <p class="bl-mast-date">{d:%A}, {d:%B} {d.day}, {d.year}</p>
        <h1>Insights &amp; Briefings</h1>
        <p class="bl-mast-sub">Research-backed intelligence on markets, capital and emerging tech. Every source listed.</p>
      </header>
      <div class="bl-tabs" role="group" aria-label="Filter by category"><ul>{tabs}</ul></div>
      {story(lead, True)}
      <div class="bl-grid">
      {"".join(story(p, size=PATTERN[i % len(PATTERN)]) for i, p in enumerate(rest))}
      </div>
      <p class="bl-empty" hidden>No briefings in this category yet.</p>
    </div>
  </section>
  <script>
  (function () {{
    var btns = document.querySelectorAll('.bl-tab'), items = document.querySelectorAll('.bl-front .bl-story'), empty = document.querySelector('.bl-empty');
    btns.forEach(function (b) {{ b.addEventListener('click', function (e) {{
      if (e.detail) b.blur(); // mouse or touch: no focus ring left behind; keyboard keeps focus
      if (b.getAttribute('aria-pressed') === 'true') return;
      var f = b.getAttribute('data-filter'), shown = 0, calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
      btns.forEach(function (x) {{ x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); }});
      var outs = [], swap = function () {{
        outs.forEach(function (a) {{ a.cancel(); }});
        items.forEach(function (c) {{ var on = !f || c.getAttribute('data-cat') === f; c.hidden = !on; shown += on; }});
        empty.hidden = shown > 0;
        // filtered view drops the mixed front-page sizes: an even grid sized to how many stories are left
        var wrap = document.querySelector('.bl-front'), grid = document.querySelector('.bl-front .bl-grid');
        wrap.classList.toggle('is-filtered', !!f);
        grid.setAttribute('data-n', grid.querySelectorAll('.bl-story:not([hidden])').length);
        var bar = document.querySelector('.bl-tabs');
        if (bar.getBoundingClientRect().top < 0) bar.scrollIntoView({{ behavior: calm ? 'auto' : 'smooth', block: 'start' }});
        if (calm || !document.body.animate) return;
        var k = 0;
        items.forEach(function (c) {{ if (!c.hidden) c.animate([{{ opacity: 0, transform: 'translateY(14px)' }}, {{ opacity: 1, transform: 'none' }}], {{ duration: 480, delay: Math.min(k++, 8) * 45, easing: 'cubic-bezier(.22,.8,.24,1)', fill: 'backwards' }}); }});
      }};
      // fade the old stories out, then bring the new set in with a short stagger
      if (calm || !document.body.animate) return swap();
      items.forEach(function (c) {{ if (!c.hidden) outs.push(c.animate([{{ opacity: 1 }}, {{ opacity: 0 }}], {{ duration: 180, easing: 'ease-in', fill: 'forwards' }})); }});
      Promise.all(outs.map(function (a) {{ return a.finished; }})).then(swap);
    }}); }});
  }})();
  </script>
  </main>'''
    return page(tpl, head_html(tpl, 'ZKK Insights & Briefings', 'Research-backed briefings on markets, capital and emerging tech from ZKK Consulting: a weekly news digest plus rapid briefings, every source listed.', '/blogs/', img(lead['image'], 1200, lead.get('image_params', '')), ld), main)


def home_latest(posts):
    """Home page block: newest post big with photo, next three with thumbnails. Rewritten between the markers in /index.html."""
    e = html.escape
    lead, rest = posts[0], posts[1:4]
    when = lambda q: f'<time datetime="{q["published"]}">{short_date(q["published"])}</time>'
    side = ''.join(f'''
        <article class="zl-item"><a class="zl-thumb" href="{q["url"]}" tabindex="-1" aria-hidden="true">{pic(q, 400)}</a>
          <div><p class="zl-k">{e(q["category"])}</p><h3><a href="{q["url"]}">{e(q["title"])}</a></h3><p class="zl-dek">{e(q["summary"])}</p>{when(q)}</div></article>''' for q in rest)
    return f'''<section id="latest" class="hs" aria-labelledby="latest-title">
    <div class="zl-head"><h2 id="latest-title">Latest from ZKK Insights</h2><a href="/blogs/">All briefings</a></div>
    <div class="zl-grid">
      <article class="zl-lead"><a class="zl-img" href="{lead["url"]}" tabindex="-1" aria-hidden="true">{pic(lead, 1200)}</a>
        <p class="zl-k">{e(lead["category"])}</p><h3><a href="{lead["url"]}">{e(lead["title"])}</a></h3>
        <p class="zl-dek">{e(lead["summary"])}</p>{when(lead)}</article>
      <div class="zl-list">{side}
      </div>
    </div>
  </section>'''


def home_reviews(js):
    """The reviews in assets/reviews.js as plain HTML, so crawlers that skip scripts can read them. The page script replaces this."""
    body = re.sub(r'/\*.*?\*/', '', js, flags=re.S).split('var REVIEWS =', 1)[1].strip().rstrip(';')
    body = re.sub(r'^(\s*(?:\{\s*)?)(\w+):', r'\1"\2":', body, flags=re.M)
    e = html.escape
    out = ''
    for n, r in enumerate(json.loads(re.sub(r',(\s*\])$', r'\1', body))):
        on = '' if n else ' class="on"'
        co = f'<span>{e(r["company"])}</span>' if r.get('company') else ''
        out += (f'\n      <figure{on}><blockquote class="rw-q"><p>{e(r["text"], quote=False)}</p></blockquote>'
                f'<figcaption class="rw-who"><span class="rw-id"><b>{e(r["name"])}</b>{co}</span></figcaption></figure>')
    return out


def check():
    assert home_reviews('/* { name: "No" } */\nvar REVIEWS = [\n  { name: "A & B",\n    text: "He said: \\"yes\\"" },\n];\n').count('<b>A &amp; B</b>') == 1
    assert short_date('2026-12-07') == 'Dec. 7, 2026'
    assert md('## A & B\nHi **x** [go](/c/)\n\n1. one\n2. two') == '<h2>A &amp; B</h2>\n<p>Hi <strong>x</strong> <a href="/c/">go</a></p>\n<ol><li>one</li><li>two</li></ol>'


if __name__ == '__main__':
    check()
    tpl = TEMPLATE.read_text()
    posts = sorted((load(f) for f in POSTS.glob('*.md')), key=lambda p: p['published'], reverse=True)
    (ROOT / 'blogs').mkdir(exist_ok=True)
    (ROOT / 'blogs/index.html').write_text(index(tpl, posts))
    for p in posts:
        out = ROOT / 'blogs' / p['slug']; out.mkdir(exist_ok=True)
        (out / 'index.html').write_text(article(tpl, p, posts))
        print(f'{p["url"]}  {p["words"]} words, {p["minutes"]} min')
        if len(p.get('seo_title', p['title'])) > 43: print('  WARNING: search title too long, add seo_title (43 characters or fewer)')
        if len(p.get('seo_desc', p['summary'])) > 160: print('  WARNING: description too long, add seo_desc (160 characters or fewer)')
    sm = ROOT / 'sitemap.xml'; s = sm.read_text()
    s = re.sub(r'  <url><loc>https://zkkconsulting.com/blogs/[^\n]*\n', '', s)
    urls = [('/blogs/', posts[0]['published'])] + [(p['url'], p['published']) for p in posts]
    s = s.replace('</urlset>', ''.join(f'  <url><loc>{SITE}{u}</loc><lastmod>{d}</lastmod></url>\n' for u, d in urls) + '</urlset>')
    sm.write_text(s)
    home = ROOT / 'index.html'; h = home.read_text()
    h = re.sub(r'<!-- latest:start -->.*?<!-- latest:end -->', lambda m: '<!-- latest:start -->\n  ' + home_latest(posts) + '\n  <!-- latest:end -->', h, flags=re.S)
    h = re.sub(r'<!-- reviews:start -->.*?<!-- reviews:end -->', lambda m: '<!-- reviews:start --><div class="rw-spot">' + home_reviews((ROOT / 'assets/reviews.js').read_text()) + '\n    </div><!-- reviews:end -->', h, flags=re.S)
    home.write_text(h)
    print('index + sitemap + home latest + home reviews updated')
