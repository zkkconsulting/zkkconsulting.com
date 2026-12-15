/* ═══════════════════════════════════════════════════════════════════
   ZKK Consulting LLC — shared site behaviour (v5)
   Nav shrink, mobile menu, scroll reveal, smooth anchors.
   Nothing on the site depends on this file to be readable.
   ═══════════════════════════════════════════════════════════════════ */
(function () {
  'use strict';
    document.documentElement.classList.add('js');

  var reduceMotion = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var hasGSAP = typeof window.gsap !== 'undefined';
  var hasST = hasGSAP && typeof window.ScrollTrigger !== 'undefined';
  var animate = hasGSAP && !reduceMotion;
  if (hasST) gsap.registerPlugin(ScrollTrigger);

  window.ZKK = { reduceMotion: reduceMotion, animate: animate, hasST: hasST };



  /* ── HERO LOGOS: continuous conveyor belt (track duplicated for a seamless loop) ── */
  (function () {
    var row = document.querySelector('.page-hero .logo-row');
    if (!row) return;
    var imgs = Array.prototype.slice.call(row.querySelectorAll('img'));
    if (imgs.length < 3) return;
    var track = document.createElement('div'); track.className = 'logo-track';
    imgs.concat(imgs.map(function (im) { var c = im.cloneNode(true); c.setAttribute('aria-hidden', 'true'); c.alt = ''; return c; }))
        .forEach(function (im) { track.appendChild(im); });
    row.appendChild(track); row.classList.add('is-belt');
  })();

  /* ── Reviews "Trusted by" logos: an endless marquee (about 36s per lap) that eases to a stop on hover or touch.
        The logo set is repeated until it is wider than the strip, then doubled, so the loop never shows a gap.
        Reduced motion keeps the static wrapped grid from the HTML. ── */
  (function () {
    var row = document.querySelector('#reviews .rv-logos');
    if (!row || reduceMotion || !row.animate) return;
    var imgs = Array.prototype.slice.call(row.querySelectorAll('img')), track = null, anim = null, lastW = 0, rate = 1, goal = 1, raf = 0;
    imgs.forEach(function (im) { im.loading = 'eager'; });
    function copy(im) { var c = im.cloneNode(true); c.setAttribute('aria-hidden', 'true'); c.alt = ''; return c; }
    function build() {
      if (innerWidth === lastW && track) return; lastW = innerWidth;
      if (anim) anim.cancel();
      if (track) { imgs.forEach(function (im) { row.appendChild(im); }); track.remove(); }
      track = document.createElement('div'); track.className = 'rv-loop';
      imgs.forEach(function (im) { track.appendChild(im); });
      row.appendChild(track); row.classList.add('is-loop');
      var set = track.scrollWidth, reps = Math.max(1, Math.ceil(row.clientWidth / set));
      for (var r = 1; r < reps; r++) imgs.forEach(function (im) { track.appendChild(copy(im)); });
      Array.prototype.slice.call(track.children).forEach(function (im) { track.appendChild(copy(im)); });   // second half, for the seamless -50% loop
      anim = track.animate([{ transform: 'translateX(0)' }, { transform: 'translateX(-50%)' }], { duration: 36000 * reps, iterations: Infinity });
      anim.playbackRate = rate;
    }
    // ease the playback rate toward 0 (pause) or 1 (play) instead of stopping dead
    function ease() {
      rate += (goal - rate) * 0.12;
      if (Math.abs(goal - rate) < 0.005) rate = goal;
      if (anim) anim.playbackRate = rate;
      raf = rate === goal ? 0 : requestAnimationFrame(ease);
    }
    function to(g) { goal = g; if (!raf) raf = requestAnimationFrame(ease); }
    var hold;
    row.addEventListener('mouseenter', function () { to(0); });
    row.addEventListener('mouseleave', function () { to(1); });
    row.addEventListener('focusin', function () { to(0); });
    row.addEventListener('focusout', function () { to(1); });
    row.addEventListener('touchstart', function () { clearTimeout(hold); to(0); }, { passive: true });
    row.addEventListener('touchend', function () { clearTimeout(hold); hold = setTimeout(function () { to(1); }, 1600); });
    Promise.all(imgs.map(function (im) { return im.complete ? 0 : new Promise(function (r) { im.addEventListener('load', r); im.addEventListener('error', r); }); }))
      .then(build);
    var t; addEventListener('resize', function () { clearTimeout(t); t = setTimeout(build, 150); });
  })();

  /* ── FAQ: smooth open/close for <details> ── */
  document.querySelectorAll('.faq-item').forEach(function (d) {
    var sum = d.querySelector('summary'), ans = d.querySelector('.faq-answer');
    if (!sum || !ans) return;
    var anim = null;
    sum.addEventListener('click', function (e) {
      if (reduceMotion || !d.animate) return;
      e.preventDefault();
      if (anim) anim.cancel();
      var opening = !d.open;
      var startH = d.offsetHeight;
      if (opening) d.open = true;
      var endH = opening ? sum.offsetHeight + ans.offsetHeight + (parseFloat(getComputedStyle(d).borderTopWidth) || 0) * 2 : sum.offsetHeight + (parseFloat(getComputedStyle(d).borderTopWidth) || 0) * 2;
      d.style.overflow = 'hidden';
      anim = d.animate({ height: [startH + 'px', endH + 'px'] }, { duration: 380, easing: 'cubic-bezier(.22,.8,.3,1)' });
      ans.animate({ opacity: opening ? [0, 1] : [1, 0], transform: opening ? ['translateY(-6px)', 'none'] : ['none', 'translateY(-6px)'] }, { duration: 320, easing: 'ease' });
      anim.onfinish = anim.oncancel = function () { if (!opening) d.open = false; d.style.overflow = ''; anim = null; };
    });
  });

  /* Scroll reveal removed: content is visible on load. */
  if (animate) document.body.classList.add('js-anim');

  /* ── STABLE PAGE HEIGHT: measure each section once so content-visibility never changes the page length mid-scroll ── */
  (function () {
    var secs = Array.prototype.slice.call(document.querySelectorAll('main section:not(.page-hero):not(.deck-slide)'));
    function measure() {
      secs.forEach(function (x) { x.style.contentVisibility = 'visible'; });
      var hs = secs.map(function (x) { return x.getBoundingClientRect().height; });
      secs.forEach(function (x, i) { if (hs[i] > 0) x.style.containIntrinsicSize = 'auto ' + Math.round(hs[i]) + 'px'; x.style.contentVisibility = ''; });
      window.__maxAt = 0; if (window.ZKK) window.ZKK.page = Date.now();
    }
    var t = 0;
    window.addEventListener('load', function () { setTimeout(measure, 300); });
    window.addEventListener('resize', function () { clearTimeout(t); t = setTimeout(measure, 400); });
  })();

  /* ── NAV SHRINK ── */
  var nav = document.getElementById('nav');
  var homeHero = document.querySelector('.page-hero');
  var isHome = document.body.classList.contains('hero-pg');
  if (nav) {
    if (isHome) nav.classList.add('hero-home');
    var navLogo = nav.querySelector('.nav-logo');
    if (isHome && homeHero && navLogo) { var hl = navLogo.cloneNode(true); hl.classList.add('hero-logo'); hl.setAttribute('tabindex', '-1'); hl.setAttribute('aria-hidden', 'true'); homeHero.appendChild(hl); }
    var onScroll = function () {
      var y = window.pageYOffset || document.documentElement.scrollTop;
      var sh = lastShrink ? y > 16 : y > 44,   /* a dead zone so the bar never flips back and forth near the edge */ oh = isHome ? y < 8 : (homeHero ? y < heroLimit : false); /* flips as the logo docks */
      var li = y > logoPass; if (li !== lastLogo) { nav.classList.toggle('logo-in', li); lastLogo = li; }
      if (sh !== lastShrink) { nav.classList.toggle('shrink', sh); lastShrink = sh; }
      if (homeHero && oh !== lastOnHero) { nav.classList.toggle('on-hero', oh); lastOnHero = oh; }
    };
    var lastShrink = null, lastOnHero = null, lastLogo = null, heroLimit = 0, logoPass = 0;
    var measureHero = function () { heroLimit = homeHero ? homeHero.offsetHeight - nav.offsetHeight : 0; var hl = homeHero && homeHero.querySelector('.hero-logo'); logoPass = hl && hl.offsetParent ? hl.offsetTop + hl.offsetHeight - nav.offsetHeight * 0.6 : 0; onScroll(); };
    window.addEventListener('resize', measureHero);
    window.addEventListener('load', measureHero);
    setTimeout(measureHero, 0);
    window.addEventListener('scroll', onScroll, { passive: true });
    onScroll();
  }

  /* ── AURORA LAYER (hero, CTA band, footer): compositor-only blobs, paused offscreen ── */
  var hosts = document.querySelectorAll('.page-hero, .cta-band, footer');
  hosts.forEach(function (h) {
    if (h.querySelector(':scope > .aurora')) return;
    var d = document.createElement('div'); d.className = 'aurora'; d.setAttribute('aria-hidden', 'true');
    d.innerHTML = '<i></i><i></i><i></i><i></i><i></i>';
    h.insertBefore(d, h.firstChild);
  });
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (en) {
      en.forEach(function (e) { e.target.classList.toggle('is-off', !e.isIntersecting); });
    });
    hosts.forEach(function (h) { io.observe(h); });
  }

  /* ── SPOTLIGHT CARDS: glow follows cursor on the hovered card only ── */
  var glassSel = '.card, .faq-item, .terms-item, .spotlight, .review-card';
  document.addEventListener('pointermove', function (e) {
    var el = e.target.closest && e.target.closest(glassSel);
    if (!el) return;
    var r = el.getBoundingClientRect();
    el.style.setProperty('--cx', (e.clientX - r.left) + 'px');
    el.style.setProperty('--cy', (e.clientY - r.top) + 'px');
  }, { passive: true });

  /* ── BACKGROUND PATHS: flowing white lines in each content section (built when first seen) ── */
  if (!reduceMotion && 'IntersectionObserver' in window) {
    var NS = 'http://www.w3.org/2000/svg';
    var buildPaths = function (sec, flip) {
      var svg = document.createElementNS(NS, 'svg');
      svg.setAttribute('class', 'bg-paths'); svg.setAttribute('viewBox', '0 0 696 316');
      svg.setAttribute('preserveAspectRatio', 'xMidYMid slice'); svg.setAttribute('aria-hidden', 'true');
      [1, -1].forEach(function (pos) {
        for (var i = 0; i < 9; i++) {
          var k = i * 4, o = 380 - k * 5 * pos;
          var path = document.createElementNS(NS, 'path');
          path.setAttribute('d', 'M-' + o + ' -' + (189 + k * 6) + 'C-' + o + ' -' + (189 + k * 6) + ' -' + (312 - k * 5 * pos) + ' ' + (216 - k * 6) + ' ' + (152 - k * 5 * pos) + ' ' + (343 - k * 6) + 'C' + (616 - k * 5 * pos) + ' ' + (470 - k * 6) + ' ' + (684 - k * 5 * pos) + ' ' + (875 - k * 6) + ' ' + (684 - k * 5 * pos) + ' ' + (875 - k * 6));
          path.setAttribute('pathLength', '1');
          path.setAttribute('stroke-width', (0.3 + i * 0.035).toFixed(2));
          path.setAttribute('stroke-opacity', (0.07 + i * 0.016).toFixed(3));
          path.style.setProperty('--d', (28 + ((i * 7 + (pos > 0 ? 3 : 11)) % 17)) + 's');
          path.style.animationDelay = '-' + ((i * 2.3) % 20).toFixed(1) + 's';
          svg.appendChild(path);
        }
      });
      if (flip) svg.style.transform = 'scaleX(-1)';
      sec.insertBefore(svg, sec.firstChild);
    };
    var secs = Array.prototype.slice.call(document.querySelectorAll('main section:not(.deck-slide)')).filter(function (x) {
      return !x.classList.contains('page-hero') && !x.classList.contains('bp-hero') && !x.classList.contains('hero-paper') && !x.classList.contains('tour') && !x.classList.contains('legal-item');
    });
    var pio = new IntersectionObserver(function (en) {
      en.forEach(function (e) {
        if (e.isIntersecting && !e.target.querySelector(':scope > .bg-paths')) buildPaths(e.target, secs.indexOf(e.target) % 2);
        e.target.classList.toggle('is-off', !e.isIntersecting);
      });
    }, { rootMargin: '150px' });
    secs.forEach(function (x) { pio.observe(x); });
  }

  // Progress bar and section rail removed so the nav is the only bar at the top.
  window.ZKK.buildRail = window.ZKK.railLayout = function () {};

  /* ── SMOOTH SCROLL + HASH ── */
  var navH = 72;
  var scrollRaf = 0;
  function stopScroll() { if (scrollRaf) { cancelAnimationFrame(scrollRaf); scrollRaf = 0; document.documentElement.style.scrollBehavior = ''; document.documentElement.classList.remove('sj'); } }
  ['wheel', 'touchstart', 'keydown', 'mousedown'].forEach(function (ev) { window.addEventListener(ev, stopScroll, { passive: true }); });
  // one eased scroll that re-reads the target every frame, so late layout shifts (lazy sections, fade-ins) can't make it jerk or overshoot
  function scrollToTarget(target) {
    stopScroll();
    function want() { return Math.max(0, target.getBoundingClientRect().top + window.pageYOffset - navH + 1); }
    document.documentElement.classList.add('sj'); // render every section at its real height while scrolling, so the target can't move under us
    var from = window.pageYOffset || 0;
    if (reduceMotion) { window.scrollTo({ top: want(), behavior: 'instant' }); document.documentElement.classList.remove('sj'); return; }
    document.documentElement.style.scrollBehavior = 'auto'; // CSS smooth-scroll would turn every frame into its own animation and fight the next one
    var t0 = performance.now(), dur = Math.min(1500, 650 + Math.abs(want() - from) * 0.3);
    (function step(now) {
      var p = Math.min(1, (now - t0) / dur), e = p < .5 ? 4 * p * p * p : 1 - Math.pow(-2 * p + 2, 3) / 2; // easeInOutCubic
      window.scrollTo({ top: from + (want() - from) * e, behavior: 'instant' });
      if (p < 1) scrollRaf = requestAnimationFrame(step); else { scrollRaf = 0; document.documentElement.style.scrollBehavior = ''; document.documentElement.classList.remove('sj'); }
    })(t0);
  }
  document.querySelectorAll('a[href^="#"]').forEach(function (link) {
    link.addEventListener('click', function (ev) {
      var id = link.getAttribute('href');
      if (id === '#' || id.length < 2) return;
      var target = document.querySelector(id);
      if (!target) return;
      ev.preventDefault();
      scrollToTarget(target);
      if (history.pushState) history.pushState(null, '', id);
      else window.location.hash = id;
    });
  });
  window.addEventListener('popstate', function () {
    var h = window.location.hash;
    if (h && h.length > 1) { var t = document.querySelector(h); if (t && !t.classList.contains('pf-anchor')) scrollToTarget(t); }
  });
  if (window.location.hash && window.location.hash.length > 1) {
    var initTarget = document.querySelector(window.location.hash);
    if (initTarget && !initTarget.classList.contains('pf-anchor')) window.setTimeout(function () { scrollToTarget(initTarget); }, 60);
  }

  /* ── MOBILE MENU ── */
  var hamburger = document.getElementById('hamburger');
  var mobileMenu = document.getElementById('mobileMenu');
  if (hamburger && mobileMenu) {
    var closeMenu = function () {
      hamburger.classList.remove('open');
      mobileMenu.classList.remove('open');
      hamburger.setAttribute('aria-expanded', 'false');
      document.body.style.overflow = '';
    };
    hamburger.addEventListener('click', function () {
      var open = mobileMenu.classList.toggle('open');
      hamburger.classList.toggle('open', open);
      hamburger.setAttribute('aria-expanded', open ? 'true' : 'false');
      document.body.style.overflow = open ? 'hidden' : '';
    });
    var mc = document.getElementById('mobileClose');
    if (mc) mc.addEventListener('click', closeMenu);
    document.querySelectorAll('.mobile-link').forEach(function (l) { l.addEventListener('click', closeMenu); });
    mobileMenu.addEventListener('click', function (e) { if (e.target === mobileMenu) closeMenu(); });   // tap the dimmed page to close
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') closeMenu(); });
  }

  /* ── ACTIVE IN-PAGE NAV LINK ── */
  var navLinks = Array.prototype.slice.call(document.querySelectorAll('.nav-links a[href^="#"]'));
  var sections = navLinks.map(function (a) { return document.querySelector(a.getAttribute('href')); }).filter(Boolean);
  if ('IntersectionObserver' in window && sections.length) {
    var navObs = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) {
          var id = e.target.id;
          navLinks.forEach(function (a) { a.classList.toggle('active', a.getAttribute('href') === '#' + id); });
        }
      });
    }, { rootMargin: '-45% 0px -50% 0px' });
    sections.forEach(function (s) { navObs.observe(s); });
  }
})();

