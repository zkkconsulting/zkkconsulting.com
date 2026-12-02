# Content for ops/build_seo_pages.py. Each page targets one search intent.
# Keyword targets (US, OpenSEO, Dec 2026): competitive pricing analysis 210/mo KD20,
# competitive landscape analysis 210 KD20, market research consulting 390 KD7 +
# consulting firms/companies 480 KD11, tam sam som 9,900 KD25 (calculator angle),
# market research for startups / startup market research 390 + 390 KD7-12.

PAGES = [
# ───────────────────────────────── 1. Competitive pricing analysis
dict(
    path='/competitive-pricing-analysis/',
    title='Competitive Pricing Analysis: How to Do It',
    desc='How to run a competitive pricing analysis: which competitors to price, what to compare beyond list price, a simple template, and turning it into your price.',
    crumbs=[('Services & Pricing', SITE + '/services/')], crumb='Competitive pricing analysis',
    preset='matrix', eyebrow='Pricing research',
    h1='Competitive pricing analysis: how to do one, step by step',
    lede='What competitors charge, how they charge it, and what that means for your price.',
    cta2=('/services/', 'See packages'),
    schema=service('Competitive pricing analysis',
                   'Competitive pricing analysis and price point research for new products, delivered as a sourced report at a fixed price.',
                   [('Comprehensive (includes pricing research and price points)', '7499')]),
    sections=[
('The basics', 'What a competitive pricing analysis is', '''<p>A competitive pricing analysis compares what competing products cost, how they are sold, and what buyers get for the money, so you can set or defend your own price. It answers three questions: where the market prices sit today, why they sit there, and where your product fits.</p>
<p>It is more than a list of prices. Two products with the same list price can cost a buyer very different amounts once you add setup, consumables, service, contract length, and discounts. A useful analysis compares the full cost to the buyer and the value each option delivers.</p>
<p>ZKK runs pricing research inside the <a href="/services/">Comprehensive package ($7,499)</a>, and scopes it on its own as custom research with one fixed quote. For the wider competitor picture, see our <a href="/insights/competitive-landscape-analysis/">competitive landscape analysis guide</a>.</p>'''),
('Step by step', 'How to do a competitive pricing analysis', '''<ol>
<li><strong>Define the buyer and the purchase.</strong> Who signs off, what budget it comes from, and whether they buy once, subscribe, or pay per use. Pricing only makes sense against a specific buyer.</li>
<li><strong>Pick the comparison set.</strong> Include direct competitors, the closest substitutes, and the status quo, which is what the buyer does today if they buy nothing. Five to ten names is usually enough.</li>
<li><strong>Collect prices and pricing models.</strong> Record list prices, tiers, per-seat or per-unit charges, minimums, and contract terms. Note the source and date for every figure, because pricing pages change.</li>
<li><strong>Normalize to one unit.</strong> Convert everything to the same basis, such as cost per user per year, cost per procedure, or cost over a three-year life. This is the step most analyses skip, and it is the one that makes the comparison fair.</li>
<li><strong>Add the hidden costs.</strong> Setup, training, integration, consumables, service contracts, and switching costs often change the ranking.</li>
<li><strong>Map price against value.</strong> Plot each option on price and on the capability buyers weigh most. Gaps on that chart are where a new price point can win.</li>
<li><strong>Turn it into a recommendation.</strong> Propose a price or a range, the pricing model, and the assumptions behind it, then test it with real buyers before you commit.</li>
</ol>'''),
('What to compare', 'What to compare beyond list price', '''<table>
<thead><tr><th>Factor</th><th>What to record</th><th>Why it matters</th></tr></thead>
<tbody>
<tr><td>Pricing model</td><td>One-time, subscription, per seat, per use, tiered</td><td>Buyers compare budgets, not price tags. The model decides which budget you sit in.</td></tr>
<tr><td>List price and tiers</td><td>Published prices, entry tier, top tier</td><td>Sets the visible anchor buyers start from.</td></tr>
<tr><td>Discounts and terms</td><td>Annual discounts, volume breaks, contract length</td><td>The price paid is often well below list.</td></tr>
<tr><td>Total cost of ownership</td><td>Setup, training, consumables, service, upgrades</td><td>Often changes which option is actually cheapest.</td></tr>
<tr><td>Switching cost</td><td>Migration, retraining, lock-in, cancellation</td><td>Explains why buyers stay with a more expensive incumbent.</td></tr>
<tr><td>Value delivered</td><td>Outcomes, time saved, capability buyers weigh most</td><td>Lets you justify a premium or spot an underpriced segment.</td></tr>
</tbody>
</table>
<p>For hardware and medical devices, add unit price, consumables per use, service contracts, and how the purchase is paid for, such as capital budget or reimbursement. Payment rules differ by market, so treat them as research inputs and confirm them with qualified professionals.</p>'''),
('Strategy', 'Pricing strategies the analysis informs', '''<p>The analysis does not pick your strategy, but it shows which ones are open to you.</p>
<ul>
<li><strong>Premium pricing</strong> works when you deliver clearly more of what buyers value and can show it.</li>
<li><strong>Penetration pricing</strong> undercuts the market to win share quickly. It needs a cost base and runway that can carry it.</li>
<li><strong>Value-based pricing</strong> sets price from the outcome the buyer gets, which is often higher than the competitor anchor.</li>
<li><strong>Competitive parity</strong> prices close to the market and competes on something else, such as service or speed.</li>
</ul>
<p>If you are raising money, investors will ask why your price is credible. A sourced comparison table is a much stronger answer than a single number on a slide. Our guide on <a href="/insights/competitor-analysis-for-pitch-deck/">competitor analysis for a pitch deck</a> covers how to present it.</p>'''),
('Mistakes', 'Common mistakes', '''<ul>
<li>Comparing list prices only and ignoring discounts, contract terms, and total cost.</li>
<li>Leaving out the status quo, which is often the real competitor.</li>
<li>Using prices with no source or date, so nobody can check them.</li>
<li>Choosing a price before talking to a single buyer.</li>
<li>Copying the market leader's price without having the leader's brand, support, or installed base.</li>
</ul>'''),
('With ZKK', 'How ZKK runs pricing research', '''<p>We start with a free call about the decision you face. Then we agree a statement of work with a fixed price and timeline, research the comparison set from public sources, normalize every price to one basis, and write down every source and assumption. You get a sourced report and a walkthrough call, with one round of revisions.</p>
<p>Pricing research and price points are part of the <a href="/services/">Comprehensive package ($7,499)</a>, alongside the market sizing, five-year model and go-to-market plan. If you only need pricing, we scope it as custom research with one fixed quote. See a <a href="/work/">market research report sample</a> for the depth to expect, or read <a href="/market-research-cost/">what market research costs</a>.</p>
<p>Our work is business and market research. It is not legal, tax, accounting, reimbursement, or investment advice.</p>'''),
    ],
    faq=[
('What is a competitive pricing analysis?', 'A comparison of what competing products cost, how they are priced and sold, and what buyers get for the money. It is used to set a new price, defend an existing one, or find an underpriced segment.'),
('How many competitors should a pricing analysis include?', 'Usually five to ten: the direct competitors, the closest substitutes, and the status quo. More names add noise unless buyers genuinely consider them.'),
('Where do competitor prices come from if they are not published?', 'Public pricing pages, procurement records, distributor lists, reviews, filings, and interviews with buyers. Where a price is not public, a good analysis says so or labels the figure as an estimate with its basis.'),
('How much does a competitive pricing analysis cost with ZKK?', 'Pricing research is included in the Comprehensive package at $7,499. Pricing work on its own is scoped as custom research with one fixed quote after a free call.'),
('How often should I redo the analysis?', 'Before any price change, before a fundraise, and whenever a major competitor changes its pricing. Keeping the source log from the first build makes updates quick.'),
    ],
    related=['landscape', 'cost', 'samples'],
    cta_head='Need a price you can defend?',
    cta_sub='Tell us what you are pricing and who buys it. We will scope the research at a fixed price.',
),
# ───────────────────────────────── 2. Competitive landscape analysis guide
dict(
    path='/insights/competitive-landscape-analysis/',
    title='Competitive Landscape Analysis Guide',
    desc='How to do a competitive landscape analysis: define the market, list competitors, compare them, map positioning and find the gaps. Template and examples.',
    crumbs=[('Guides', SITE + '/insights/')], crumb='Competitive landscape analysis',
    preset='matrix', eyebrow='Competitive research',
    h1='Competitive landscape analysis: a step-by-step guide',
    lede='Who you compete with, how they position, and where the openings are.',
    cta2=('/services/', 'See packages'),
    schema=article('Competitive landscape analysis: a step-by-step guide',
                   'How to do a competitive landscape analysis: define the market, list competitors, compare them, map positioning and find the gaps.'),
    sections=[
('The basics', 'What a competitive landscape analysis is', '''<p>A competitive landscape analysis is a structured view of every option a buyer could choose instead of you: who the competitors are, how they position themselves, what they charge, and where the market is underserved. It turns a vague sense of "the competition" into something you can plan, price and pitch against.</p>
<p>It differs from a single competitor analysis, which looks at one company in depth. A landscape looks across the whole market first, then goes deep on the few companies that matter most.</p>
<p>ZKK delivers this as the <a href="/services/">Launchpad package ($2,499)</a>, and as <a href="/medical-device-competitive-landscape/">medical device competitive landscape analysis</a> for device teams.</p>'''),
('Step by step', 'How to do a competitive landscape analysis', '''<ol>
<li><strong>Define the market and the buyer.</strong> Write one sentence naming the problem, the buyer, and the setting. Everything else depends on this boundary.</li>
<li><strong>List the competitors in three groups.</strong> Direct competitors solve the same problem for the same buyer. Indirect competitors solve it another way. The status quo is what buyers do today if they buy nothing.</li>
<li><strong>Gather sources.</strong> Company sites, pricing pages, product documentation, reviews, job postings, press releases, funding announcements, patents and regulatory databases. Record the source and date for each fact.</li>
<li><strong>Compare on what buyers weigh.</strong> Choose five to eight dimensions a buyer actually uses to decide, and score every competitor on the same ones.</li>
<li><strong>Map positioning.</strong> Plot competitors on the two trade-offs buyers care about most, such as price against capability.</li>
<li><strong>Find the gaps.</strong> Look for segments nobody serves well, price points nobody occupies, and complaints that repeat across reviews.</li>
<li><strong>Write the implications.</strong> End with what it means for your product, pricing and go-to-market, and the questions still open.</li>
</ol>'''),
('Template', 'A simple competitive landscape template', '''<p>Start with one table. Each row is a competitor, including the status quo. Each column is a dimension buyers care about.</p>
<table>
<thead><tr><th>Competitor</th><th>Type</th><th>Target buyer</th><th>Core offer</th><th>Pricing</th><th>Strengths</th><th>Weaknesses</th><th>Source</th></tr></thead>
<tbody>
<tr><td>Company A</td><td>Direct</td><td>Mid-size clinics</td><td>Hardware plus software</td><td>Subscription, published</td><td>Installed base</td><td>Long setup</td><td>Pricing page, date</td></tr>
<tr><td>Company B</td><td>Indirect</td><td>Hospitals</td><td>Outsourced service</td><td>Per use, quoted</td><td>No capital cost</td><td>Slow turnaround</td><td>Reviews, date</td></tr>
<tr><td>Status quo</td><td>Do nothing</td><td>All</td><td>Manual process</td><td>Staff time</td><td>Already paid for</td><td>Error-prone</td><td>Buyer interviews</td></tr>
</tbody>
</table>
<p>Mark where you are weaker. A table where you win every row is not credible to buyers or investors.</p>'''),
('Frameworks', 'Frameworks that help', '''<ul>
<li><strong>Feature or capability matrix.</strong> The table above, extended with the capabilities that decide purchases.</li>
<li><strong>Positioning map.</strong> A two-by-two of the trade-offs buyers make. Choose axes from buyer evidence, not ones that flatter you.</li>
<li><strong>SWOT per competitor.</strong> Useful for the two or three companies that matter most, less so across a long list.</li>
<li><strong>Five forces.</strong> A quick check on supplier power, buyer power, substitutes and new entrants, which shows how much pricing room the market leaves.</li>
<li><strong>Patent landscape.</strong> For technical products, who owns what shows where competitors are investing. See <a href="/patent-landscape-research/">patent landscape research</a>.</li>
</ul>'''),
('Upkeep', 'How often to update it', '''<p>A landscape goes stale quickly. Review it before every fundraise, pricing decision or launch, and after any major competitor announcement. Keeping the source log from the first build makes each update a short job.</p>
<p>For the pricing side of the landscape, see our <a href="/competitive-pricing-analysis/">competitive pricing analysis guide</a>. For sizing the market the competitors share, try the <a href="/tam-sam-som-calculator/">TAM, SAM, SOM calculator</a>.</p>'''),
('With ZKK', 'Having ZKK build it', '''<p>The <a href="/services/">Launchpad package ($2,499)</a> covers the competitive landscape and comparable companies, positioning and differentiation gaps, market context and demand drivers, and key risks, delivered as a sourced report with a walkthrough call. Growth ($4,499) adds TAM, SAM and SOM and a competitor feature comparison. See a <a href="/work/">market research report sample</a> first.</p>'''),
    ],
    faq=[
('What is the difference between a competitive landscape and a competitor analysis?', 'A competitive landscape looks across every option a buyer could choose, including indirect alternatives and doing nothing. A competitor analysis goes deep on one or a few companies. Most good work does the landscape first.'),
('How many competitors should a landscape include?', 'List everything buyers genuinely consider, often ten to twenty names, then go deep on the three to five that matter most.'),
('What sources are used?', 'Company websites, pricing pages, product documentation, reviews, job postings, press releases, funding announcements, patents and regulatory databases. Each fact should carry its source and date.'),
('How long does a competitive landscape analysis take?', 'A focused landscape usually takes a couple of weeks. ZKK agrees the timeline in the statement of work before starting.'),
('What does ZKK charge for a competitive landscape?', 'The Launchpad package, which centers on the competitive landscape, is a fixed $2,499.'),
    ],
    related=['pricing', 'calculator', 'consulting'],
    cta_head='Want the landscape built for you?',
    cta_sub='Launchpad maps your competitors, positioning and gaps at a fixed $2,499.',
),
# ───────────────────────────────── 3. Market research consulting
dict(
    path='/market-research-consulting/',
    title='Market Research Consulting at Fixed Prices',
    desc='Market research consulting for startups, product teams and investors: market sizing, competitors, pricing and patents. Fixed prices from $1,999, sourced.',
    crumbs=[('Services & Pricing', SITE + '/services/')], crumb='Market research consulting',
    preset='research', eyebrow='Market research consulting firm',
    h1='Market research consulting, at a fixed price',
    lede='Sourced answers to the market questions behind your next decision.',
    cta2=('/work/', 'See a sample report'),
    schema=service('Market research consulting',
                   'Fixed-price market research consulting: market sizing, competitive landscape, pricing research and patent landscapes for startups, product teams and investors.',
                   [('Patent Landscape Research', '1999'), ('Launchpad', '2499'), ('Growth', '4499'), ('Comprehensive', '7499')]),
    sections=[
('What we do', 'What a market research consulting firm does', '''<p>A market research consulting firm answers business questions with evidence: how big the market is, who competes in it, what buyers pay, and what could stop you. The output is a report you can make a decision from, with the sources and assumptions written down.</p>
<p>ZKK Consulting is a Texas market research consulting firm for founders, product teams, established companies and investors, with a specialty in medical devices and engineering-led products. We work with clients of any size, anywhere.</p>'''),
('Services', 'Market research consulting services', '''<table>
<thead><tr><th>Service</th><th>What you get</th><th>Price</th></tr></thead>
<tbody>
<tr><td>Launchpad</td><td>Competitive landscape, positioning gaps, market context, key risks</td><td>$2,499</td></tr>
<tr><td>Growth</td><td>Launchpad plus TAM, SAM and SOM, segments, competitor comparison, channels</td><td>$4,499</td></tr>
<tr><td>Comprehensive</td><td>Growth plus five-year revenue model, pricing research, go-to-market plan</td><td>$7,499</td></tr>
<tr><td>Patent Landscape Research</td><td>Up to 15 patents compared on features, ownership and status</td><td>$1,999</td></tr>
</tbody>
</table>
<p>Bundles start at $3,999, and specialized work such as competitor deep dives, pricing research or investor target lists gets one fixed quote. Full detail is on <a href="/services/">services and pricing</a>.</p>'''),
('Price comparison', 'How our prices compare', '''<p>Most market research firms quote per project, and published ranges start well above our packages. ZKK's prices are a fraction of a typical custom study:</p>
<table>
<thead><tr><th>Option</th><th>Typical published price</th></tr></thead>
<tbody>
<tr><td>Research agency: online survey, 400 to 1,000 responses</td><td>$5,000 to $15,000+ <a href="https://www.driveresearch.com/market-research-company-blog/how-much-does-market-research-cost/" rel="nofollow noopener" target="_blank">(Drive Research)</a></td></tr>
<tr><td>Custom study for a mid-size company</td><td>$25,000 to $75,000 <a href="https://mainbrainresearch.com/how-much-does-market-research-cost-2025/" rel="nofollow noopener" target="_blank">(Main Brain Research)</a></td></tr>
<tr><td>Custom project from an analyst firm such as Gartner or Forrester</td><td>$50,000 to $250,000+ <a href="https://marketintelligencetools.com/reports/market-research-cost/" rel="nofollow noopener" target="_blank">(Vendr estimate)</a></td></tr>
<tr><td><strong>ZKK fixed-price packages</strong></td><td><strong>$2,499 to $7,499</strong>, fixed by scope</td></tr>
</tbody>
</table>
<p>Quotes are not always like for like: agency prices often include surveys or interviews with recruited respondents. Ranges are the firms' own published figures, checked December 2026.</p>
<h3>Why we can charge less</h3>
<ul>
<li><strong>The people you talk to do the work.</strong> A small senior team with engineering and finance backgrounds researches and writes every report. Nothing is handed down to a junior analyst you never meet.</li>
<li><strong>No layers to pay for.</strong> Large firms carry partners, account managers, sales teams and internal sign-off chains, and their prices cover all of it. We answer your question directly.</li>
<li><strong>Scope fixed up front.</strong> One statement of work, one price. No hourly meter and no change orders for questions we already agreed to answer.</li>
<li><strong>Public, checkable sources.</strong> Packages are built from filings, databases, patents and company data, not paid survey panels. If your decision truly needs new survey data, we say so on the free call.</li>
</ul>'''),
('Choosing', 'How to compare market research consulting firms', '''<p>Large consulting firms, research agencies, freelancers and boutique firms all sell market research. A few questions separate them quickly.</p>
<ul>
<li><strong>Is the price fixed?</strong> Hourly billing moves the risk to you. A fixed price with a written scope does not.</li>
<li><strong>Can you see a sample?</strong> A firm confident in its work will show you one. Here is <a href="/work/">ours</a>.</li>
<li><strong>Is every number sourced?</strong> Ask how a figure in the sample was derived. If nobody can say, the report will not survive an investor's questions.</li>
<li><strong>Do they understand the product?</strong> For technical products, researchers who can read a datasheet or a patent catch what generalists miss.</li>
<li><strong>Who does the work?</strong> At larger firms the people who pitch are not always the people who research.</li>
</ul>
<p>We wrote a longer list in <a href="/insights/questions-to-ask-a-research-consultant/">questions to ask a research consultant</a>, and a comparison with doing it yourself in <a href="/insights/consultant-vs-diy-ai-research/">consultant vs DIY and AI research</a>.</p>'''),
('Process', 'How an engagement runs', '''<ol>
<li><strong>Free call.</strong> The decision you face and what would answer it.</li>
<li><strong>Statement of work.</strong> Deliverables, a fixed price and a timeline, agreed before work starts.</li>
<li><strong>Research.</strong> Sources and assumptions written down throughout.</li>
<li><strong>Delivery.</strong> A walkthrough call, then one round of revisions.</li>
</ol>
<p>Payment is 50% to start and 50% on completion. A mutual NDA is available.</p>'''),
('Why ZKK', 'Why teams choose ZKK', '''<ul>
<li>Fixed prices published on the site, from $1,999.</li>
<li>Every figure carries its source, so you can check it.</li>
<li>Engineering and finance backgrounds, so technical products are understood, not just described.</li>
<li>A specialty in <a href="/medical-device-market-research/">medical device market research</a>, with work for any industry.</li>
<li>Based in Texas, working with clients anywhere.</li>
</ul>
<p>Our work is business and market research. It is not legal, regulatory, medical, tax, accounting or investment advice.</p>'''),
    ],
    faq=[
('What does a market research consultant do?', 'A market research consultant answers a business question with evidence, such as market size, competitors, pricing or demand, and delivers a sourced report you can decide from.'),
('How much does market research consulting cost?', 'It varies widely. Agencies commonly quote $25,000 to $75,000 for a custom study, and analyst firms more. ZKK publishes fixed prices: $1,999 for patent landscape research and $2,499 to $7,499 for market research packages. See our guide to what market research costs.'),
('Do you work with companies outside Texas or outside medical devices?', 'Yes. ZKK is a Texas LLC and works with clients of any size, in any industry and location. Medical devices and engineering-led products are a specialty.'),
('How long does a project take?', 'Most packages deliver in weeks. The timeline is fixed in the statement of work before research starts.'),
('Can I see a sample before hiring you?', 'Yes. Our samples page lets you page through a real sample report.'),
    ],
    related=['samples', 'startup', 'cost'],
    cta_head='Tell us what you are trying to decide.',
    cta_sub='A free call, then a fixed quote. No hourly billing.',
),
# ───────────────────────────────── 4. TAM SAM SOM calculator
dict(
    path='/tam-sam-som-calculator/',
    title='TAM SAM SOM Calculator (Free, Bottom-Up)',
    desc='Free TAM SAM SOM calculator. Enter customers, units and price to size your market bottom-up, with the formula and a worked example for every number.',
    crumbs=[('Guides', SITE + '/insights/')], crumb='TAM, SAM, SOM calculator',
    preset='funnel', eyebrow='Free tool', no_date=True,
    h1='TAM, SAM, SOM calculator',
    lede='Size your market bottom-up in a minute. Every number shows its formula.',
    cta2=('/insights/tam-sam-som-medical-devices/', 'Read the guide'),
    schema=lambda url: {"@context": "https://schema.org", "@type": "WebApplication", "name": "TAM SAM SOM Calculator",
                        "url": url, "applicationCategory": "BusinessApplication", "operatingSystem": "Any",
                        "description": "Free bottom-up TAM, SAM and SOM market size calculator.",
                        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
                        "provider": {"@id": SITE + "/#org"}},
    style='''  <style>
    .calc { max-width: 760px; margin: 0 auto; }
    .calc .row { margin-bottom: 1.2rem; }
    .calc-out { display: grid; grid-template-columns: repeat(3, 1fr); gap: 1rem; margin-top: 1.6rem; }
    .calc-out div { border: 1px solid rgba(128,128,128,.28); border-radius: 12px; padding: 1rem; }
    .calc-out b { display: block; font-size: .8rem; letter-spacing: .06em; text-transform: uppercase; opacity: .7; }
    .calc-out output { display: block; font-size: 1.6rem; font-weight: 600; margin: .3rem 0; }
    .calc-note { margin-top: 1.2rem; font-size: .95rem; }
    .calc-note a { font-weight: 600; }
    .calc-out small { display: block; font-size: .8rem; opacity: .7; line-height: 1.4; }
    @media (max-width: 640px) { .calc .row, .calc-out { grid-template-columns: 1fr; } }
  </style>
''',
    sections=[
('Calculator', 'Calculate your TAM, SAM and SOM', '''<div class="calc zform fade-up" id="calc">
      <div class="row">
        <div class="field"><label for="cN">Potential customers in the whole market</label><input type="text" inputmode="decimal" id="cN" value="6000" /></div>
        <div class="field"><label for="cU">Units each customer buys per year</label><input type="text" inputmode="decimal" id="cU" value="2" /></div>
      </div>
      <div class="row">
        <div class="field"><label for="cP">Price per unit (USD)</label><input type="text" inputmode="decimal" id="cP" value="15000" /></div>
        <div class="field"><label for="cS">Share you can serve, % <span class="opt">(SAM)</span></label><input type="text" inputmode="decimal" id="cS" value="40" /></div>
      </div>
      <div class="row">
        <div class="field"><label for="cO">Share of SAM you can win in 3 to 5 years, % <span class="opt">(SOM)</span></label><input type="text" inputmode="decimal" id="cO" value="5" /></div>
        <div class="field"></div>
      </div>
      <div class="calc-out" aria-live="polite">
        <div><b>TAM</b><output id="oT">-</output><small id="fT"></small></div>
        <div><b>SAM</b><output id="oS">-</output><small id="fS"></small></div>
        <div><b>SOM</b><output id="oO">-</output><small id="fO"></small></div>
      </div>
      <p class="calc-note">A calculator is only as good as its inputs. Need each one sourced and defensible for investors? That is our <a href="/services/#growth">Growth package</a>, $4,499.</p>
    </div>'''),
('Formula', 'The TAM, SAM, SOM formula', '''<p>This calculator uses the bottom-up method, which builds the market from units you can count:</p>
<ul>
<li><strong>TAM</strong> (total addressable market) = customers × units per customer per year × price per unit.</li>
<li><strong>SAM</strong> (serviceable addressable market) = TAM × the share of the market your product can actually serve.</li>
<li><strong>SOM</strong> (serviceable obtainable market) = SAM × the share you can realistically win in a stated period.</li>
</ul>
<p>Bottom-up sizing is the method investors tend to trust most, because every input can be traced to a source or labeled as an assumption. Cross-check it top-down against a published market figure. If the two land far apart, find out why. Our full guide explains both: <a href="/insights/tam-sam-som-medical-devices/">TAM, SAM, and SOM: how to calculate them</a>.</p>'''),
('Example', 'Worked example', '''<p>The default numbers above are a hypothetical device sold to clinics. They are illustrative only, not market data.</p>
<table>
<thead><tr><th>Step</th><th>Input</th><th>Result</th></tr></thead>
<tbody>
<tr><td>TAM</td><td>6,000 clinics × 2 units a year × $15,000</td><td>$180M a year</td></tr>
<tr><td>SAM</td><td>40% of clinics are in the care settings and regions you can sell to</td><td>$72M a year</td></tr>
<tr><td>SOM</td><td>5% of SAM is a plausible share in the stated period</td><td>$3.6M a year</td></tr>
</tbody>
</table>
<p>The SOM is the number that should connect to your revenue plan. Write down where each input came from: the customer count from a public database or industry body, units from buyer interviews, price from competitor pricing.</p>'''),
('Inputs', 'Choosing each input', '''<ul>
<li><strong>Customers.</strong> Count buyers, not users, from a source you can name: government statistics, industry associations, registries or databases.</li>
<li><strong>Units per year.</strong> For one-time purchases, divide by the replacement cycle. For subscriptions, use 1 and enter the annual price.</li>
<li><strong>Price.</strong> Use a realistic selling price, not list. A <a href="/competitive-pricing-analysis/">competitive pricing analysis</a> gives you a defensible figure.</li>
<li><strong>Serviceable share.</strong> Apply named filters: segment, care setting or channel, geography you can sell in, and whether buyers can pay. A SAM built from named filters is easier to defend than a single percentage.</li>
<li><strong>Obtainable share.</strong> Base it on sales capacity, competition and how fast buyers adopt. Low single digits is common for a new entrant; anything higher needs evidence.</li>
</ul>'''),
    ],
    faq=[
('How do you calculate TAM, SAM and SOM?', 'Bottom-up: TAM equals customers times units per customer per year times price. SAM is the share of TAM you can serve. SOM is the share of SAM you can realistically win in a stated period.'),
('What is a good SOM percentage?', 'There is no fixed rule. A new entrant often models low single digits of SAM over three to five years. Higher shares need evidence such as signed pilots, a strong channel or a clear cost advantage.'),
('Should I use top-down or bottom-up market sizing?', 'Both. Build bottom-up first because every input is traceable, then cross-check top-down against a published market figure.'),
('Is TAM global or one country?', 'Either works if you state it. Many early companies size one launch market first and add other markets as separate lines.'),
('Can ZKK build my market sizing?', 'Yes. TAM, SAM and SOM, top-down and bottom-up with every source written down, are part of the Growth package at $4,499.'),
    ],
    related=['tam', 'landscape', 'startup'],
    cta_head='Need numbers that hold up in diligence?',
    cta_sub='Growth ($4,499) builds your TAM, SAM and SOM with every source written down.',
    script='''  <script>
  (function () {
    var $ = function (id) { return document.getElementById(id); };
    var num = function (id) { var v = parseFloat(String($(id).value).replace(/[^0-9.]/g, '')); return isFinite(v) ? v : 0; };
    var money = function (v) {
      var a = Math.abs(v), u = [[1e12, 'T'], [1e9, 'B'], [1e6, 'M'], [1e3, 'K']];
      for (var i = 0; i < u.length; i++) if (a >= u[i][0]) return '$' + parseFloat((v / u[i][0]).toFixed(v / u[i][0] < 10 ? 2 : 1)) + u[i][1];
      return '$' + Math.round(v).toLocaleString('en-US');
    };
    var fmt = function (v) { return v.toLocaleString('en-US'); };
    function run() {
      var n = num('cN'), u = num('cU'), p = num('cP'), s = num('cS'), o = num('cO');
      var tam = n * u * p, sam = tam * s / 100, som = sam * o / 100;
      $('oT').textContent = money(tam); $('oS').textContent = money(sam); $('oO').textContent = money(som);
      $('fT').textContent = fmt(n) + ' customers × ' + fmt(u) + ' units × $' + fmt(p) + ' a year';
      $('fS').textContent = 'TAM × ' + s + '% serviceable';
      $('fO').textContent = 'SAM × ' + o + '% obtainable';
    }
    ['cN', 'cU', 'cP', 'cS', 'cO'].forEach(function (id) { $(id).addEventListener('input', run); });
    run();
  })();
  </script>''',
),
# ───────────────────────────────── 5. Startup market research guide
dict(
    path='/insights/startup-market-research/',
    title='How to Do Market Research for a Startup',
    desc='How to do market research for a startup: the five questions to answer, primary vs secondary research, where the data comes from, and what investors check.',
    crumbs=[('Guides', SITE + '/insights/')], crumb='Startup market research',
    preset='research', eyebrow='Startup guide',
    h1='How to do market research for a startup',
    lede='The questions to answer first, where to find the data, and when to get help.',
    cta2=('/market-research-consultant-for-startups/', 'Research for startups'),
    schema=article('How to do market research for a startup',
                   'How to do market research for a startup: the five questions to answer, primary vs secondary research, where the data comes from, and what investors check.'),
    sections=[
('Start here', 'The five questions startup market research answers', '''<p>Market research for a startup is not a report for its own sake. It exists to answer the questions that decide whether to build, raise, launch or change course. Most early research comes down to five:</p>
<ol>
<li><strong>Is the problem real?</strong> Do buyers have it, feel it, and already spend time or money on it?</li>
<li><strong>Who buys?</strong> The specific buyer, the budget it comes from, and who else signs off.</li>
<li><strong>How big is the market?</strong> TAM, SAM and SOM, built so an investor can check the inputs. Try the <a href="/tam-sam-som-calculator/">TAM, SAM, SOM calculator</a>.</li>
<li><strong>Who else solves it?</strong> Direct competitors, indirect alternatives and the status quo. See our <a href="/insights/competitive-landscape-analysis/">competitive landscape analysis guide</a>.</li>
<li><strong>What will they pay?</strong> Price points, pricing models, and the cost of the alternatives. See <a href="/competitive-pricing-analysis/">competitive pricing analysis</a>.</li>
</ol>'''),
('Methods', 'Primary and secondary research', '''<p><strong>Secondary research</strong> uses data that already exists: government statistics, industry reports, company filings, competitor websites, patents and academic papers. It is fast and cheap, and it is where to start.</p>
<p><strong>Primary research</strong> collects new data directly from buyers: interviews, surveys, pilots and pre-orders. It is slower, but it is the only way to learn why buyers act the way they do.</p>
<p>Use secondary research to size the market and map competitors, then primary research to test the problem, the buyer and the price.</p>'''),
('Step by step', 'A step-by-step plan', '''<ol>
<li>Write the decision you need to make and the questions that would answer it.</li>
<li>Define the buyer in one sentence, including the setting and the budget.</li>
<li>Gather secondary data on market size, growth and competitors. Record every source and date.</li>
<li>Interview 10 to 20 potential buyers about the problem, current workarounds and what they pay today. Ask about past behavior, not opinions about your idea.</li>
<li>Build a bottom-up market size from counts you can source.</li>
<li>Map competitors and pricing.</li>
<li>Summarize what you learned, what is still assumed, and what you will test next.</li>
</ol>'''),
('Sources', 'Where the data comes from', '''<p>Good starting points are government statistics (U.S. Census Bureau, Bureau of Labor Statistics), public company filings, patent databases and competitors' own websites. Each defines the market a little differently, so the hard part is not finding a number but reconciling several, sourcing each input, and checking that the definition matches your product.</p>
<p>That reconciliation is most of the work in a report an investor will scrutinize, and it is what our <a href="/services/">fixed-price packages</a> deliver.</p>'''),
('Investors', 'What investors check', '''<p>Investors rarely argue with a market figure directly. They ask where each input came from. A bottom-up market size with named sources, a competitor list that includes the status quo, and a price backed by comparison will hold up. A single top-down number from a press release will not.</p>
<p>Our guides on <a href="/insights/when-do-you-need-market-research/">when you need market research</a> and <a href="/insights/competitor-analysis-for-pitch-deck/">competitor analysis for a pitch deck</a> go deeper.</p>'''),
('Help', 'When to hire help', '''<p>Do the early, cheap research yourself. It teaches you the market. Bring in a <a href="/market-research-consulting/">market research consultant</a> when the stakes rise: a fundraise, a launch, a pricing decision, or when you need a sourced report an outsider will scrutinize. ZKK's fixed-price packages for startups run from $2,499 to $7,499; see <a href="/market-research-consultant-for-startups/">which package fits each stage</a>.</p>'''),
    ],
    faq=[
('How much should a startup spend on market research?', 'Early research can cost little beyond time. Professional research usually starts in the low thousands of dollars. ZKK packages run from $2,499 to $7,499 at fixed prices.'),
('How many customer interviews are enough?', 'Ten to twenty interviews with the right buyers usually show clear patterns. Keep going until new interviews stop telling you anything new.'),
('Can I do startup market research with AI tools?', 'AI tools are useful for a first draft and for finding sources. Check every figure they give you against the original source, because they can state wrong numbers confidently.'),
('What is the difference between market research and market sizing?', 'Market sizing estimates how big the opportunity is. Market research is broader and covers buyers, competitors, pricing and risks as well.'),
('When is it too early for market research?', 'It is rarely too early for interviews and secondary research. Paid research makes most sense once you have a specific decision to make.'),
    ],
    related=['calculator', 'landscape', 'consulting'],
    cta_head='Facing a decision that needs real numbers?',
    cta_sub='Tell us the decision. We will scope sourced research at a fixed price.',
),
]
