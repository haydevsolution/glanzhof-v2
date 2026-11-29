// Scroll-Verhalten der Kopfleiste: oben im Hero transparent, nach unten weiß,
// fährt beim Runterscrollen raus und beim Hochscrollen wieder rein.
(function () {
  function init() {
    var nav = document.querySelector('[data-nav]');
    if (!nav) return setTimeout(init, 120);
    var heroMode = nav.getAttribute('data-nav') === 'hero';
    var logo = nav.querySelector('img');
    var last = window.scrollY;
    var hidden = false;

    nav.style.transition = 'transform .35s ease, background-color .3s ease, box-shadow .3s ease, border-color .3s ease';
    nav.style.willChange = 'transform';

    function paint() {
      var y = window.scrollY;
      var top = heroMode ? y < 60 : false;

      nav.style.backgroundColor = top ? 'transparent' : '#fff';
      nav.style.borderBottomColor = top ? 'transparent' : 'var(--color-divider)';
      nav.style.boxShadow = top ? 'none' : '0 1px 0 rgba(10,26,44,.04)';
      nav.style.color = top ? '#fff' : '';
      // Im transparenten Zustand die weiße Logo-Variante zeigen, sonst das Original.
      if (logo) {
        var wanted = top ? 'assets/logo-weiss.png' : 'assets/logo.png';
        if (logo.getAttribute('src') !== wanted) logo.setAttribute('src', wanted);
      }

      var pill = nav.querySelector('[data-nav-cta]');
      if (pill) {
        pill.style.background = top ? '#fff' : 'var(--color-accent-900)';
        pill.style.color = top ? 'var(--color-accent-900)' : '#fff';
      }
      var links = nav.querySelectorAll('[data-nav-link]');
      for (var i = 0; i < links.length; i++) {
        var active = links[i].hasAttribute('data-nav-active');
        links[i].style.color = top
          ? (active ? '#fff' : 'rgba(255,255,255,.78)')
          : (active ? 'var(--color-accent-900)' : 'var(--color-neutral-700)');
      }

      var down = y > last && y > 160;
      var up = y < last;
      if (down && !hidden) { hidden = true; nav.style.transform = 'translateY(-110%)'; }
      else if ((up || y <= 160) && hidden) { hidden = false; nav.style.transform = 'translateY(0)'; }
      last = y;
    }

    var queued = false;
    window.addEventListener('scroll', function () {
      if (queued) return;
      queued = true;
      requestAnimationFrame(function () { queued = false; paint(); });
    }, { passive: true });
    paint();
  }
  init();
})();