/* ── Quiet scroll reveal (new components only): fade and rise once, staggered within a group ── */
(function () {
  if (!('IntersectionObserver' in window) || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  var groups = ['.h-tiles > *', '.h-prices > *', '.h-steps > *', '.h-people > *', '.pz-grid > *', '.pz-caps > *', '.pz-terms > *', '.smp-grid > *', '.tm-grid > *', '.ig-grid > *', '.ig-list > *', '.pz-bundles > *', '.ig-feature',
                '.h-patent', '.pz-patent', '.pz-table'];   // headings are never hidden
  var els = document.querySelectorAll(groups.join(','));
  if (!els.length) return;
  document.documentElement.classList.add('rv-on');
  els.forEach(function (el) {
    var i = Array.prototype.indexOf.call(el.parentNode.children, el);
    el.classList.add('rv');
    el.style.setProperty('--rv-d', Math.min(i, 6) * 0.06 + 's');
  });
  var io = new IntersectionObserver(function (en) {
    en.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
  }, { rootMargin: '0px 0px -8% 0px' });
  els.forEach(function (el) { io.observe(el); });
})();

/* ── LEAVE US A REVIEW: footer button + dialog on every page, sent in the background ── */
(function () {
  // FormSubmit endpoint for every form on the site. Swap the address for your FormSubmit alias to keep it out of the page source.
  var FORM_ENDPOINT = 'https://formsubmit.co/ajax/info@zkkconsulting.com';
  var brand = document.querySelector('footer .footer-brand');
  if (!brand || !window.fetch) return;
  // shareable link: any page + #leave-review opens the form, e.g. https://zkkconsulting.com/#leave-review
  var HASH = '#leave-review';
  var btn = document.createElement('a');
  btn.href = HASH; btn.className = 'footer-social footer-review';
  btn.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2.5l2.9 6.1 6.6.8-4.9 4.6 1.3 6.6L12 17.3l-5.9 3.3 1.3-6.6-4.9-4.6 6.6-.8z"/></svg>Leave us a review';
  var li = brand.querySelector('a.footer-social');   // sits in one row beside the LinkedIn pill
  var row = document.createElement('div'); row.className = 'footer-pills';
  if (li) { li.parentNode.insertBefore(row, li); brand.querySelectorAll('a.footer-social').forEach(function (a) { row.appendChild(a); }); } else brand.appendChild(row);
  row.appendChild(btn);
  var dlg = document.createElement('dialog');
  dlg.className = 'rv-dialog'; dlg.setAttribute('aria-labelledby', 'rvTitle');
  dlg.innerHTML =
    '<form class="rv-form" method="dialog" novalidate>' +
      '<button type="button" class="rv-x" aria-label="Close">×</button>' +
      '<h2 id="rvTitle">Leave us a review</h2>' +
      '<p class="rv-sub">Worked with us? A sentence or two helps other teams decide.</p>' +
      '<label><b>Your name</b><input name="name" required maxlength="60" autocomplete="name"></label>' +
      '<label><b>Company or role <span>(optional)</span></b><input name="company" maxlength="80" autocomplete="organization"></label>' +
      '<label><b>Your review</b><textarea name="review" required maxlength="500" rows="4"></textarea></label>' +
      '<input type="text" name="_honey" tabindex="-1" autocomplete="off" style="display:none">' +
      '<button type="submit" class="btn btn-primary">Submit review</button>' +
      '<p class="rv-note">Reviews are checked against real engagements before we publish them. By submitting, you allow ZKK Consulting LLC to publish your review, name and company on this site.</p>' +
    '</form>' +
    '<div class="rv-done" hidden><h2 class="rv-thanks"><span>Thank you</span></h2><p>Your feedback is greatly appreciated!</p><button type="button" class="btn btn-primary rv-close">Close</button></div>';
  document.body.appendChild(dlg);
  var form = dlg.querySelector('form'), done = dlg.querySelector('.rv-done'), send = form.querySelector('[type="submit"]');
  // opens and closes slowly: CSS fades and lifts it in, and close() plays the reverse before the dialog actually closes
  var calm = matchMedia('(prefers-reduced-motion: reduce)').matches, closing = 0;
  function open() { if (dlg.open) return; clearTimeout(closing); dlg.classList.remove('rv-out'); form.hidden = false; done.hidden = true; done.classList.remove('is-on'); dlg.showModal(); }
  function close() {
    if (!dlg.open || dlg.classList.contains('rv-out')) return;
    if (calm) return dlg.close();
    dlg.classList.add('rv-out');
    closing = setTimeout(function () { dlg.close(); dlg.classList.remove('rv-out'); }, 450);
  }
  dlg.addEventListener('cancel', function (e) { e.preventDefault(); close(); });
  dlg.addEventListener('close', function () { if (location.hash === HASH && history.replaceState) history.replaceState(null, '', location.pathname + location.search); });
  btn.addEventListener('click', function (e) { e.preventDefault(); if (history.replaceState) history.replaceState(null, '', HASH); open(); });
  window.addEventListener('hashchange', function () { if (location.hash === HASH) open(); });
  if (location.hash === HASH) setTimeout(open, 300);
  dlg.querySelector('.rv-x').addEventListener('click', close);
  dlg.querySelector('.rv-close').addEventListener('click', close);
  dlg.addEventListener('click', function (e) { if (e.target === dlg) close(); });
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    if (!form.checkValidity()) { form.reportValidity(); return; }
    var data = new FormData(form);
    data.append('_subject', 'New review submission from zkkconsulting.com');
    data.append('_cc', 'zolomon@zkkconsulting.com,jad@zkkconsulting.com');
    data.append('_template', 'table'); data.append('_captcha', 'false');
    send.disabled = true; send.textContent = 'Sending…';
    fetch(FORM_ENDPOINT, { method: 'POST', body: data, headers: { Accept: 'application/json' } })
      .then(function (r) { if (!r.ok) throw new Error(r.status); form.reset(); form.hidden = true; done.hidden = false;
        requestAnimationFrame(function () { requestAnimationFrame(function () { done.classList.add('is-on'); }); }); })   // highlighter swipes in, like Book a call
      .catch(function () { alert('That did not send. Please try again, or email info@zkkconsulting.com.'); })
      .then(function () { send.disabled = false; send.textContent = 'Submit review'; });
  });
})();

