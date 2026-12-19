(() => {
  const header = document.querySelector('.site-header');
  const toggle = document.querySelector('.nav-toggle');
  if (toggle && header) {
    toggle.addEventListener('click', () => {
      const open = header.classList.toggle('is-open');
      toggle.setAttribute('aria-expanded', open);
      toggle.textContent = open ? (toggle.dataset.close || 'Close') : (toggle.dataset.menu || 'Menu');
    });
  }
  const onScroll = () => header && header.classList.toggle('is-compact', window.scrollY > 24);
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  // expandable "Read this first" cards
  document.querySelectorAll('.quote-card').forEach(card => {
    const btn = card.querySelector('.quote-toggle');
    const cta = card.querySelector('.quote-cta');
    btn.addEventListener('click', () => {
      const open = card.classList.toggle('is-open');
      btn.setAttribute('aria-expanded', open);
      if (cta) cta.textContent = open ? (cta.dataset.close || 'Close it ↑') : (cta.dataset.open || 'Open to read it →');
    });
  });

  // award filter tabs
  const filters = document.querySelectorAll('.filters button');
  filters.forEach(b => b.addEventListener('click', () => {
    filters.forEach(x => x.setAttribute('aria-pressed', x === b));
    const f = b.dataset.f;
    document.querySelectorAll('.award').forEach(a => {
      a.hidden = !(f === 'all' || a.dataset.k === f);
    });
  }));

  // contact glow + chip follow the pointer
  const contact = document.querySelector('.contact-section');
  if (contact && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
    contact.addEventListener('pointermove', e => {
      const r = contact.getBoundingClientRect();
      contact.style.setProperty('--mx', ((e.clientX - r.left) / r.width - .5).toFixed(3));
      contact.style.setProperty('--my', ((e.clientY - r.top) / r.height - .5).toFixed(3));
    });
    contact.addEventListener('pointerleave', () => {
      contact.style.setProperty('--mx', 0); contact.style.setProperty('--my', 0);
    });
  }

  // The one moment: the dallah pours as the coffee section scrolls into view.
  const gahwa = document.querySelector('.gahwa');
  if (gahwa && window.gsap && window.ScrollTrigger) {
    gsap.registerPlugin(ScrollTrigger);
    const mm = gsap.matchMedia();
    mm.add('(prefers-reduced-motion: no-preference)', () => {
      document.documentElement.classList.add('gs');
      const q = s => gahwa.querySelectorAll(s);
      const tl = gsap.timeline({
        defaults: { ease: 'power2.inOut' },
        scrollTrigger: { trigger: gahwa, start: 'top 88%', end: 'bottom 55%', scrub: 0.8 }
      });
      tl.to(q('.dallah-move'), { y: -34, rotation: 2, svgOrigin: '300 390', duration: 0.12 })
        .to(q('.dallah-shadow'), { scale: 0.78, opacity: 0.16, transformOrigin: '50% 50%', duration: 0.12 }, '<')
        .to(q('.dallah-move'), { y: -30, rotation: -26, svgOrigin: '300 390', duration: 0.16 })
        .fromTo(q('.stream'), { scaleY: 0, opacity: 1, transformOrigin: '50% 0%' }, { scaleY: 1, opacity: 1, duration: 0.08, ease: 'none' })
        .fromTo(q('.coffee'), { scale: 0.15, opacity: 0, transformOrigin: '50% 50%' }, { scale: 1, opacity: 1, duration: 0.3, ease: 'power1.out' })
        .to(q('.stream'), { scaleY: 0, opacity: 0, transformOrigin: '50% 100%', duration: 0.06, ease: 'power1.in' })
        .to(q('.dallah-move'), { y: 0, rotation: 0, svgOrigin: '300 390', duration: 0.18, ease: 'expo.out' })
        .to(q('.dallah-shadow'), { scale: 1, opacity: 0.3, duration: 0.18 }, '<');
      return () => document.documentElement.classList.remove('gs');
    });
  }

  // Dubai map, same sequence as Suzan's: the outline draws, the land fills, the city shows,
  // the pin drops with a bounce, the rings pulse, then the photo swings in. Replays on each visit.
  const dxb = document.querySelector('.dxb');
  if (dxb && window.gsap && window.ScrollTrigger) {
    gsap.registerPlugin(ScrollTrigger);
    gsap.matchMedia().add('(prefers-reduced-motion: no-preference)', () => {
      document.documentElement.classList.add('gs');
      const q = s => dxb.querySelectorAll(s);
      const tl = gsap.timeline({ paused: true });
      tl.fromTo(q('.dxb-outline'), { strokeDasharray: 1, strokeDashoffset: 1 }, { strokeDashoffset: 0, duration: 1.5, ease: 'power1.inOut' })
        .fromTo(q('.dxb-land, .dxb-shadow'), { opacity: 0 }, { opacity: 1, duration: 0.8, ease: 'power1.out' }, 1.2)
        .fromTo(q('.dxb-cities g'), { opacity: 0 }, { opacity: 1, duration: 0.8 }, 1.3)
        .fromTo(q('.dxb-flag'), { y: -90, opacity: 0 }, { y: 0, opacity: 1, duration: 0.7, ease: 'power3.in' }, 1.35)
        .fromTo(q('.dxb-pin'), { y: -60, opacity: 0 }, { y: 0, opacity: 1, duration: 0.9, ease: 'back.out(3)' }, 1.5)
        .add(() => dxb.classList.add('dxb-live'), 2)
        .fromTo(q('.dxb-arq-mark'), { scale: 0, opacity: 0, transformOrigin: '50% 50%' }, { scale: 1, opacity: 1, duration: 0.5, ease: 'back.out(3)' }, 1.6)
        .fromTo(q('.dxb-photo'), { rotation: 18, scale: 0.3, opacity: 0 }, { rotation: (i, el) => el.classList.contains('dxb-arq') ? -4 : 5, scale: 1, opacity: 1, duration: 1, stagger: 0.35, ease: 'back.out(2.2)' }, 1.9);
      const st = ScrollTrigger.create({
        trigger: dxb, start: 'top 85%',
        onEnter: () => tl.restart(),
        onLeaveBack: () => { tl.pause(0); dxb.classList.remove('dxb-live'); }
      });
      return () => { st.kill(); tl.kill(); };
    });
  }
  // Lantern quote: the lantern walks along the words as you scroll and lights them;
  // at the end its light opens up over the whole sentence. On desktop it also follows the pointer.
  const ls = document.querySelector('.lantern-sec');
  if (ls && window.gsap && window.ScrollTrigger) {
    gsap.registerPlugin(ScrollTrigger);
    gsap.matchMedia().add('(prefers-reduced-motion: no-preference)', () => {
      const text = ls.querySelector('.lq-text');
      const lamp = ls.querySelector('.lantern');
      const rtl = document.documentElement.dir === 'rtl';
      let progress = 0, pointer = null;
      const narrow = matchMedia('(max-width: 760px)');
      ls.classList.add('lantern-on');
      const place = () => {
        const s = ls.getBoundingClientRect(), r0 = text.getBoundingClientRect();
        const vb = ls.querySelector('.lq-verse'), vr = vb ? vb.getBoundingClientRect() : null;
        const r = vr ? { left: Math.min(vr.left, r0.left), top: vr.top, width: Math.max(vr.right, r0.right) - Math.min(vr.left, r0.left), height: r0.bottom - vr.top } : r0;
        let x, y, rad;
        if (pointer) { x = pointer.x - s.left; y = pointer.y - s.top; rad = 150; }
        else if (narrow.matches) {
          // phones: walk line by line, the verse first (right to left), then the quote
          const lines = [];
          [vb, text].forEach(el => { if (!el) return;
            const er = document.createRange(); er.selectNodeContents(el);
            const dirR = el === vb || rtl;
            [...er.getClientRects()].forEach(q => { if (q.width < 4) return;
              const L = lines.find(l => l.el === el && Math.abs(l.cy - (q.top + q.height / 2)) < q.height * .5);
              if (L) { L.l = Math.min(L.l, q.left); L.r = Math.max(L.r, q.right); }
              else lines.push({ el, l: q.left, r: q.right, cy: q.top + q.height / 2, rtl: dirR }); }); });
          const p = Math.min(progress / 0.85, 1) * lines.length;
          const i = Math.min(Math.floor(p), lines.length - 1), f = p - i, L = lines[i];
          if (L) { const t = L.rtl ? 1 - f : f;
            x = L.l - s.left + (L.r - L.l) * t; y = L.cy - s.top - 20; }
          else { x = s.width / 2; y = s.height / 2; }
          rad = progress < 0.85 ? 120 : 120 + (progress - 0.85) / 0.15 * 1400;
        }
        else {
          const p = Math.min(progress / 0.82, 1);
          const t = rtl ? 1 - p : p;
          x = r.left - s.left - 30 + (r.width + 60) * t;
          y = r.top - s.top + r.height * (0.2 + 0.6 * p) + Math.sin(p * Math.PI * 3) * 14;
          rad = progress < 0.82 ? 150 : 150 + (progress - 0.82) / 0.18 * 1400;
        }
        x = Math.max(44, Math.min(s.width - 44, x));
        lamp.style.transform = `translate(${x}px, ${y}px) rotate(${Math.sin(progress * 12) * 4}deg)`;
        [text, vb].forEach(el => { if (!el) return; const q = el.getBoundingClientRect();
          el.style.setProperty('--lx', (x - (q.left - s.left)) + 'px');
          el.style.setProperty('--ly', (y - (q.top - s.top) + 30) + 'px');
          el.style.setProperty('--lr', rad + 'px'); });
      };
      const st = ScrollTrigger.create({ trigger: ls, start: narrow.matches ? 'top 55%' : 'top 75%', end: narrow.matches ? 'bottom 75%' : 'center 38%', scrub: true,
        onUpdate: self => { progress = self.progress; place(); }, onRefresh: place });
      const fine = matchMedia('(pointer: fine)').matches;
      const move = e => { pointer = { x: e.clientX, y: e.clientY }; place(); };
      const leave = () => { pointer = null; place(); };
      if (fine) { ls.addEventListener('pointermove', move); ls.addEventListener('pointerleave', leave); }
      place();
      return () => { st.kill(); ls.classList.remove('lantern-on'); ls.removeEventListener('pointermove', move); ls.removeEventListener('pointerleave', leave); };
    });
  }
  // Zayed on sincere work: words rise into place with the scroll, and the falcon circles the words.
  const ds = document.querySelector('.dune-sec');
  if (ds && window.gsap && window.ScrollTrigger) {
    gsap.registerPlugin(ScrollTrigger);
    gsap.matchMedia().add('(prefers-reduced-motion: no-preference)', () => {
      document.documentElement.classList.add('gs');
      const rtl = document.documentElement.dir === 'rtl';
      const words = ds.querySelectorAll('.dq-hadith .w, .dq-text .w');
      const quote = ds.querySelector('.dq');
      const bird = ds.querySelector('.dune-falcon');
      const near = bird.querySelector('.f-wing-near'), far = bird.querySelector('.f-wing-far');
      // wing beats: three flaps, then a glide, on a loop
      const flap = gsap.timeline({ repeat: -1, repeatDelay: 1.1 });
      for (let i = 0; i < 3; i++) {
        flap.to(near, { scaleY: -0.55, svgOrigin: '114 60', duration: 0.17, ease: 'sine.in' })
            .to(far, { scaleY: -0.45, svgOrigin: '108 62', duration: 0.17, ease: 'sine.in' }, '<0.03')
            .to(near, { scaleY: 1, svgOrigin: '114 60', duration: 0.21, ease: 'sine.out' })
            .to(far, { scaleY: 1, svgOrigin: '108 62', duration: 0.21, ease: 'sine.out' }, '<0.03');
      }
      // flight path: an ellipse around the quote, one and a quarter laps over the scroll
      const state = { p: 0 };
      let prevX = null;
      const fly = () => {
        const s = ds.getBoundingClientRect(), r = quote.getBoundingClientRect();
        const cx = r.left - s.left + r.width / 2, cy = r.top - s.top + r.height / 2;
        const rx = Math.min(r.width / 2 + 70, s.width / 2 - 30), ry = Math.min(r.height / 2 + 55, cy - 35);
        const dir = rtl ? -1 : 1;
        const a = Math.PI + dir * state.p * Math.PI * 2.5;
        const x = cx + rx * Math.cos(a), y = cy + ry * Math.sin(a);
        const dx = -Math.sin(a) * dir, dy = Math.cos(a) * dir;           // direction of travel
        const face = dx >= 0 ? 1 : -1;
        const tilt = Math.max(-28, Math.min(28, Math.atan2(dy * ry, Math.abs(dx) * rx) * 57.3)) * face;
        path = { x, y, face, tilt };
        if (!cur) { cur = { x, y, face, tilt }; draw(); }
      };
      // On desktop the falcon flies after the mouse inside the scene, then returns to its circle when the mouse leaves.
      let path = null, cur = null, ptr = null;
      const draw = () => { bird.style.transform = `translate(${cur.x}px, ${cur.y}px) scaleX(${cur.face}) rotate(${cur.tilt}deg)`; };
      const tick = () => {
        if (!path || !cur) return;
        const tx = ptr ? ptr.x : path.x, ty = ptr ? ptr.y : path.y;
        const vx = (tx - cur.x) * (ptr ? 0.07 : 0.18), vy = (ty - cur.y) * (ptr ? 0.07 : 0.18);
        cur.x += vx; cur.y += vy;
        if (ptr) {
          if (Math.abs(vx) > 0.4) cur.face = vx > 0 ? 1 : -1;
          const want = Math.max(-28, Math.min(28, Math.atan2(vy, Math.abs(vx) + 0.001) * 57.3)) * cur.face;
          cur.tilt += (want - cur.tilt) * 0.15;
        } else { cur.face = path.face; cur.tilt += (path.tilt - cur.tilt) * 0.25; }
        draw();
      };
      gsap.ticker.add(tick);
      const fine = matchMedia('(pointer: fine)').matches;
      const pmove = ev => { const s = ds.getBoundingClientRect(); ptr = { x: ev.clientX - s.left - 40, y: ev.clientY - s.top - 30 }; };
      const pleave = () => { ptr = null; };
      if (fine) { ds.addEventListener('pointermove', pmove); ds.addEventListener('pointerleave', pleave); }
      const tl = gsap.timeline({ scrollTrigger: { trigger: ds, start: 'top 85%', end: 'bottom 30%', scrub: 0.8, onRefresh: fly } });
      tl.fromTo(words, { opacity: 0.1, y: '0.45em' }, { opacity: 1, y: 0, stagger: 0.035, ease: 'power2.out', duration: 0.35 }, 0)
        .fromTo(ds.querySelector('.falcon-card'), { y: 30, opacity: 0 }, { y: 0, opacity: 1, duration: 0.5, ease: 'power2.out' }, 0)
        .fromTo(state, { p: 0 }, { p: 1, ease: 'none', duration: Math.max(1.6, words.length * 0.06 + 0.6), onUpdate: fly }, 0);
      fly();
      return () => { flap.kill(); gsap.ticker.remove(tick); ds.removeEventListener('pointermove', pmove); ds.removeEventListener('pointerleave', pleave); tl.scrollTrigger && tl.scrollTrigger.kill(); tl.kill(); document.documentElement.classList.remove('gs'); };
    });
  }
  // Page transitions fallback: browsers with cross-page view transitions use the CSS above.
  if (!('PageRevealEvent' in window) && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
    const wipe = document.createElement('div');
    wipe.className = 'page-wipe';
    document.body.appendChild(wipe);
    let came = false;
    try { came = sessionStorage.getItem('wipe') === '1'; sessionStorage.removeItem('wipe'); } catch (e) {}
    if (came) {
      wipe.classList.add('is-cover');
      requestAnimationFrame(() => requestAnimationFrame(() => { wipe.classList.remove('is-cover'); wipe.classList.add('is-out'); }));
    }
    document.addEventListener('click', e => {
      const a = e.target.closest('a[href]');
      if (!a || e.defaultPrevented || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
      if (a.target === '_blank' || a.hasAttribute('download')) return;
      const url = new URL(a.href, location.href);
      if (url.origin !== location.origin || /\.(pdf|jpg|png|zip)$/i.test(url.pathname)) return;
      if (url.pathname === location.pathname && url.hash) return;
      e.preventDefault();
      try { sessionStorage.setItem('wipe', '1'); } catch (err) {}
      wipe.classList.remove('is-out');
      wipe.classList.add('is-in');
      setTimeout(() => { location.href = url.href; }, 380);
    });
    window.addEventListener('pageshow', ev => { if (ev.persisted) { wipe.className = 'page-wipe'; } });
  }
  // Motion pass: group entrances, counters, hero words, polaroids, card tilt, reading progress.
  if (window.gsap && window.ScrollTrigger) {
    gsap.registerPlugin(ScrollTrigger);
    gsap.matchMedia().add('(prefers-reduced-motion: no-preference)', () => {
      const easeOut = 'power3.out';

      // 2. one staggered entrance per group, the first time it scrolls into view
      const groups = ['.project-grid', '.campus-stats', '.stats-section', '.life-grid', '.train-grid', '.award-grid', '.tab-grid', '.principles', '.stack-list', '.degree-grid', '.contact-actions'];
      groups.forEach(sel => document.querySelectorAll(sel).forEach(g => {
        const items = [...g.children].filter(el => !el.hidden);
        if (!items.length) return;
        gsap.fromTo(items, { opacity: 0, y: 14, scale: 0.97 }, {
          opacity: 1, y: 0, scale: 1, duration: 0.5, ease: easeOut, clearProps: 'transform,opacity',
          stagger: i => i * 0.06 + (i % 2) * 0.015,
          scrollTrigger: { trigger: g, start: 'top 88%', once: true }
        });
      }));

      // 3. numbers count up once
      document.querySelectorAll('.stat-card strong, .campus-stat strong').forEach(el => {
        const m = el.textContent.match(/(\d+(?:[.,]\d+)?)/);
        if (!m) return;
        const target = parseFloat(m[1].replace(',', '.'));
        if (target < 2) return;
        const dec = (m[1].split(/[.,]/)[1] || '').length;
        const before = el.textContent.slice(0, m.index), after = el.textContent.slice(m.index + m[1].length);
        const label = el.textContent;
        el.setAttribute('aria-label', label);
        const o = { n: 0 };
        gsap.to(o, { n: target, duration: 1.1, ease: 'power2.out',
          scrollTrigger: { trigger: el, start: 'top 90%', once: true },
          onUpdate: () => { el.textContent = before + o.n.toFixed(dec) + after; },
          onComplete: () => { el.textContent = label; } });
      });

      // 4. hero headline: words rise one after another on load
      const h1 = document.querySelector('.hero-copy h1');
      if (h1 && !h1.dataset.split) {
        h1.dataset.split = '1';
        h1.setAttribute('aria-label', h1.textContent);
        h1.innerHTML = h1.textContent.split(/\s+/).map(w => `<span class="hw" aria-hidden="true" style="display:inline-block">${w.replace(/&/g,'&amp;').replace(/</g,'&lt;')}</span>`).join(' ');
        gsap.fromTo(h1.querySelectorAll('.hw'), { opacity: 0, y: '0.6em', rotate: 2 },
          { opacity: 1, y: 0, rotate: 0, duration: 0.7, ease: easeOut, stagger: 0.05, delay: 0.1 });
      }

      // 6. photo frames drop in like polaroids
      document.querySelectorAll('.timeline-photo, .feature-photos > *, .campus-photos > *, .zayed-card:not(.falcon-card), .character-section .media-slot').forEach((el, i) => {
        const r = (i % 2 ? 1 : -1) * 9;
        gsap.from(el, { y: -40, rotation: r, opacity: 0, duration: 0.8, ease: 'back.out(1.6)', clearProps: 'transform,opacity',
          scrollTrigger: { trigger: el, start: 'top 90%', once: true } });
      });

      // 7. project cards lean toward the pointer (mouse only)
      if (matchMedia('(hover: hover) and (pointer: fine)').matches) {
        document.querySelectorAll('.project-card').forEach(card => {
          card.addEventListener('pointermove', e => {
            const r = card.getBoundingClientRect();
            card.style.setProperty('--rx', (((e.clientX - r.left) / r.width - .5) * 7).toFixed(2) + 'deg');
            card.style.setProperty('--ry', (-((e.clientY - r.top) / r.height - .5) * 7).toFixed(2) + 'deg');
          });
          card.addEventListener('pointerleave', () => { card.style.setProperty('--rx', '0deg'); card.style.setProperty('--ry', '0deg'); });
        });
      }

      // 8. reading progress on pages taller than three screens
      let bar = null, st = null;
      if (document.documentElement.scrollHeight > innerHeight * 3) {
        bar = document.createElement('div'); bar.className = 'read-progress'; bar.setAttribute('aria-hidden', 'true');
        document.body.appendChild(bar);
        st = ScrollTrigger.create({ start: 0, end: 'max', onUpdate: s => { bar.style.transform = `scaleX(${s.progress})`; } });
      }
      return () => { if (st) st.kill(); if (bar) bar.remove(); };
    });
  }
})();


// Morph between sections: the page colour and two soft shapes melt from one section's tint to the next,
// while each section eases in (scale + blur) as it arrives.
(() => {
  if (!window.gsap || !window.ScrollTrigger) return;
  const secs = [...document.querySelectorAll('main > section')];
  if (secs.length < 2) return;
  gsap.registerPlugin(ScrollTrigger);
  const tints = [
    ['#f7f1e6', 'rgba(242,181,68,.30)', 'rgba(10,126,164,.14)'],   // sand + sun
    ['#f3ebdc', 'rgba(242,181,68,.22)', 'rgba(181,84,43,.12)'],    // dune
    ['#edf2ef', 'rgba(110,150,110,.20)', 'rgba(10,126,164,.14)'],  // palm
    ['#eaf1f5', 'rgba(10,126,164,.20)', 'rgba(242,181,68,.18)'],   // Gulf sea
    ['#f6e9dd', 'rgba(181,84,43,.16)', 'rgba(242,181,68,.24)'],    // sunset
  ];
  const root = document.documentElement;
  root.classList.add('morph-on');
  const bg = document.createElement('div');
  bg.className = 'morph-bg';
  bg.innerHTML = '<span class="mb mb1"></span><span class="mb mb2"></span>';
  document.body.prepend(bg);
  const [b1, b2] = bg.querySelectorAll('.mb');
  const paint = i => {
    const t = tints[i % tints.length];
    gsap.to(bg, { backgroundColor: t[0], duration: 1.1, ease: 'power2.out', overwrite: 'auto' });
    gsap.to(b1, { backgroundColor: t[1], xPercent: i % 2 ? -18 : 8, yPercent: (i % 3) * 12, duration: 1.6, ease: 'power3.out', overwrite: 'auto' });
    gsap.to(b2, { backgroundColor: t[2], xPercent: i % 2 ? 10 : -14, yPercent: -(i % 3) * 10, duration: 1.6, ease: 'power3.out', overwrite: 'auto' });
  };
  gsap.set(bg, { backgroundColor: tints[0][0] });
  paint(0);
  secs.forEach((s, i) => ScrollTrigger.create({
    trigger: s, start: 'top 55%', end: 'bottom 55%',
    onToggle: self => { if (self.isActive) paint(i); }
  }));
  gsap.matchMedia().add('(prefers-reduced-motion: no-preference)', () => {
    secs.slice(1).forEach(s => {
      gsap.fromTo(s, { scale: 0.94, y: 70, opacity: 0.35, filter: 'blur(6px)', borderRadius: '48px' },
        { scale: 1, y: 0, opacity: 1, filter: 'blur(0px)', borderRadius: '0px', ease: 'none',
          scrollTrigger: { trigger: s, start: 'top 98%', end: 'top 55%', scrub: 0.6 },
          onComplete: () => gsap.set(s, { clearProps: 'filter' }) });
    });
  });
})();

/* pop-out viewer for mode photos */
document.addEventListener('click',function(ev){
  var ph=ev.target.closest&&ev.target.closest('.mode-photo, .tp-zoom');
  var pop=document.querySelector('.photo-pop');
  if(pop){pop.remove();return;}
  if(!ph)return;
  var img=ph.querySelector('img'),tag=ph.querySelector('.mode-tag');
  if(ph.dataset.cap){tag={textContent:ph.dataset.cap};}
  var d=document.createElement('div');d.className='photo-pop';
  d.innerHTML='<figure><img alt=""><figcaption></figcaption></figure>';
  d.querySelector('img').src=img.src;d.querySelector('img').alt=img.alt;
  d.querySelector('figcaption').textContent=tag?tag.textContent:img.alt;
  document.body.appendChild(d);
});
document.addEventListener('keydown',function(ev){if(ev.key==='Escape'){var p=document.querySelector('.photo-pop');if(p)p.remove();}});

/* videos: play on their own (muted, as browsers require); one tap turns the sound on */
(function(){
  var ar=document.documentElement.lang==='ar';
  document.querySelectorAll('video').forEach(function(v){
    var w=v.parentElement; if(!w)return; w.classList.add('vid-wrap');
    var b=document.createElement('button'); b.type='button'; b.className='snd-btn';
    var on=ar?'🔊 شغّل الصوت':'🔊 Sound on', off=ar?'🔇 اكتم':'🔇 Mute';
    b.textContent=on;
    b.addEventListener('click',function(ev){ev.stopPropagation();
      if(v.muted){document.querySelectorAll('video').forEach(function(o){if(o!==v){o.muted=true;}});
        document.querySelectorAll('.snd-btn').forEach(function(x){x.textContent=on;});
        v.muted=false;v.volume=1;v.currentTime=0;v.play();b.textContent=off;}
      else{v.muted=true;b.textContent=on;}});
    v.addEventListener('volumechange',function(){b.textContent=v.muted?on:off;});
    w.appendChild(b);
  });
})();

/* school cards: open full story in a popup */
(function(){
  function open(col){
    var img=col.querySelector('.sc-fig img, .org-thumb img'),full=col.querySelector('.sc-full');
    var d=document.createElement('div');d.className='sc-pop';d.setAttribute('role','dialog');d.setAttribute('aria-modal','true');
    d.innerHTML='<div class="sc-pop-card"><button class="sc-pop-x" type="button" aria-label="Close">×</button><div class="sc-pop-img"></div><div class="sc-pop-text"></div></div>';
    var im=document.createElement('img');im.src=img.src;im.alt=img.alt;d.querySelector('.sc-pop-img').appendChild(im);
    d.querySelector('.sc-pop-text').innerHTML=full.innerHTML;
    function close(){d.remove();document.removeEventListener('keydown',esc);}
    function esc(e){if(e.key==='Escape')close();}
    d.addEventListener('click',function(e){if(e.target===d||e.target.classList.contains('sc-pop-x'))close();});
    document.addEventListener('keydown',esc);
    document.body.appendChild(d);d.querySelector('.sc-pop-x').focus();
  }
  document.querySelectorAll('.sc-col, .org-item').forEach(function(c){
    c.addEventListener('click',function(){open(c);});
    c.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();open(c);}});
  });
})();

