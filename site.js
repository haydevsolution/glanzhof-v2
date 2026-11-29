// Glanzhof – Navigation, Bild-Einblendung, Lightbox und Terminanfrage.
(() => {
  'use strict';

  const MAIL = 'info@glanzhof.de';
  const SCROLL_OFFSET = 40;

  const initNav = () => {
    const nav = document.querySelector('[data-nav]');
    if (!nav) return;
    const toggle = nav.querySelector('.nav-toggle');

    const onScroll = () => nav.classList.toggle('scrolled', window.scrollY > SCROLL_OFFSET);
    onScroll();
    window.addEventListener('scroll', onScroll, { passive: true });

    if (!toggle) return;
    const setOpen = (open) => {
      nav.classList.toggle('menu-open', open);
      toggle.setAttribute('aria-expanded', String(open));
      toggle.setAttribute('aria-label', open ? 'Menü schließen' : 'Menü öffnen');
      document.documentElement.style.overflow = open ? 'hidden' : '';
    };
    toggle.addEventListener('click', () => setOpen(!nav.classList.contains('menu-open')));
    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape' && nav.classList.contains('menu-open')) {
        setOpen(false);
        toggle.focus();
      }
    });
    document.addEventListener('click', (e) => {
      if (nav.classList.contains('menu-open') && !nav.contains(e.target)) setOpen(false);
    });
    window.matchMedia('(min-width: 901px)').addEventListener('change', (e) => {
      if (e.matches) setOpen(false);
    });
  };

  const initReveal = () => {
    const items = document.querySelectorAll('.rv');
    const reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    if (!items.length || reduced || !('IntersectionObserver' in window)) return;
    document.documentElement.classList.add('reveal-on');
    const io = new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (!entry.isIntersecting) return;
        entry.target.classList.add('in');
        io.unobserve(entry.target);
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.05 });
    items.forEach((el) => io.observe(el));
  };

  const el = (tag, className, attrs = {}) => {
    const node = document.createElement(tag);
    if (className) node.className = className;
    Object.entries(attrs).forEach(([key, value]) => node.setAttribute(key, value));
    return node;
  };

  const initLightbox = () => {
    const links = Array.from(document.querySelectorAll('a[data-zoom]'));
    if (!links.length || typeof HTMLDialogElement === 'undefined') return;

    const dialog = el('dialog', 'lightbox', { 'aria-label': 'Bildansicht' });
    const figure = el('figure');
    const img = el('img', '', { alt: '' });
    const caption = el('figcaption');
    const title = el('p', 'cap-title');
    const text = el('p');
    const prev = el('button', 'lb-btn lb-prev', { type: 'button', 'aria-label': 'Vorheriges Bild' });
    const next = el('button', 'lb-btn lb-next', { type: 'button', 'aria-label': 'Nächstes Bild' });
    const close = el('button', 'lb-btn lb-close', { type: 'button', 'aria-label': 'Schließen' });
    const count = el('span', 'lb-count', { 'aria-live': 'polite' });
    prev.append(el('span', 'arrow', { 'aria-hidden': 'true' }));
    next.append(el('span', 'arrow', { 'aria-hidden': 'true' }));
    caption.append(title, text);
    figure.append(img, caption);
    dialog.append(figure, prev, next, close, count);
    document.body.append(dialog);

    let index = 0;
    const paint = () => {
      const link = links[index];
      const thumb = link.querySelector('img');
      img.style.opacity = '0';
      const loader = new Image();
      loader.onload = () => { img.src = loader.src; img.style.opacity = '1'; };
      loader.onerror = () => { img.style.opacity = '1'; };
      loader.src = link.href;
      img.alt = thumb ? thumb.alt : '';
      title.textContent = link.dataset.title || '';
      text.textContent = link.dataset.caption || '';
      count.textContent = `${index + 1} / ${links.length}`;
    };
    const step = (dir) => { index = (index + dir + links.length) % links.length; paint(); };

    links.forEach((link, i) => link.addEventListener('click', (e) => {
      e.preventDefault();
      index = i;
      paint();
      dialog.showModal();
    }));
    prev.addEventListener('click', () => step(-1));
    next.addEventListener('click', () => step(1));
    close.addEventListener('click', () => dialog.close());
    dialog.addEventListener('click', (e) => { if (e.target === dialog) dialog.close(); });
    dialog.addEventListener('keydown', (e) => {
      if (e.key === 'ArrowLeft') step(-1);
      if (e.key === 'ArrowRight') step(1);
    });
    dialog.addEventListener('close', () => links[index].focus());
  };

  const formatDate = (value) => {
    if (!value) return 'kein Wunschtermin angegeben';
    return new Date(`${value}T00:00:00`).toLocaleDateString('de-DE', {
      weekday: 'long', day: '2-digit', month: '2-digit', year: 'numeric',
    });
  };

  const initForm = () => {
    const form = document.querySelector('[data-anfrage]');
    if (!form) return;

    const wanted = new URLSearchParams(window.location.search).get('paket');
    const select = form.elements.paket;
    if (wanted && Array.from(select.options).some((o) => o.value === wanted)) select.value = wanted;

    form.addEventListener('submit', (e) => {
      e.preventDefault();
      const data = new FormData(form);
      const field = (name) => String(data.get(name) || '').trim();
      const body = [
        'Guten Tag,',
        '',
        'ich möchte einen Termin zur Fahrzeugaufbereitung anfragen.',
        '',
        `Name: ${field('name')}`,
        `Rückmeldung an: ${field('kontakt')}`,
        `Paket: ${field('paket')}`,
        `Fahrzeugkategorie: ${field('klasse')}`,
        `Wunschtermin: ${formatDate(field('termin'))}`,
        '',
        'Fahrzeug & Anmerkungen:',
        field('fahrzeug') || 'keine Angabe',
        '',
        'Viele Grüße',
        field('name'),
      ].join('\n');
      const subject = encodeURIComponent(`Terminanfrage: ${field('paket')}`);
      window.location.href = `mailto:${MAIL}?subject=${subject}&body=${encodeURIComponent(body)}`;
    });
  };

  const init = () => { initNav(); initReveal(); initLightbox(); initForm(); };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