/* ── Home hero video: fetched after the page loads, on every device. Plays while the hero is on screen and the tab is open;
      pauses otherwise so scrolling the rest of the page stays smooth ── */
(function () {
  var v = document.querySelector('video.hero-vid[data-mp4]');
  if (!v) return;
  var seen = true;
  var sync = function () {
    if (seen && !document.hidden) { if (v.paused) { var p = v.play(); if (p && p.catch) p.catch(function () {}); } }
    else if (!v.paused) v.pause();
  };
  var go = function () {
    [['webm', 'video/webm'], ['mp4', 'video/mp4']].forEach(function (x) {
      var s = document.createElement('source'); s.src = v.dataset[x[0]]; s.type = x[1]; v.appendChild(s);
    });
    v.load(); sync();
    // keep looping: phones pause or end a looped clip on their own (power saving, buffering, network hiccup), so restart it whenever it is on screen
    v.addEventListener('ended', function () { v.currentTime = 0; sync(); });
    v.addEventListener('pause', function () { if (seen && !document.hidden && !v.ended) setTimeout(sync, 150); });
    v.addEventListener('stalled', function () { setTimeout(sync, 400); });
    v.addEventListener('canplay', sync);
    setInterval(function () { if (seen && !document.hidden && v.paused) sync(); }, 2000);
    if ('IntersectionObserver' in window) new IntersectionObserver(function (e) { seen = e[0].isIntersecting; sync(); }).observe(v);
    document.addEventListener('visibilitychange', sync);
    addEventListener('pageshow', sync);
    addEventListener('touchstart', sync, { once: true, passive: true });   // iOS Low Power Mode only plays after a touch
  };
  if (document.readyState === 'complete') go(); else addEventListener('load', go);
})();