/* Experience "More": pull-out chain pop-up */
(function(){
  document.querySelectorAll('.timeline-item .drop-btn, .drop-host .drop-btn').forEach(function(btn){
    btn.addEventListener('click',function(){
      var item=btn.closest('.timeline-item, .drop-host'),tpl=item.querySelector('.drop-tpl');
      var ar=document.documentElement.dir==='rtl';
      var pop=document.createElement('div');pop.className='chain-pop';pop.setAttribute('role','dialog');pop.setAttribute('aria-modal','true');
      var head=item.querySelector(':scope > div');
      pop.innerHTML='<div class="chain"><div class="chain-sleeve"><button class="chain-x" type="button" aria-label="'+(ar?'إغلاق':'Close')+'">×</button>'+head.innerHTML+'</div></div>';
      var sleeve=pop.querySelector('.chain-sleeve');
      var frag=tpl.content.cloneNode(true);
      var frames=frag.querySelector('.chain-frames');
      sleeve.appendChild(frag.querySelector('.chain-text'));
      if(frames.children.length){var tab=document.createElement('span');tab.className='chain-tab';tab.textContent=ar?'اسحب ↓':'Pull ↓';sleeve.appendChild(tab);}
      var n=frames.children.length;
      [].forEach.call(frames.children,function(f,i){f.style.setProperty('--i',i);f.style.setProperty('--n',n);});
      pop.querySelector('.chain').appendChild(frames);
      document.body.appendChild(pop);document.body.classList.add('chain-lock');
      requestAnimationFrame(function(){requestAnimationFrame(function(){pop.classList.add('on');});});
      pop.querySelector('.chain-x').focus({preventScroll:true});
      function close(){
        pop.classList.add('off');pop.classList.remove('on');
        document.removeEventListener('keydown',esc);
        setTimeout(function(){pop.remove();document.body.classList.remove('chain-lock');btn.focus({preventScroll:true});},Math.min(900,350+n*70));
      }
      function esc(e){if(e.key==='Escape')close();}
      pop.addEventListener('click',function(e){if(e.target===pop||e.target.classList.contains('chain-x')||e.target.classList.contains('chain'))close();});
      document.addEventListener('keydown',esc);
    });
  });
})();

