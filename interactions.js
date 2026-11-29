// Lightbox für Galeriebilder + kleines Hover-Feedback.
(function () {
  // Nur einmal pro Seite initialisieren, auch bei erneutem Laden des Skripts.
  if (window.__glanzhofUI) return;
  window.__glanzhofUI = true;
  var OPEN_ATTR = 'data-zoom';

  function collect() {
    return Array.prototype.slice.call(document.querySelectorAll('[' + OPEN_ATTR + ']'));
  }

  var overlay, imgEl, capTitle, capText, counter, current = [], idx = 0;

  function build() {
    var existing = document.querySelector('[data-glanzhof-lightbox]');
    if (existing) existing.remove();
    overlay = document.createElement('div');
    overlay.setAttribute('data-glanzhof-lightbox', '');
    overlay.setAttribute('role', 'dialog');
    overlay.setAttribute('aria-modal', 'true');
    overlay.style.cssText = 'position:fixed;inset:0;z-index:200;display:none;align-items:center;justify-content:center;' +
      'background:rgba(8,10,12,.94);padding:clamp(16px,4vw,56px);opacity:0;transition:opacity .22s ease';

    var figure = document.createElement('figure');
    figure.style.cssText = 'margin:0;max-width:1100px;width:100%;display:flex;flex-direction:column;gap:18px;align-items:center';

    imgEl = document.createElement('img');
    imgEl.style.cssText = 'max-width:100%;max-height:72vh;object-fit:contain;border-radius:18px;display:block;' +
      'box-shadow:0 30px 80px rgba(0,0,0,.5);transition:opacity .18s ease';
    figure.appendChild(imgEl);

    var cap = document.createElement('figcaption');
    cap.style.cssText = 'text-align:center;color:#fff;font-family:var(--font-body),sans-serif';
    capTitle = document.createElement('span');
    capTitle.style.cssText = 'display:block;font-family:var(--font-heading),sans-serif;font-weight:600;font-size:22px;' +
      'letter-spacing:.02em;text-transform:uppercase';
    capText = document.createElement('span');
    capText.style.cssText = 'display:block;font-size:15px;line-height:23px;color:rgba(255,255,255,.72);margin-top:6px';
    cap.appendChild(capTitle);
    cap.appendChild(capText);
    figure.appendChild(cap);
    overlay.appendChild(figure);

    function navBtn(label, dir, side) {
      var b = document.createElement('button');
      b.type = 'button';
      b.setAttribute('aria-label', label);
      b.innerHTML = dir < 0 ? '&#8592;' : '&#8594;';
      b.style.cssText = 'position:absolute;top:50%;' + side + ':clamp(10px,3vw,32px);transform:translateY(-50%);' +
        'width:52px;height:52px;border-radius:999px;border:1px solid rgba(255,255,255,.4);background:rgba(255,255,255,.08);' +
        'color:#fff;font-size:22px;cursor:pointer;transition:background-color .2s ease,transform .2s ease';
      b.addEventListener('mouseenter', function () { b.style.background = 'rgba(255,255,255,.22)'; b.style.transform = 'translateY(-50%) scale(1.08)'; });
      b.addEventListener('mouseleave', function () { b.style.background = 'rgba(255,255,255,.08)'; b.style.transform = 'translateY(-50%) scale(1)'; });
      b.addEventListener('click', function (e) { e.stopPropagation(); step(dir); });
      return b;
    }
    overlay.appendChild(navBtn('Vorheriges Bild', -1, 'left'));
    overlay.appendChild(navBtn('Nächstes Bild', 1, 'right'));

    var close = document.createElement('button');
    close.type = 'button';
    close.setAttribute('aria-label', 'Schließen');
    close.innerHTML = '&#215;';
    close.style.cssText = 'position:absolute;top:clamp(12px,2.5vw,28px);right:clamp(12px,2.5vw,28px);width:46px;height:46px;' +
      'border-radius:999px;border:1px solid rgba(255,255,255,.4);background:rgba(255,255,255,.08);color:#fff;font-size:26px;' +
      'line-height:1;cursor:pointer;transition:background-color .2s ease,transform .2s ease';
    close.addEventListener('mouseenter', function () { close.style.background = 'rgba(255,255,255,.22)'; close.style.transform = 'scale(1.08)'; });
    close.addEventListener('mouseleave', function () { close.style.background = 'rgba(255,255,255,.08)'; close.style.transform = 'scale(1)'; });
    close.addEventListener('click', hide);
    overlay.appendChild(close);

    counter = document.createElement('span');
    counter.style.cssText = 'position:absolute;bottom:clamp(12px,2.5vw,28px);left:50%;transform:translateX(-50%);' +
      'font-size:12px;letter-spacing:.16em;text-transform:uppercase;font-weight:600;color:rgba(255,255,255,.66)';
    overlay.appendChild(counter);

    overlay.addEventListener('click', function (e) { if (e.target === overlay) hide(); });
    document.body.appendChild(overlay);
  }

  function paint() {
    var el = current[idx];
    if (!el) return;
    imgEl.style.opacity = '0';
    var src = el.getAttribute('data-zoom-src') || el.getAttribute('src');
    var pre = new Image();
    pre.onload = function () { imgEl.src = src; imgEl.style.opacity = '1'; };
    pre.src = src;
    imgEl.alt = el.getAttribute('alt') || '';
    capTitle.textContent = el.getAttribute('data-title') || '';
    capText.textContent = el.getAttribute('data-caption') || el.getAttribute('alt') || '';
    counter.textContent = (idx + 1) + ' / ' + current.length;
  }

  function step(dir) {
    if (!current.length) return;
    idx = (idx + dir + current.length) % current.length;
    paint();
  }

  function show(el) {
    current = collect();
    idx = Math.max(0, current.indexOf(el));
    overlay.style.display = 'flex';
    requestAnimationFrame(function () { overlay.style.opacity = '1'; });
    document.documentElement.style.overflow = 'hidden';
    paint();
  }

  function hide() {
    overlay.style.opacity = '0';
    document.documentElement.style.overflow = '';
    setTimeout(function () { overlay.style.display = 'none'; }, 200);
  }

  document.addEventListener('keydown', function (e) {
    if (!overlay || overlay.style.display !== 'flex') return;
    if (e.key === 'Escape') hide();
    else if (e.key === 'ArrowLeft') step(-1);
    else if (e.key === 'ArrowRight') step(1);
  });

  // Klick auf ein Bild öffnet die Lightbox; Delegation, damit neu gerenderte Bilder mitziehen.
  document.addEventListener('click', function (e) {
    var el = e.target.closest ? e.target.closest('[' + OPEN_ATTR + ']') : null;
    if (!el) return;
    e.preventDefault();
    show(el);
  });

  // Hover-Feedback: das Bild unter dem Zeiger wächst, die Nachbarn treten zurück.
  document.addEventListener('mouseover', function (e) {
    var el = e.target.closest ? e.target.closest('[' + OPEN_ATTR + ']') : null;
    if (!el) return;
    var group = el.closest('[data-zoom-group]');
    if (!group) return;
    var kids = group.querySelectorAll('[' + OPEN_ATTR + ']');
    for (var i = 0; i < kids.length; i++) {
      var k = kids[i];
      k.style.transition = 'transform .3s ease, opacity .3s ease, box-shadow .3s ease';
      if (k === el) {
        k.style.transform = 'scale(1.045)';
        k.style.opacity = '1';
        k.style.boxShadow = '0 22px 48px rgba(10,26,44,.22)';
        k.style.zIndex = '2';
        k.style.position = 'relative';
        k.style.cursor = 'zoom-in';
      } else {
        k.style.transform = 'scale(.975)';
        k.style.opacity = '.62';
        k.style.boxShadow = 'none';
        k.style.zIndex = '';
      }
    }
  });
  document.addEventListener('mouseout', function (e) {
    var group = e.target.closest ? e.target.closest('[data-zoom-group]') : null;
    if (!group) return;
    if (e.relatedTarget && group.contains(e.relatedTarget)) return;
    var kids = group.querySelectorAll('[' + OPEN_ATTR + ']');
    for (var i = 0; i < kids.length; i++) {
      kids[i].style.transform = 'scale(1)';
      kids[i].style.opacity = '1';
      kids[i].style.boxShadow = 'none';
      kids[i].style.zIndex = '';
    }
  });

  // Kleiner Lift für Knöpfe und Textlinks mit Pfeil.
  document.addEventListener('mouseover', function (e) {
    var el = e.target.closest ? e.target.closest('[data-lift]') : null;
    if (!el || el.__lift) return;
    el.__lift = true;
    el.style.transition = 'transform .22s ease, box-shadow .22s ease, opacity .22s ease';
    el.style.transform = 'translateY(-2px)';
    el.style.boxShadow = '0 12px 26px rgba(10,26,44,.18)';
    el.addEventListener('mouseleave', function once() {
      el.style.transform = 'translateY(0)';
      el.style.boxShadow = 'none';
      el.__lift = false;
      el.removeEventListener('mouseleave', once);
    });
  });

  function start() { if (!overlay) build(); }
  if (document.body) start(); else document.addEventListener('DOMContentLoaded', start);
})();