/* ── Lead source: how this visitor first found us, sent only with an intake form they submit (no cookies, stays in their browser) ── */
(function () {
  try {
    var K = 'zkk-src', s = JSON.parse(localStorage.getItem(K) || 'null'), q = new URLSearchParams(location.search);
    if (!s) {
      var r = document.referrer, host = '';
      try { host = r ? new URL(r).host : ''; } catch (e) {}
      s = { from: q.get('utm_source') || q.get('ref') || (host && host !== location.host ? host : 'direct'),
            campaign: q.get('utm_campaign') || '', landing: location.pathname, date: new Date().toISOString().slice(0, 10) };
      localStorage.setItem(K, JSON.stringify(s));
    }
    var pages = JSON.parse(sessionStorage.getItem('zkk-pages') || '[]');
    if (pages[pages.length - 1] !== location.pathname) { pages.push(location.pathname); sessionStorage.setItem('zkk-pages', JSON.stringify(pages.slice(-15))); }
    var f = document.getElementById('intakeForm'); if (!f) return;
    var add = function (n, v) { var i = document.createElement('input'); i.type = 'hidden'; i.name = n; i.value = v; f.appendChild(i); };
    add('Lead source', s.from + (s.campaign ? ' / ' + s.campaign : ''));
    add('First page', s.landing + ' (' + s.date + ')');
    add('Pages this visit', pages.join(' > '));
    add('Referral pricing on', localStorage.getItem('zkk-ref') === '1' ? 'yes' : 'no');
  } catch (e) {}
})();