// About: the letter to employers opens from its envelope, then its lines appear one after another.
(() => {
  const sec = document.querySelector('.hire-sec');
  if (!sec) return;
  document.documentElement.classList.add('js-env');
  const open = () => sec.classList.add('open');
  sec.querySelector('.env').addEventListener('click', open);
  if ('IntersectionObserver' in window) {
    const io = new IntersectionObserver(es => { if (es.some(x => x.isIntersecting)) { setTimeout(open, 700); io.disconnect(); } }, { threshold: 0.6 });
    io.observe(sec.querySelector('.env'));
  } else open();
})();

/* How I manage the Cards: deal the cards in, light up the matching circle */
(function(){
  var sec=document.querySelector('.manage-section'); if(!sec) return;
  var cards=sec.querySelectorAll('.mc'), circles=sec.querySelectorAll('.vc');
  if('IntersectionObserver' in window && !matchMedia('(prefers-reduced-motion: reduce)').matches){
    sec.classList.add('js-mc');
    var io=new IntersectionObserver(function(en){en.forEach(function(x){if(x.isIntersecting){cards.forEach(function(c){c.classList.add('in')});io.disconnect();}})},{threshold:.25});
    io.observe(sec.querySelector('.mc-deck'));
  }
  function on(k){
    sec.classList.add('focus'); sec.classList.toggle('focus-s',k==='s');
    circles.forEach(function(c){c.classList.toggle('on',k==='s'||c.getAttribute('data-c')===k)});
  }
  function off(){sec.classList.remove('focus','focus-s');circles.forEach(function(c){c.classList.remove('on')})}
  cards.forEach(function(c){var k=c.getAttribute('data-c');
    c.addEventListener('mouseenter',function(){on(k)});c.addEventListener('mouseleave',off);
    c.addEventListener('focus',function(){on(k)});c.addEventListener('blur',off);
    c.addEventListener('click',function(){on(k)});});
})();

