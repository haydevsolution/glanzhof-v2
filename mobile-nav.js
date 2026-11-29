// Burger-Menü für die Kopfleiste.
// Das Panel selbst steckt in mobile.css; hier wird nur der Zustand geschaltet.
(function () {
  var BREAKPOINT = 860;

  function init() {
    var nav = document.querySelector('[data-nav]');
    var toggle = nav && nav.querySelector('[data-nav-toggle]');
    if (!nav || !toggle) return setTimeout(init, 120);

    var logo = nav.querySelector('img');
    var logoBefore = null;

    function close() {
      nav.removeAttribute('data-nav-open');
      toggle.setAttribute('aria-expanded', 'false');
      document.body.style.overflow = '';
      // Logo wieder der Scroll-Logik überlassen.
      if (logo && logoBefore !== null) {
        logo.setAttribute('src', logoBefore);
        logoBefore = null;
      }
    }

    function open() {
      nav.setAttribute('data-nav-open', '');
      toggle.setAttribute('aria-expanded', 'true');
      // Verhindert, dass nav-scroll.js die Leiste samt offenem Panel wegfährt.
      document.body.style.overflow = 'hidden';
      // Über dem Hero zeigt nav-scroll.js das weiße Logo – auf dem weißen
      // Panel wäre es unsichtbar, daher solange die dunkle Variante.
      if (logo) {
        logoBefore = logo.getAttribute('src');
        logo.setAttribute('src', 'assets/logo.png');
      }
    }

    toggle.addEventListener('click', function (e) {
      e.preventDefault();
      if (nav.hasAttribute('data-nav-open')) close();
      else open();
    });

    // Ein Tippen auf einen Menüpunkt schließt das Panel.
    nav.querySelectorAll('[data-nav-menu] a').forEach(function (a) {
      a.addEventListener('click', close);
    });

    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && nav.hasAttribute('data-nav-open')) {
        close();
        toggle.focus();
      }
    });

    // Tippen außerhalb der Leiste schließt ebenfalls.
    document.addEventListener('click', function (e) {
      if (nav.hasAttribute('data-nav-open') && !nav.contains(e.target)) close();
    });

    // Beim Wechsel auf Desktopbreite darf kein gesperrter Body zurückbleiben.
    window.addEventListener('resize', function () {
      if (window.innerWidth > BREAKPOINT && nav.hasAttribute('data-nav-open')) close();
    });
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();
