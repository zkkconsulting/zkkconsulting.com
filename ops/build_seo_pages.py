"""Builds the SEO landing pages from the shared guide template.

Nav, footer and scripts are copied verbatim from an existing guide, so the
new pages look exactly like the rest of the site. Run from the repo root:
    python3 ops/build_seo_pages.py
"""
import json, os, re

TEMPLATE = 'insights/competitor-analysis-for-pitch-deck/index.html'
SITE = 'https://zkkconsulting.com'
AUTHORS = [
    {"@type": "Person", "@id": SITE + "/team/#zolomon", "name": "Zolomon Kaliser", "url": SITE + "/team/#zolomon"},
    {"@type": "Person", "@id": SITE + "/team/#jad", "name": "Jad Haddad", "url": SITE + "/team/#jad"},
]
ORG = {"@type": "Organization", "@id": SITE + "/#org", "name": "ZKK Consulting"}
IMG = SITE + "/og-image.jpg?v=3"
TODAY = "2026-12-02"
TODAY_TEXT = "December 2, 2026"

tpl = open(TEMPLATE).read()
NAV = tpl[tpl.index('<body class="light-pg">'):tpl.index('<main id="main">')]
FOOT = tpl[tpl.index('</main>'):]
HEAD_ASSETS = tpl[tpl.index('  <meta name="author"'):tpl.index('  <script type="application/ld+json">')]

ICONS = {
    'target': '<circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/>',
    'pie': '<path d="M21.2 15.9A10 10 0 118 2.8"/><path d="M22 12A10 10 0 0012 2v10z"/>',
    'tag': '<path d="M20.6 13.4l-7.2 7.2a2 2 0 01-2.8 0L2 12V2h10l8.6 8.6a2 2 0 010 2.8z"/><circle cx="7" cy="7" r="1.5"/>',
    'doc': '<path d="M14 2H6a2 2 0 00-2 2v16a2 2 0 002 2h12a2 2 0 002-2V8z"/><path d="M14 2v6h6M8 13h8M8 17h8"/>',
    'calc': '<rect x="4" y="2" width="16" height="20" rx="2"/><path d="M8 6h8M8 11h2M14 11h2M8 15h2M14 15h2M8 19h2M14 19h2"/>',
    'people': '<path d="M16 21v-2a4 4 0 00-4-4H6a4 4 0 00-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 00-3-3.9M16 3.1a4 4 0 010 7.8"/>',
}

CARDS = {
    'pricing': ('/competitive-pricing-analysis/', 'tag', 'Competitive pricing analysis', 'How to compare competitor prices and pricing models, and turn them into a price you can defend.'),
    'landscape': ('/insights/competitive-landscape-analysis/', 'target', 'Competitive landscape analysis', 'A step-by-step guide to mapping who you compete with, how they position, and where the gaps are.'),
    'calculator': ('/tam-sam-som-calculator/', 'calc', 'TAM, SAM, SOM calculator', 'Work out your market size bottom-up in a minute, with the formula shown for every number.'),
    'tam': ('/insights/tam-sam-som-medical-devices/', 'pie', 'TAM, SAM, and SOM: how to calculate them', 'What each number means, top-down and bottom-up methods, and the mistakes that fail diligence.'),
    'startup': ('/insights/startup-market-research/', 'doc', 'How to do market research for a startup', 'The questions to answer first, the free sources to use, and when to bring in help.'),
    'consulting': ('/market-research-consulting/', 'people', 'Market research consulting', 'What a market research consulting firm does, how to compare firms, and what ZKK charges.'),
    'samples': ('/work/', 'doc', 'Market research report samples', 'Page through a real sample report to see the depth and sourcing before you buy.'),
    'cost': ('/market-research-cost/', 'tag', 'What market research costs', 'Typical price ranges, what drives cost, and how fixed-price research compares with hourly billing.'),
}


def card(key):
    href, icon, title, text = CARDS[key]
    return (f'      <a class="card card-static" href="{href}"><i class="h-ico"><svg viewBox="0 0 24 24" fill="none" '
            f'stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
            f'{ICONS[icon]}</svg></i><h3>{title}</h3><p>{text}</p></a>')


def ld(obj):
    return '  <script type="application/ld+json">\n' + json.dumps(obj, indent=2, ensure_ascii=False) + '\n  </script>\n'


def strip_tags(s):
    return re.sub(r'<[^>]+>', '', s)