/* "Resume" opens the short letter to employers first, then the CV */
(function(){
  var m=document.querySelector('.hr-modal'); if(!m)return;
  function close(){m.hidden=true;document.body.classList.remove('hr-open');}
  document.addEventListener('click',function(ev){
    var a=ev.target.closest&&ev.target.closest('a[href^="/assets/Ammar_Rakha_CV.pdf"]');
    if(a&&!a.closest('.hr-modal')){ev.preventDefault();m.hidden=false;document.body.classList.add('hr-open');m.scrollTop=0;m.querySelector('.hr-close').focus();return;}
    if(ev.target===m||(ev.target.closest&&ev.target.closest('.hr-close')))close();
  });
  document.addEventListener('keydown',function(ev){if(ev.key==='Escape'&&!m.hidden)close();});
})();

/* mascot guide (EN + AR) */
(function(){
  var M=document.getElementById('mascot');if(!M)return;
  var AR=document.documentElement.lang==='ar',L=function(en,ar){return AR?ar:en};
  var bub=document.getElementById('m-bub'),face=document.getElementById('m-face'),txt=document.getElementById('m-txt'),body=document.getElementById('m-body'),open=document.getElementById('m-open');
  var on=true,t=0,KEY='mascotHidden';
  try{if(sessionStorage.getItem(KEY))on=false}catch(e){}
  /* speech is typed out letter by letter; screen readers get the whole line at once from a hidden live span */
  var sr=document.createElement('span'),ty=0;sr.style.cssText='position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap';
  M.removeAttribute('aria-live');sr.setAttribute('aria-live','polite');txt.setAttribute('aria-hidden','true');bub.appendChild(sr);
  function say(s,f,ms){if(!on)return;face.src='/assets/mascot/m_'+(f||'neutral')+'.png';sr.textContent=s;bub.classList.add('show');clearInterval(ty);clearTimeout(t);
    var n=0,step=AR?2:1;if(reduce){txt.textContent=s}else{txt.textContent='';ty=setInterval(function(){n+=step;txt.textContent=s.slice(0,n);if(n>=s.length)clearInterval(ty)},28)}
    t=setTimeout(function(){bub.classList.remove('show')},(ms||4200)+(reduce?0:s.length*28))}
  function hop(){body.classList.remove('hop');void body.offsetWidth;body.classList.add('hop')}
  var path=location.pathname.replace(/^\/ar(?=\/)/,'');
  var lines=AR?{about:["هذي الوظيفة اللي تمشّي أموري.","neutral"],modes:["اختار المود، أنا أتنقّل بين الثلاثة.","side"],projects:["مشاريع جانبية وكبرت. افتح واحد!","laugh"],work:["كل محطة علّمتني صنعة.","think"],cards:["كل شغلة تمرّ على هالثلاث دواير.","think"],contact:["القهوة عليّ. احجز لك موعد!","laugh"],"turning-point":["هذي اللي غيّرت خطتي.","think"],degrees:["بكالوريوس وبعدين ماجستير. الحرّ دبل.","laugh"],campus:["حياة الجامعة كانت نص تعليمي.","side"],"abu-dhabi":["أبوظبي، وين تنبني الثقة.","neutral"],internships:["صيف ٢٠٢٣ كان مزحوم.","laugh"],circuit:["انزل وشوف الإشارة تنوّر مسيرتي.","laugh"]}
    :{about:["That's how I pay the bills.","neutral"],modes:["Pick a mode. I switch between all three.","side"],projects:["Side projects that grew up. Open one!","laugh"],work:["Every stop taught me a craft.","think"],cards:["Every task goes through these three circles.","think"],contact:["Coffee's on me. Book a slot!","laugh"],"turning-point":["This one changed my plan.","think"],degrees:["B.Eng, then M.Sc. Twice the heat.","laugh"],campus:["Campus life was half my education.","side"],"abu-dhabi":["Abu Dhabi, where trust is built.","neutral"],internships:["Summer 2023 was busy.","laugh"],circuit:["Scroll and watch the signal light up my career.","laugh"]};
  /* a second line for each section, said when you come back to it */
  var again=AR?{about:["الصبح محاضر، والليل رائد أعمال.","side"],modes:["دوس على أي مود وشوف الفرق.","laugh"],projects:["كل مشروع وراه قصة. اختار وحدة.","think"],work:["من الهندسة للبزنس، خطوة خطوة.","neutral"],cards:["ليش؟ وشلون؟ سؤالين يغيّرون كل شي.","think"],contact:["لا تستحي، أرد على الكل.","laugh"],"turning-point":["لولا هاللحظة ما كنت هني.","think"],degrees:["الماجستير لين الحين شغّال.","neutral"],campus:["أحلى ربع كانوا هني.","laugh"],"abu-dhabi":["هني تعلّمت أشتغل وياك مب عندك.","side"],internships:["كل تدريب كان درس جديد.","neutral"],circuit:["كل شريحة محطة شحنتني طاقة.","think"]}
    :{about:["Lecturer by day, entrepreneur by night.","side"],modes:["Tap any mode and see the switch.","laugh"],projects:["Every build has a story. Pick one.","think"],work:["From engineering to business, step by step.","neutral"],cards:["Why and how. Two questions that change everything.","think"],contact:["Don't be shy, I answer everyone.","laugh"],"turning-point":["Without this moment I wouldn't be here.","think"],degrees:["The M.Sc. is still running.","neutral"],campus:["Best crew I ever had.","laugh"],"abu-dhabi":["Here I learned to work with people, not for them.","side"],internships:["Every internship taught me something new.","neutral"],circuit:["Every chip is a stop that charged me up.","think"]};
  var hello=path.indexOf('/experience')===0?[L("Welcome to my work journey!","حيّاك في رحلة شغلي!"),"laugh"]:path.indexOf('/education')===0?[L("Here's where I studied.","هني درست."),"neutral"]:path.indexOf('/projects')===0?[L("This is one of my favourite builds.","هذا من أحب المشاريع لقلبي."),"laugh"]:[L("Hi, I'm Ammar! Scroll, I'll show you around.","هلا! أنا عمّار. انزل تحت وأنا أفرّجك."),"laugh"];
  /* home page: Ammar steps out of the hero photo on scroll and walks back into it at the top */
  var photo=document.querySelector('.hero-photo'),card=photo&&photo.closest('.hero-card');
  /* reduced motion is tiered, not a kill switch: flights and screen-wide walks become short fades */
  var RQ=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)'),reduce=!!(RQ&&RQ.matches);
  if(RQ&&RQ.addEventListener)RQ.addEventListener('change',function(e){reduce=e.matches});
  var out=!photo,busy=false,side='right',lastY=window.scrollY,ws=0,tk=0,ASP=541/420;
  if(photo)hello=[L("Ta-da! I just stepped out of my photo. Let me walk you through.","تادا! طلعت من صورتي. تعال أفرّجك على الموقع."),"laugh"];
  function cw(){return document.documentElement.clientWidth}
  function setMx(){M.classList.toggle('left',side==='left');M.style.setProperty('--mx',side==='left'?(-(cw()-M.offsetWidth-20))+'px':'0px')}
  function snap(fn){if(reduce){fn();return}M.classList.add('notr');fn();void M.offsetWidth;M.classList.remove('notr')}
  function dockR(){var w=M.offsetWidth,h=w*ASP;return{x:side==='left'?10:cw()-10-w,y:innerHeight-h,w:w}}
  function photoR(){var r=photo.getBoundingClientRect(),w=r.width*.86,h=w*ASP;if(h>r.height*.97){h=r.height*.97;w=h/ASP}return{x:r.left+(r.width-w)/2,y:r.bottom-h-3,w:w}}
  /* the photo-to-corner flight: one GSAP timeline, transform + opacity only, played forward to step out and reversed to step back in */
  function fly(a,b,back,done){
    if(reduce||!window.gsap){done();return}
    var im=new Image();im.src='/assets/mascot/m_body.png';im.alt='';im.className='m-fly';im.style.width=a.w+'px';document.body.appendChild(im);
    var tl,end=false,fin=function(){if(end)return;end=true;tl.kill();im.remove();done()};
    var s=b.w/a.w,peak=Math.min(a.y,b.y)-140;
    tl=gsap.timeline({paused:true,onComplete:back?null:fin,onReverseComplete:back?fin:null});
    tl.set(im,{x:a.x,y:a.y,scale:1,rotation:0,autoAlpha:0,transformOrigin:'0 0'})
      .to(im,{y:a.y-16,scale:1.05,autoAlpha:1,duration:.35,ease:'back.out(1.7)'})
      .addLabel('go')
      .to(im,{x:b.x,scale:s,duration:1.1,ease:'power2.inOut'},'go')
      .to(im,{y:peak,duration:.5,ease:'power2.out'},'go')
      .to(im,{y:b.y,duration:.6,ease:'power2.in'},'go+=0.5')
      .to(im,{rotation:b.x>a.x?4:-4,duration:.55,ease:'sine.inOut',yoyo:true,repeat:1},'go');
    M._tl=tl;
    if(back)tl.progress(1).reverse();else tl.play();
    setTimeout(fin,(tl.duration()+.4)*1000);
  }
  function emerge(stay){
    if(busy||out||!on)return;busy=true;side='right';setMx();
    card.classList.add('m-out');
    fly(photoR(),dockR(),false,function(){snap(function(){M.classList.add('in')});out=true;busy=false;hop();say(hello[0],hello[1],5600);if(!stay&&window.scrollY<20)goHome()});
  }
  function goHome(){
    if(busy||!out||!photo)return;busy=true;bub.classList.remove('show');
    var from=dockR();snap(function(){M.classList.remove('in')});
    fly(photoR(),from,true,function(){card.classList.remove('m-out');out=false;busy=false;side='right';setMx();if(window.scrollY>60)emerge()});
  }
  /* he crosses the screen a different way each time: walk, jump, skate, or duck out and pop up on the other side.
     Returns how long to wait before he talks (0 = he didn't move). */
  var moves=['walk','jump','skate','duck'],lastMove='walk';
  function walkTo(s){if(s===side||busy||!out)return 0;bub.classList.remove('show');
    if(reduce){side=s;M.classList.remove('in');setTimeout(function(){setMx();M.classList.add('in')},160);return 400}
    var g=window.gsap,opts=moves.filter(function(m){return m!==lastMove&&(g||m==='walk'||m==='duck')}),mv=opts[Math.random()*opts.length|0]||'walk',dir=s==='left'?-1:1;lastMove=mv;
    if(mv==='duck'){M.classList.add('quick');M.classList.remove('in');setTimeout(function(){side=s;snap(setMx);M.classList.add('in');setTimeout(function(){M.classList.remove('quick')},560)},540);return 1150}
    side=s;setMx();
    if(mv==='walk'){M.classList.add('trek');clearTimeout(tk);tk=setTimeout(function(){M.classList.remove('trek')},1150)}
    else if(mv==='jump'){g.timeline().to(body,{y:-110,rotation:8*dir,duration:.55,ease:'power2.out'}).to(body,{y:0,rotation:0,duration:.5,ease:'power2.in'}).to(body,{scaleY:.95,duration:.08,yoyo:true,repeat:1,transformOrigin:'50% 100%'})}
    else{g.timeline().to(body,{rotation:7*dir,x:-12*dir,duration:.3,ease:'power2.out'}).to(body,{rotation:0,x:0,duration:.45,ease:'back.out(2)'},'+=.4')}
    return 1150}
  /* if you stop scrolling for a while, he nudges you once */
  var idle=0,nudged=false;
  function armIdle(){clearTimeout(idle);if(nudged)return;idle=setTimeout(function(){if(on&&out&&!busy&&!bub.classList.contains('show')){nudged=true;hop();say(L("Psst… there's more below.","تراه في أشياء أكثر تحت، كمّل."),"side")}else armIdle()},15000)}
  addEventListener('scroll',function(){
    var y=window.scrollY;armIdle();
    if(photo&&on){if(y>60&&!out)emerge();else if(y<20&&lastY>=20&&out)goHome()}
    lastY=y;
  },{passive:true});
  addEventListener('resize',setMx);
  /* each section he reaches, he walks to the other side of the screen and explains it */
  /* wait one tick so sections built by later scripts (the career circuit) are in the page */
  var seen={},order=[];
  if('IntersectionObserver' in window)setTimeout(function(){order=Object.keys(lines).map(function(id){return document.getElementById(id)}).filter(Boolean).sort(function(a,b){return a.compareDocumentPosition(b)&4?-1:1});var io=new IntersectionObserver(function(es){es.forEach(function(e){if(!e.isIntersecting||!on||!out)return;var id=e.target.id,i=order.indexOf(e.target);var wait=walkTo(i%2?'right':'left')||300,ln=!seen[id]?lines[id]:seen[id]===1&&again[id]?again[id]:null;if(ln){seen[id]=(seen[id]||0)+1;setTimeout(function(){say(ln[0],ln[1])},wait)}})},{threshold:.3});order.forEach(function(el){io.observe(el)})},0)
  var pokes=AR?[["هيه! تدغدغني.","laugh"],["تبا سيرتي الذاتية؟ تحصّلها فوق.","side"],["همم، شو أبني المرة الياية؟","think"],["أهلين! حيّاك الله.","laugh"]]:[["Hey! That tickles.","laugh"],["Want my CV? Hit Resume up top.","side"],["Hmm, what should I build next?","think"],["Ahlan! Welcome.","laugh"]],pk=0;
  body.addEventListener('click',function(){hop();var p=pokes[pk++%pokes.length];say(p[0],p[1])});
  document.getElementById('m-close').addEventListener('click',function(){on=false;M.classList.remove('in');bub.classList.remove('show');open.style.display='block';if(card){card.classList.remove('m-out');out=false}try{sessionStorage.setItem(KEY,1)}catch(e){}});
  open.addEventListener('click',function(){on=true;open.style.display='none';try{sessionStorage.removeItem(KEY)}catch(e){}if(photo&&!out){emerge(true);return}M.classList.add('in');say(L("I'm back!","رجعت!"),"laugh")});
  if(!on){open.style.display='block';return}
  if(photo){if(window.scrollY>60){card.classList.add('m-out');out=true;setTimeout(function(){M.classList.add('in');setTimeout(function(){hop();say(L("I'm out of my photo and walking the page with you.","طلعت من صورتي وأمشي وياك في الصفحة."),"laugh",5200)},900)},600)}return}
  setTimeout(function(){M.classList.add('in');setTimeout(function(){hop();say(hello[0],hello[1],5200)},900)},1200);
})();

