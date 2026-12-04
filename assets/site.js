(() => {
  const header = document.querySelector('.site-header');
  const toggle = document.querySelector('.nav-toggle');
  if (toggle && header) {
    toggle.addEventListener('click', () => {
      const open = header.classList.toggle('is-open');
      toggle.setAttribute('aria-expanded', open);
      toggle.textContent = open ? 'Close' : 'Menu';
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
      if (cta) cta.textContent = open ? 'Close it ↑' : 'Open to read it →';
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

  // gahwa pour
  const art = document.querySelector('.contact-art');
  if (art) {
    const sec = art.closest('.contact-section');
    let busy = false;
    art.addEventListener('pointerenter', () => sec.classList.add('is-hot'));
    art.addEventListener('pointerleave', () => sec.classList.remove('is-hot'));
    art.addEventListener('click', () => {
      if (busy) return; busy = true;
      sec.classList.add('is-pouring');
      setTimeout(() => { sec.classList.remove('is-pouring'); sec.classList.add('is-filled'); busy = false; }, 2300);
    });
  }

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
})();
