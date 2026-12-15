/* ═══════════════════════════════════════════════════════════════════
   Market Readiness Checklist signup: one inline card at the bottom of
   every page, above the closing call to action. No popup.
   Loaded by analytics.js only when LEAD_MAGNET_ENABLED is true.
   Styled as an editorial band (rules, serif headline, ink button). The email goes
   to the Apps Script mailer (or FormSubmit until it is set), never to GA.
   ═══════════════════════════════════════════════════════════════════ */
(function () {
  var Z = window.zkk; if (!Z) return;
  // every page except the intake form (its own signup), the legal page and the post-submit thank-you
  if (/^\/(intake|legal)(\/|$)/.test(location.pathname) || /[?&]sent=1/.test(location.search)) return;
  var PDF = '/assets/downloads/zkk-medtech-market-readiness-checklist.pdf';
  var PAGES = ['/assets/downloads/checklist-page-1.jpg', '/assets/downloads/checklist-page-2.jpg'];
  // Google Apps Script web app that emails the PDF (see ops/checklist-mailer.gs). Until it is set,
  // signups go to FormSubmit like the intake form and the visitor just gets the download button.
  var SIGNUP_URL = '';
  var ENDPOINT = 'https://formsubmit.co/ajax/info@zkkconsulting.com';
  var path = location.pathname, q = new URLSearchParams(location.search);

  /* ── zkk_lm: 'subscribed' for a year swaps the form for "Download again" ── */
  var YEAR = 365 * 86400;
  function subscribe() {
    Z.setCookie('zkk_lm', 'subscribed', YEAR);
    Z.ls(function (s) { s.setItem('zkk_lm', JSON.stringify({ v: 'subscribed', exp: Date.now() + YEAR * 1000 })); });
  }
  function subscribed() {
    if (Z.getCookie('zkk_lm') === 'subscribed') return true;
    return Z.ls(function (s) { var o = JSON.parse(s.getItem('zkk_lm') || 'null'); return !!o && o.v === 'subscribed' && o.exp > Date.now(); });
  }
  if (q.get('lm') === 'reset') { Z.setCookie('zkk_lm', '', 0); Z.ls(function (s) { s.removeItem('zkk_lm'); }); }

  var css = document.createElement('style');
  css.textContent =
    // Editorial band, NYT style: rules instead of a card, serif headline, ink button. Layout follows the band's own width.
    ':root body section.lm-inline.lm-inline{padding:clamp(2.5rem,5vw,4rem) var(--edge,6vw)!important;container-type:inline-size;background:#fff!important;background-image:none!important}' +
    '.lm-card{max-width:1120px;margin:0 auto;display:grid;grid-template-columns:auto minmax(0,1fr) minmax(300px,380px);grid-template-areas:"pages copy act";gap:1.5rem 2.75rem;align-items:center;' +
      'padding:1.75rem 0 2rem;border-top:2px solid #121212;border-bottom:1px solid #dfdfdf;color:#121212;text-align:left}' +
    '.lm-pages{grid-area:pages;position:relative;width:150px;height:150px}.lm-card .lm-copy{grid-area:copy}' +
    '.lm-card .lm-act{grid-area:act;align-self:stretch;display:flex;flex-direction:column;justify-content:center;padding-left:2.75rem;border-left:1px solid #dfdfdf}' +
    '@container (max-width:860px){.lm-card{grid-template-columns:auto minmax(0,1fr);grid-template-areas:"pages copy" "act act"}' +
      '.lm-card .lm-act{padding:1.5rem 0 0;border-left:0;border-top:1px solid #dfdfdf}}' +
    '@container (max-width:520px){.lm-card{grid-template-columns:minmax(0,1fr);grid-template-areas:"copy" "pages" "act"}.lm-pages{height:130px}}' +
    // the two report pages, flat and slightly offset, like a product shot in a newspaper
    '.lm-pages img{position:absolute;top:0;width:98px;height:auto;background:#fff;border:1px solid #dfdfdf;box-shadow:0 1px 3px rgba(0,0,0,.08);transition:transform .5s cubic-bezier(.22,1,.36,1)}' +
    '.lm-pages img:first-child{left:0;z-index:2}.lm-pages img:last-child{left:46px;top:14px;z-index:1}' +
    '@media (hover:hover){.lm-card:hover .lm-pages img:last-child{transform:translateX(6px)}}' +
    '.lm-kicker{display:block;margin-bottom:.6rem;font:600 .72rem/1 var(--sans,"Inter",sans-serif);letter-spacing:.1em;text-transform:uppercase;color:#b45309}' +
    ':root body .lm-card h2{margin:0;font:700 clamp(1.5rem,3cqi,2.1rem)/1.15 "Lora",Georgia,serif!important;letter-spacing:-.01em;text-wrap:balance;max-width:22ch;color:#121212!important;text-align:left!important}' +
    '.lm-card .lm-sub{margin:.6rem 0 0;color:#5a5a5a;font:400 1.05rem/1.5 Georgia,serif;text-wrap:pretty}' +
    '.lm-form{display:flex;flex-direction:column;gap:.55rem}' +
    '.lm-form input[type="email"]{min-height:46px;padding:0 .9rem;font:400 1rem var(--sans,"Inter",sans-serif);color:#121212;color-scheme:light;background:#fff;border:1px solid #c7c7c7;border-radius:2px;box-shadow:none}' +
    '.lm-form input[type="email"]::placeholder{color:#8a8a8a}.lm-form input[aria-invalid="true"]{border-color:#b3261e}' +
    // pages restyle .btn-primary, so pin the ink button
    ':root body .lm-card .btn-primary{width:100%;max-width:none;min-height:46px;border-radius:2px!important;background:#121212!important;color:#fff!important;border:1px solid #121212!important;box-shadow:none;transform:none}' +
    ':root body .lm-card .btn-primary:hover{background:#3a3a3a!important;border-color:#3a3a3a!important;transform:none;box-shadow:none}' +
    '.lm-card :focus-visible,.lm-form input:focus{outline:2px solid #1e40af;outline-offset:2px}' +
    '.lm-card .rv-note{margin:.15rem 0 0;color:#727272;font-size:.78rem;line-height:1.5;text-wrap:pretty}' +
    '.lm-done{display:flex;flex-direction:column;gap:.55rem}.lm-done p{margin:0;color:#121212;font-size:.95rem}';
  document.head.appendChild(css);

  function formHTML() {
    return '<form class="lm-form" novalidate>' +
        '<label class="visually-hidden" for="lmEmail">Email address</label>' +
        '<input id="lmEmail" type="email" name="email" required maxlength="120" autocomplete="email" placeholder="you@company.com">' +
        '<input type="text" name="_honey" tabindex="-1" autocomplete="off" style="display:none" aria-hidden="true">' +
        '<button type="submit" class="btn btn-primary">Send me the free checklist</button>' +
        '<p class="rv-note" aria-live="polite">' + 'No spam. We\'ll use your email to personally reach out and explore how we can help.' + '</p>' +
      '</form>';
  }
  function showDownload(again) {
    var f = card.querySelector('.lm-form'); if (!f) return;
    f.outerHTML = '<div class="lm-done">' + (again || !SIGNUP_URL ? '' : '<p role="status">Sent. Check your inbox.</p>') +
      '<a class="btn btn-primary" href="' + PDF + '" download>' + (again ? 'Download' : 'Download now') + '</a></div>';
  }

  var bands = document.querySelectorAll('main .cta-band');
  var anchor = bands[bands.length - 1] || document.querySelector('footer.site-footer');
  if (!anchor) return;
  var sec = document.createElement('section');
  sec.className = 'alt lm-inline';
  sec.setAttribute('data-lm', 'inline');
  sec.setAttribute('aria-labelledby', 'lmTitle');
  sec.innerHTML = '<div class="lm-card">' +
      '<div class="lm-pages" aria-hidden="true"><img src="' + PAGES[0] + '" alt="" width="128" height="165" loading="lazy"><img src="' + PAGES[1] + '" alt="" width="128" height="165" loading="lazy"></div>' +
      '<div class="lm-copy"><span class="lm-kicker">Free download</span><h2 id="lmTitle">Get the Market Readiness Checklist for free.</h2>' +
      '<p class="lm-sub">20 questions to answer before you pitch to investors.</p></div>' +
      '<div class="lm-act">' + formHTML() + '</div></div>';
  anchor.parentNode.insertBefore(sec, anchor);
  var card = sec.querySelector('.lm-card');
  if (subscribed()) showDownload(true);

  var io = new IntersectionObserver(function (es) {
    if (es[0].intersectionRatio >= 0.5) { io.disconnect(); Z.track('lead_magnet_view', { form_location: 'inline' }); }
  }, { threshold: 0.5 });
  io.observe(card);

  card.addEventListener('submit', function (e) {
    e.preventDefault();
    var f = e.target, input = f.querySelector('input[type="email"]'), btn = f.querySelector('button'), note = f.querySelector('.rv-note');
    input.value = input.value.trim();
    var ok = input.checkValidity() && /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(input.value);
    input.setAttribute('aria-invalid', ok ? 'false' : 'true');
    if (!ok) { input.setCustomValidity('Please enter a valid email address.'); input.reportValidity(); input.setCustomValidity(''); return; }
    if (f.querySelector('[name="_honey"]').value) return;
    var req;
    if (SIGNUP_URL) {   // text/plain keeps it a simple request, so Apps Script needs no CORS preflight
      req = fetch(SIGNUP_URL, { method: 'POST', body: JSON.stringify({ email: input.value, source: 'inline', page: path }) })
        .then(function (r) { return r.json(); }).then(function (j) { if (!j.ok) throw new Error(j.error); });
    } else {
      var data = new FormData();
      data.append('email', input.value);
      data.append('Lead magnet', 'Market Readiness Checklist (' + path + ')');
      data.append('_subject', 'New checklist signup from zkkconsulting.com');
      data.append('_template', 'table'); data.append('_captcha', 'false');
      req = fetch(ENDPOINT, { method: 'POST', body: data, headers: { Accept: 'application/json' } })
        .then(function (r) { if (!r.ok) throw new Error(r.status); });
    }
    btn.disabled = true; btn.textContent = 'Sending…';
    req.then(function () {
      subscribe();
      Z.track('generate_lead', { lead_source: 'medtech_checklist', form_location: 'inline' });
      showDownload(false);
      card.querySelector('.lm-done a').focus();
    }).catch(function () {
      btn.disabled = false; btn.textContent = 'Send me the free checklist';
      note.setAttribute('role', 'alert'); note.textContent = 'That did not send. Please try again, or email info@zkkconsulting.com.';
    });
  });
})();