/* Text in motion: every section heading reveals in a different style, rotating through
   rise, type, slide, pop and flip (EN + AR). Arabic is split by words only, never letters,
   so the joined script stays intact. Skipped entirely under reduced motion. */
(function(){
  if(!window.gsap||!window.ScrollTrigger)return;
  gsap.registerPlugin(ScrollTrigger);
  var AR=document.documentElement.lang==='ar';
  function wrap(el,chars){
    var units=[];
    (function walk(n){
      [].slice.call(n.childNodes).forEach(function(c){
        if(c.nodeType===1){walk(c);return}
        if(c.nodeType!==3||!c.nodeValue.trim())return;
        var f=document.createDocumentFragment();
        c.nodeValue.split(/(\s+)/).forEach(function(p){
          if(!p)return;
          if(/^\s+$/.test(p)){f.appendChild(document.createTextNode(p));return}
          var w=document.createElement('span');w.className='tx-w';w.setAttribute('aria-hidden','true');
          if(chars){p.split('').forEach(function(ch){var s=document.createElement('span');s.className='tx-c';s.textContent=ch;w.appendChild(s);units.push(s)})}
          else{w.textContent=p;units.push(w)}
          f.appendChild(w);
        });
        n.replaceChild(f,c);
      });
    })(el);
    return units;
  }
  gsap.matchMedia().add('(prefers-reduced-motion: no-preference)',function(){
    var hs=[].slice.call(document.querySelectorAll('main h2')).filter(function(h){return h.textContent.trim().length>1&&!h.dataset.tx});
    var styles=['rise','type','slide','pop','flip'],done=[];
    hs.forEach(function(h,i){
      var st=styles[i%styles.length],orig=h.innerHTML;
      h.dataset.tx=st;h.setAttribute('aria-label',h.textContent.replace(/\s+/g,' ').trim());
      done.push(function(){h.innerHTML=orig;h.removeAttribute('aria-label');delete h.dataset.tx;h.classList.remove('tx-typing')});
      var u=wrap(h,st==='type'&&!AR),trig={trigger:h,start:'top 86%',once:true};
      if(st==='rise')gsap.fromTo(u,{y:'.7em',autoAlpha:0},{y:0,autoAlpha:1,duration:.6,ease:'power3.out',stagger:.06,scrollTrigger:trig});
      else if(st==='type')gsap.fromTo(u,{autoAlpha:0},{autoAlpha:1,duration:.01,ease:'none',stagger:AR?.11:.035,scrollTrigger:trig,
        onStart:function(){h.classList.add('tx-typing')},onComplete:function(){setTimeout(function(){h.classList.remove('tx-typing')},900)}});
      else if(st==='slide')gsap.fromTo(u,{x:AR?36:-36,autoAlpha:0},{x:0,autoAlpha:1,duration:.55,ease:'power2.out',stagger:.05,scrollTrigger:trig});
      else if(st==='pop')gsap.fromTo(u,{scale:.4,autoAlpha:0,transformOrigin:'50% 80%'},{scale:1,autoAlpha:1,duration:.5,ease:'back.out(2)',stagger:.05,scrollTrigger:trig});
      else gsap.fromTo(u,{rotationX:-90,autoAlpha:0,transformPerspective:600,transformOrigin:'50% 100%'},{rotationX:0,autoAlpha:1,duration:.6,ease:'power3.out',stagger:.06,scrollTrigger:trig});
    });
    /* the small line above the hero headline types itself in on load */
    var role=document.querySelector('.hero-role');
    if(role&&!role.dataset.tx){role.dataset.tx='type';var ro=role.innerHTML;role.setAttribute('aria-label',role.textContent.trim());
      done.push(function(){role.innerHTML=ro;role.removeAttribute('aria-label');delete role.dataset.tx});
      gsap.fromTo(wrap(role,!AR),{autoAlpha:0},{autoAlpha:1,duration:.01,ease:'none',stagger:AR?.09:.022,delay:.3})}
    return function(){done.forEach(function(f){f()})};
  });
})();
/* Career circuit (experience page, EN + AR): a tilted circuit board where every job is a chip.
   The section pins while you scroll, a gold signal runs along the trace from the first job to now,
   each chip lights up as the signal reaches it, and the panel beside it shows that role.
   Built from the timeline cards already on the page, so the build scripts need no change.
   Skipped under reduced motion: the detailed cards below stay as they are. */
