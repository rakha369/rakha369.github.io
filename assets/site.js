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

  // Dubai map: draw the outline, drop the pin, pin the postcard. Plays once.
  const dxb = document.querySelector('.dxb');
  if (dxb && window.gsap && window.ScrollTrigger) {
    gsap.registerPlugin(ScrollTrigger);
    gsap.matchMedia().add('(prefers-reduced-motion: no-preference)', () => {
      document.documentElement.classList.add('gs');
      const q = s => dxb.querySelectorAll(s);
      const tl = gsap.timeline({ scrollTrigger: { trigger: dxb, start: 'top 85%', once: true } });
      tl.fromTo(q('.dxb-outline'), { strokeDasharray: 1, strokeDashoffset: 1 }, { strokeDashoffset: 0, duration: 1.5, ease: 'power2.inOut' })
        .fromTo(q('.dxb-land, .dxb-shadow'), { opacity: 0 }, { opacity: 1, duration: 0.6, ease: 'power1.out' }, '-=0.45')
        .fromTo(q('.dxb-cities g'), { opacity: 0 }, { opacity: 1, duration: 0.4, stagger: 0.12 }, '-=0.3')
        .fromTo(q('.dxb-pin'), { y: -70, opacity: 0 }, { y: 0, opacity: 1, duration: 0.8, ease: 'bounce.out' }, '-=0.1')
        .fromTo(q('.dxb-name'), { opacity: 0, x: -8 }, { opacity: 1, x: 0, duration: 0.4, ease: 'expo.out' }, '-=0.3')
        .add(() => dxb.classList.add('dxb-live'))
        .fromTo(q('.dxb-photo'), { rotation: 16, scale: 0.35, opacity: 0 }, { rotation: -6, scale: 1, opacity: 1, duration: 0.9, ease: 'back.out(1.8)' }, '-=0.2');
    });
  }
})();
