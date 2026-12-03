"""One-off: link the new SEO pages from existing pages (same layout, swapped/added links)."""
import glob, re, sys
sys.argv = ['x']
src = open('ops/build_seo_pages.py').read()
ns = {}
exec(src[:src.index('def ld(')].replace("tpl = open(TEMPLATE).read()", "tpl=''").split('NAV =')[0] + src[src.index('ICONS ='):src.index('def ld(')], ns)
card = ns['card']

def sub(path, old, new):
    s = open(path).read()
    assert s.count(old) == 1, (path, old[:60])
    open(path, 'w').write(s.replace(old, new))

def swap_card(path, href, key):
    s = open(path).read()
    m = re.findall(r'      <a class="card card-static" href="%s">.*?</a>' % re.escape(href), s)
    assert len(m) == 1, (path, href)
    open(path, 'w').write(s.replace(m[0], card(key)))

# Related-row swaps (3 cards stay 3 cards)
swap_card('insights/tam-sam-som-medical-devices/index.html', '/insights/competitor-analysis-for-pitch-deck/', 'calculator')
swap_card('market-sizing-for-startups/index.html', '/patent-landscape-research/', 'calculator')
swap_card('medical-device-competitive-landscape/index.html', '/market-research-cost/', 'pricing')
swap_card('market-research-cost/index.html', '/medical-device-market-research/', 'consulting')
swap_card('insights/competitor-analysis-for-pitch-deck/index.html', '/insights/consultant-vs-diy-ai-research/', 'landscape')
swap_card('insights/when-do-you-need-market-research/index.html', '/why-zkk/', 'startup')

# Insights hub: topic-card links
A = '<span aria-hidden="true">&rarr;</span></a></li>'
H = 'insights/index.html'
sub(H, '<li><a href="/insights/tam-sam-som-medical-devices/">Guide: TAM, SAM, SOM ' + A,
       '<li><a href="/insights/tam-sam-som-medical-devices/">Guide: TAM, SAM, SOM ' + A + '<li><a href="/tam-sam-som-calculator/">Free TAM, SAM, SOM calculator ' + A)
sub(H, '<li><a href="/insights/competitor-analysis-for-pitch-deck/">Guide: the competitor slide ' + A,
       '<li><a href="/insights/competitor-analysis-for-pitch-deck/">Guide: the competitor slide ' + A
       + '<li><a href="/insights/competitive-landscape-analysis/">Guide: competitive landscape ' + A
       + '<li><a href="/competitive-pricing-analysis/">Guide: competitive pricing ' + A)
sub(H, '<li><a href="/insights/consultant-vs-diy-ai-research/">Guide: consultant vs DIY ' + A,
       '<li><a href="/insights/consultant-vs-diy-ai-research/">Guide: consultant vs DIY ' + A
       + '<li><a href="/market-research-consulting/">Market research consulting ' + A)

# Insights hub: guide grid cards (same markup as existing ig-cards)
def ig(href, icon, tag, h, p):
    return (f'      <a class="ig-card" href="{href}"><div class="ig-top"><i class="h-ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ns["ICONS"][icon]}</svg></i><span class="ig-tag">{tag}</span></div>'
            f'<h2>{h}</h2><p>{p}</p><span class="ig-more">Read the guide <span aria-hidden="true">&rarr;</span></span></a>\n')
anchor = '      <a class="ig-card" href="/insights/consultant-vs-diy-ai-research/">'
new = (ig('/insights/competitive-landscape-analysis/', 'target', 'Competition and strategy', 'Competitive landscape analysis: a step-by-step guide', 'How to map who you compete with, how they position, and where the gaps are.')
     + ig('/competitive-pricing-analysis/', 'tag', 'Competition and strategy', 'Competitive pricing analysis: how to do it', 'Compare competitor prices and pricing models, and set a price you can defend.')
     # calculator card left out: grid CSS expects (count % 3 == 2)
     + ig('/insights/startup-market-research/', 'doc', 'Getting started', 'How to do market research for a startup', 'The questions to answer first, the free sources to use, and when to bring in help.'))
sub(H, anchor, new + anchor)

# Footer, site-wide: one extra link in the Guides column
old = '            <li><a href="/market-research-cost/">What research costs</a></li>\n'
n = 0
for f in glob.glob('**/index.html', recursive=True):
    s = open(f).read()
    if old in s and '/tam-sam-som-calculator/">TAM calculator' not in s:
        open(f, 'w').write(s.replace(old, old + '            <li><a href="/tam-sam-som-calculator/">TAM calculator</a></li>\n')); n += 1
print('footer updated in', n, 'pages')