def build(p):
    url = SITE + p['path']
    title = p['title'] + ' | ZKK Consulting'
    assert len(title.replace('&amp;', '&')) <= 60, (title, len(title))
    assert 70 <= len(p['desc']) <= 160, (p['path'], len(p['desc']))
    crumbs = [("Home", SITE + "/")] + p['crumbs'] + [(p['crumb'], url)]
    schemas = [p['schema'](url)] if 'schema' in p else []
    schemas += [
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(crumbs)]},
        {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip_tags(a)}} for q, a in p['faq']]},
    ]
    head = f'''<!DOCTYPE html>
<html lang="en">
<head>
  <script async src="/assets/js/analytics.js"></script>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
  <title>{title}</title>
  <meta name="description" content="{p['desc']}" />
  <meta name="robots" content="max-image-preview:large" />
  <link rel="canonical" href="{url}" />
  <meta property="og:type" content="article" />
  <meta property="og:site_name" content="ZKK Consulting" />
  <meta property="og:title" content="{title}" />
  <meta property="og:description" content="{p['desc']}" />
  <meta property="og:url" content="{url}" />
  <meta property="og:image" content="{IMG}" />
  <meta property="og:image:width" content="1200" />
  <meta property="og:image:height" content="630" />
  <meta property="og:image:alt" content="ZKK Consulting: Research that makes the next decision clearer." />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="{title}" />
  <meta name="twitter:description" content="{p['desc']}" />
  <meta name="twitter:image" content="{IMG}" />

{HEAD_ASSETS}{''.join(ld(s) for s in schemas)}{p.get('style', '')}</head>
'''
    body = [f'''    <main id="main">
  <section class="light-hero bp-hero">
    <div class="bp-bg" data-blueprint data-mode="hero" data-preset="{p['preset']}" data-cuts="blue green ink blue green ink"></div>
    <div class="page-hero-inner">
      <div class="eyebrow">{p['eyebrow']}</div>
      <h1>{p['h1']}</h1>
      <p class="lede">{p['lede']}</p>
      <div class="hero-ctas"><a href="/intake/" class="btn btn-primary">Book a free consultation</a><a href="{p['cta2'][0]}" class="btn btn-outline">{p['cta2'][1]}</a></div>
    </div>
  </section>
''']
    alt = False
    for i, sec in enumerate(p['sections']):
        label, h2, html = sec
        cls = ' class="alt"' if alt else ''
        if i == 0 and not p.get('no_date'):
            html = f'<p><time datetime="{TODAY}">Last updated {TODAY_TEXT}</time></p>\n' + html
        inner = html if html.lstrip().startswith('<div class="calc') else f'    <div class="prose fade-up">\n{html}\n    </div>'
        body.append(f'''  <section{cls}>
    <div class="section-label fade-up">{label}</div>
    <h2 class="fade-up">{h2}</h2>
{inner}
  </section>
''')
        alt = not alt
    faq = ''.join(f'''      <details class="faq-item">
        <summary>{q}</summary>
        <div class="faq-answer">{a}</div>
      </details>
''' for q, a in p['faq'])
    body.append(f'''  <section{' class="alt"' if alt else ''}>
    <div class="section-label fade-up">Questions</div>
    <h2 class="fade-up">Common questions</h2>
    <div class="faq-list fade-up">
{faq}    </div>
  </section>
  <section{'' if alt else ' class="alt"'}>
    <div class="section-label fade-up">Keep reading</div>
    <h2 class="fade-up">Related</h2>
    <div class="related-grid fade-up">
{chr(10).join(card(k) for k in p['related'])}
    </div>
  </section>
  <section class="alt cta-band">
    <div class="section-label fade-up">Next Step</div>
    <p class="cta-headline fade-up">{p['cta_head']}</p>
    <p class="cta-sub fade-up">{p['cta_sub']}</p>
    <div class="hero-ctas fade-up">
      <a href="/intake/" class="btn btn-primary">Book a discovery call</a>
      <a href="/services/" class="btn btn-outline">See packages &amp; pricing</a>
    </div>
  </section>
  ''')
    out = head + NAV + ''.join(body) + FOOT
    if p.get('script'):
        out = out.replace('</body>', p['script'] + '\n</body>')
    os.makedirs(p['path'].strip('/'), exist_ok=True)
    open(p['path'].strip('/') + '/index.html', 'w').write(out)
    print('built', p['path'], len(title), len(p['desc']))


def article(headline, desc, published=TODAY):
    return lambda url: {"@context": "https://schema.org", "@type": "Article", "headline": headline,
                        "description": desc, "datePublished": published, "dateModified": TODAY,
                        "mainEntityOfPage": url, "author": AUTHORS, "publisher": ORG, "image": IMG}


def service(name, desc, offers):
    return lambda url: {"@context": "https://schema.org", "@type": "Service", "name": name, "serviceType": name,
                        "description": desc, "url": url, "provider": {"@id": SITE + "/#org"},
                        "areaServed": {"@type": "Country", "name": "United States"},
                        "offers": [{"@type": "Offer", "name": n, "price": pr, "priceCurrency": "USD"} for n, pr in offers]}


exec(open(os.path.join(os.path.dirname(__file__), 'seo_pages_content.py')).read())  # defines PAGES

for page in PAGES:
    build(page)