(function(){
  if(location.pathname.replace(/^\/ar(?=\/)/,'').indexOf('/experience')!==0)return;
  if(!window.gsap||!window.ScrollTrigger)return;
  if(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches)return;
  gsap.registerPlugin(ScrollTrigger);
  var AR=document.documentElement.lang==='ar';
  var ENM=['jan','feb','mar','apr','may','jun','jul','aug','sep','oct','nov','dec'];
  var ARM=['يناير','فبراير','مارس','أبريل','مايو','يونيو','يوليو','أغسطس','سبتمبر','أكتوبر','نوفمبر','ديسمبر'];
  var LOGOS=[[/adipec|أديبك/i,'logo-adipec'],[/amcham/i,'logo-amcham'],[/huawei/i,'logo-huawei'],[/instant software/i,'logo-instant'],[/\(ITI\)|\bITI\b/,'logo-iti'],[/life medical/i,'logo-lifemedical'],[/orange digital|Orange الرقمي/i,'logo-odc'],[/study gate/i,'logo-studygate'],[/nafees/i,'mark-nafees-ai'],[/raktech/i,'mark-raktech-sports']];
  function txt(el,s){var n=el.querySelector(s);return n?n.textContent.replace(/\s+/g,' ').trim():''}
  function start(when){
    var head=when.split(/[–-]/)[0],m=-1,y=(head.match(/\d{4}/)||when.match(/\d{4}/)||[])[0];
    if(!y)return null;
    var low=head.toLowerCase();
    ENM.forEach(function(k,i){if(m<0&&low.indexOf(k)>=0)m=i});
    ARM.forEach(function(k,i){if(m<0&&head.indexOf(k)>=0)m=i});
    var lab=head.trim();if(!/\d{4}/.test(lab))lab+=' '+y;
    return{key:+y*12+Math.max(m,0),label:lab};
  }
  var items=[].slice.call(document.querySelectorAll('.timeline .timeline-item')).map(function(el){
    var when=txt(el,'.when'),s=start(when);if(!s)return null;
    var role=txt(el,'h3'),org=txt(el,'.org'),first=org.split(' · ')[0],all=role+' '+org,logo=null;
    LOGOS.forEach(function(l){if(!logo&&l[0].test(all))logo=l[1]});
    var name=/self-employed|عمل حر|adnec|أدنيك/i.test(first)?role:first;
    var ini=name.replace(/[^A-Za-z\u0600-\u06FF ]/g,'').split(/\s+/).filter(Boolean).slice(0,2).map(function(w){return w[0]}).join('').toUpperCase();
    return{el:el,key:s.key,date:s.label,when:when,role:role,org:org,name:name,ini:ini,logo:logo,desc:txt(el,'.desc')};
  }).filter(Boolean).sort(function(a,b){return a.key-b.key});
  var N=items.length;if(N<3)return;
  var host=document.querySelector('.timeline');host=host&&host.closest('section');if(!host)return;

  /* board geometry, in board pixels */
  var BW=900,CW=300,CH=128,GAP=250,TOP=170,xs=[230,670,450];
  var pts=items.map(function(it,i){return{x:xs[i%3],y:TOP+i*GAP}});
  var BH=pts[N-1].y+TOP+200;
  var d='M'+pts[0].x+' '+(pts[0].y-150),cum=[150],L=150;
  pts.forEach(function(p,i){
    if(i===0){d+=' L'+p.x+' '+p.y;return}
    var q=pts[i-1],mid=(q.y+p.y)/2;
    d+=' L'+q.x+' '+mid+' L'+p.x+' '+mid+' L'+p.x+' '+p.y;
    L+=(mid-q.y)+Math.abs(p.x-q.x)+(p.y-mid);cum.push(L);
  });
  var deco='';for(var k=0;k<14;k++){var dx=40+((k*137)%820);deco+='<path d="M'+dx+' 0 V'+BH+'"/>'}
  var vias='';for(k=0;k<70;k++){vias+='<circle cx="'+((k*251)%BW)+'" cy="'+((k*397)%BH)+'" r="'+(3+k%3)+'"/>'}

  var S=document.createElement('section');S.className='circuit';S.id='circuit';
  S.setAttribute('aria-label',AR?'دائرة المسيرة':'Career circuit');
  S.innerHTML='<div class="cc-pin"><div class="cc-hud">'
    +'<p class="cc-kick">'+(AR?'دائرة المسيرة · '+N+' محطة':'Career circuit · '+N+' nodes')+'</p>'
    +'<h2 class="cc-title">'+(AR?'كل محطة شحنت اللي بعدها.':'Every stop powered the next.')+'</h2>'
    +'<div class="cc-card" aria-live="polite"><p class="cc-count"></p><p class="cc-date"></p><h3 class="cc-role"></h3><p class="cc-org"></p><p class="cc-desc"></p>'
    +'<button class="cc-more" type="button">'+(AR?'شوف التفاصيل ↓':'See the details ↓')+'</button></div>'
    +'<p class="cc-hint">'+(AR?'انزل عشان ترسل الإشارة':'Scroll to send the signal')+'</p></div>'
    +'<div class="cc-stage" aria-hidden="true"><div class="cc-board" style="width:'+BW+'px;height:'+BH+'px">'
    +'<svg class="cc-svg" viewBox="0 0 '+BW+' '+BH+'" width="'+BW+'" height="'+BH+'"><g class="cc-deco">'+deco+'</g><g class="cc-vias">'+vias+'</g>'
    +'<path class="cc-trace" d="'+d+'"/><path class="cc-glow" d="'+d+'"/><circle class="cc-head" r="9"/></svg>'
    +'<span class="cc-silk">'+(AR?'RAKHA · المسيرة · REV '+new Date().getFullYear():'RAKHA-CAREER · REV '+new Date().getFullYear())+'</span>'
    +items.map(function(it,i){var p=pts[i];return '<button class="cc-chip" type="button" tabindex="-1" style="left:'+(p.x-CW/2)+'px;top:'+(p.y-CH/2)+'px;width:'+CW+'px;height:'+CH+'px">'
      +'<span class="cc-ref">U'+(i+1<10?'0':'')+(i+1)+'</span>'
      +(it.logo?'<img src="/assets/photos/'+it.logo+'.jpg" alt="" loading="lazy">':'<b class="cc-ini">'+it.ini+'</b>')
      +'<span class="cc-nm"><strong></strong><em></em></span></button>'}).join('')
    +'</div></div></div>';
  [].forEach.call(S.querySelectorAll('.cc-chip'),function(c,i){c.querySelector('strong').textContent=items[i].name;c.querySelector('em').textContent=items[i].date});
  host.parentNode.insertBefore(S,host);

  var board=S.querySelector('.cc-board'),stage=S.querySelector('.cc-stage'),glow=S.querySelector('.cc-glow'),head=S.querySelector('.cc-head'),chips=[].slice.call(S.querySelectorAll('.cc-chip'));
  var card=S.querySelector('.cc-card'),f={count:S.querySelector('.cc-count'),date:S.querySelector('.cc-date'),role:S.querySelector('.cc-role'),org:S.querySelector('.cc-org'),desc:S.querySelector('.cc-desc')};
  var PL=glow.getTotalLength();glow.style.strokeDasharray=PL;glow.style.strokeDashoffset=PL;
  var sc=1,tilt=34,active=-1;
  function fit(){var w=stage.clientWidth;sc=Math.min(.95,(w-16)/BW*.86);tilt=w<700?24:34}
  function show(i){
    if(i===active)return;active=i;var it=items[i];
    chips.forEach(function(c,j){c.classList.toggle('on',j===i)});
    gsap.fromTo(card,{autoAlpha:0,y:14},{autoAlpha:1,y:0,duration:.35,ease:'power2.out',overwrite:true});
    f.count.textContent=(i+1<10?'0':'')+(i+1)+' / '+(N<10?'0':'')+N;f.date.textContent=it.when;f.role.textContent=it.role;f.org.textContent=it.org;
    f.desc.textContent=it.desc.length>170?it.desc.slice(0,it.desc.lastIndexOf(' ',165))+'…':it.desc;
  }
  function render(p){
    var x=p*(N-1),i=Math.min(N-2,Math.floor(x)),t=x-i;
    var y=pts[i].y+(pts[i+1].y-pts[i].y)*t,len=cum[i]+(cum[i+1]-cum[i])*t;
    board.style.transform='translateX(-50%) rotateX('+tilt+'deg) scale('+sc+') translateY('+(-(y-stage.clientHeight*.42/sc))+'px)';
    glow.style.strokeDashoffset=PL-len;
    var h=glow.getPointAtLength(len);head.setAttribute('cx',h.x);head.setAttribute('cy',h.y);
    chips.forEach(function(c,j){c.classList.toggle('lit',j<=x+.02)});
    show(Math.round(x));
  }
  fit();
  var st={p:0};
  gsap.to(st,{p:1,ease:'none',onUpdate:function(){render(st.p)},
    scrollTrigger:{trigger:S,pin:S.querySelector('.cc-pin'),start:'top top',end:'+='+(N*330),scrub:.7,anticipatePin:1,invalidateOnRefresh:true,onRefresh:function(){fit();render(st.p)}}});
  render(0);
  function go(i){var el=items[i].el;el.scrollIntoView({behavior:'smooth',block:'center'});el.classList.remove('cc-flash');void el.offsetWidth;el.classList.add('cc-flash')}
  S.querySelector('.cc-more').addEventListener('click',function(){go(active)});
  chips.forEach(function(c,i){c.addEventListener('click',function(){go(i)})});
  ScrollTrigger.refresh();
})();