/* No one-word last lines: glue each text block's last two words with a
   no-break space. Reverted if the glued pair would overflow its box on a narrow screen. */
(function () {
  function glue() {
    document.querySelectorAll('main p, main li, main td, main th, main h1, main h2, main h3, main h4, main summary, main .lede, footer p, footer li').forEach(function (el) {
      if (el.querySelector('p, li, ul, ol, div, table')) return;
      var w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT), nodes = [];
      while (w.nextNode()) if (w.currentNode.data.trim()) nodes.push(w.currentNode);
      var words = el.textContent.trim().split(/\s+/);
      if (words.length < 3 || (words[words.length - 2] + words[words.length - 1]).length > 40) return;
      var undo = function (n, old) { if (el.scrollWidth > el.clientWidth + 1) n.data = old; };
      for (var i = nodes.length - 1; i >= 0; i--) {
        var n = nodes[i], d = n.data.replace(/\s+$/, ''), k = d.lastIndexOf(' ');
        if (i === nodes.length - 1 && k > -1 && d.slice(0, k).trim()) { var o = n.data; n.data = d.slice(0, k) + '\u00A0' + n.data.slice(k + 1); undo(n, o); return; }
        if (i < nodes.length - 1 && /\s$/.test(n.data)) { var o2 = n.data; n.data = n.data.replace(/\s+$/, '\u00A0'); undo(n, o2); return; }
        if (i < nodes.length - 1) return;
      }
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', glue); else glue();
})();

/* Home package buttons: let the fill animation play, then follow the link (instant with reduced motion or a modifier key) */
document.addEventListener('click', function (e) {
  var a = e.target.closest && e.target.closest('.pkg-grid.exec .pkg-btn');
  if (!a || e.metaKey || e.ctrlKey || e.shiftKey || e.button || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  e.preventDefault();
  a.classList.add('go');
  setTimeout(function () { location.href = a.href; }, 800);
});
window.addEventListener('pageshow', function () { document.querySelectorAll('.pkg-btn.go').forEach(function (a) { a.classList.remove('go'); }); });
