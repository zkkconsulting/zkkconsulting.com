/* ═══════════════════════════════════════════════════════════════════
   Market Readiness Checklist signup: one inline card at the bottom of
   every page, above the closing call to action. No popup.
   Loaded by analytics.js only when LEAD_MAGNET_ENABLED is true.
   Styled as a split signup band (product shot beside a bold panel). The email goes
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
    // Split signup band: a big product shot on paper beside a bold, plain panel (PacSun signup feel, NYT type). Layout follows the band's own width.
    ':root body section.lm-inline.lm-inline{padding:clamp(2.5rem,5vw,4.5rem) var(--edge,6vw)!important;container-type:inline-size;background:#fff!important;background-image:none!important}' +
    '.lm-card{max-width:1120px;margin:0 auto;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);border:1px solid #121212;background:#fff;color:#121212;text-align:left}' +
    '.lm-pages{position:relative;min-height:400px;overflow:hidden;background:#efece4}' +
    '.lm-pages img{position:absolute;top:50%;left:50%;width:min(44%,190px);height:auto;background:#fff;box-shadow:0 2px 4px rgba(0,0,0,.06),0 24px 48px rgba(0,0,0,.18);transition:transform .7s cubic-bezier(.22,1,.36,1)}' +
    '.lm-pages img:first-child{z-index:2;transform:translate(-78%,-52%) rotate(-5deg)}.lm-pages img:last-child{z-index:1;transform:translate(-22%,-44%) rotate(6deg)}' +
    '@media (hover:hover){.lm-card:hover .lm-pages img:first-child{transform:translate(-84%,-54%) rotate(-7deg)}.lm-card:hover .lm-pages img:last-child{transform:translate(-16%,-42%) rotate(8deg)}}' +
    '.lm-main{display:flex;flex-direction:column;justify-content:center;gap:1.6rem;padding:clamp(2rem,5cqi,3.5rem)}' +
    '.lm-kicker{display:block;margin-bottom:.9rem;font:700 .72rem/1 var(--sans,"Inter",sans-serif);letter-spacing:.16em;text-transform:uppercase;color:#b45309}' +
    ':root body .lm-card h2{margin:0;font:800 clamp(2rem,4.4cqi,3rem)/.98 var(--sans,"Inter",sans-serif)!important;letter-spacing:-.03em;text-transform:uppercase;text-wrap:balance;color:#121212!important;text-align:left!important}' +
    '.lm-card .lm-sub{margin:.9rem 0 0;color:#4a4a4a;font:italic 400 1.1rem/1.45 Georgia,serif;text-wrap:pretty;max-width:30ch}' +
    '.lm-form{display:flex;flex-direction:column;gap:.75rem}' +
    // underline field, like a fashion-site signup
    '.lm-form input[type="email"]{min-height:48px;padding:0 .1rem;font:400 1.05rem var(--sans,"Inter",sans-serif);color:#121212;color-scheme:light;background:transparent;border:0;border-bottom:2px solid #121212;border-radius:0;box-shadow:none}' +
    '.lm-form input[type="email"]::placeholder{color:#8a8a8a}.lm-form input[aria-invalid="true"]{border-color:#b3261e}' +
    // pages restyle .btn-primary, so pin the square ink button
    ':root body .lm-card .btn-primary{width:100%;max-width:none;min-height:52px;border-radius:0!important;background:#121212!important;color:#fff!important;border:1px solid #121212!important;box-shadow:none;transform:none;letter-spacing:.12em}' +
    ':root body .lm-card .btn-primary:hover{background:#fff!important;color:#121212!important;border-color:#121212!important;transform:none;box-shadow:none}' +
    '.lm-card :focus-visible,.lm-form input:focus{outline:2px solid #1e40af;outline-offset:3px}' +
    '.lm-card .rv-note{margin:0;color:#727272;font-size:.78rem;line-height:1.5;text-wrap:pretty}' +
    '.lm-done{display:flex;flex-direction:column;gap:.75rem}.lm-done p{margin:0;color:#121212;font-size:.95rem}' +
    '@container (max-width:760px){.lm-card{grid-template-columns:minmax(0,1fr)}.lm-pages{min-height:260px;border-bottom:1px solid #121212}.lm-pages img{width:min(36%,150px)}}';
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
      '<div class="lm-pages" aria-hidden="true"><img src="' + PAGES[0] + '" alt="" width="190" height="246" loading="lazy"><img src="' + PAGES[1] + '" alt="" width="190" height="246" loading="lazy"></div>' +
      '<div class="lm-main"><div class="lm-copy"><span class="lm-kicker">Free download &middot; 20 questions</span><h2 id="lmTitle">The Market Readiness Checklist</h2>' +
      '<p class="lm-sub">Answer these before you pitch to investors. Free, straight to your inbox.</p></div>' +
      '<div class="lm-act">' + formHTML() + '</div></div></div>';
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
