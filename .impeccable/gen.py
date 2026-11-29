"""Einmal-Generator für die statischen Glanzhof-v2-Seiten. Ausgabe: fertiges HTML ohne Build-Schritt."""
import sys
from pathlib import Path

OUT = Path(sys.argv[1])
ARW = '<span class="arrow" aria-hidden="true"></span>'
CUR = ' aria-current="page"'
LAZY = ' loading="lazy"'
NAV = [("/", "Start"), ("/leistungen", "Leistungen"), ("/galerie", "Galerie"), ("/ueber-uns", "Über uns"), ("/kontakt", "Kontakt")]

ICONS = {
    "klein": '<path d="M19 17h2c.6 0 1-.4 1-1v-3c0-.9-.7-1.7-1.5-1.9C18.7 10.6 16 10 16 10s-1.3-1.4-2.2-2.3c-.5-.4-1.1-.7-1.8-.7H5c-.6 0-1.1.4-1.4.9l-1.4 2.9A3.7 3.7 0 0 0 2 12v4c0 .6.4 1 1 1h2"></path><circle cx="7" cy="17" r="2"></circle><path d="M9 17h6"></path><circle cx="17" cy="17" r="2"></circle>',
    "mittel": '<path d="m21 8-2 2-1.5-3.7A2 2 0 0 0 15.646 5H8.4a2 2 0 0 0-1.903 1.257L5 10 3 8"></path><path d="M7 14h.01"></path><path d="M17 14h.01"></path><rect width="18" height="8" x="3" y="10" rx="2"></rect><path d="M5 18v2"></path><path d="M19 18v2"></path>',
    "ober": '<path d="M14 18V6a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2v11a1 1 0 0 0 1 1h2"></path><path d="M15 18H9"></path><path d="M19 18h2a1 1 0 0 0 1-1v-3.65a1 1 0 0 0-.22-.624l-3.48-4.35A1 1 0 0 0 17.52 8H14"></path><circle cx="17" cy="18" r="2"></circle><circle cx="7" cy="18" r="2"></circle>',
}


def icon(name, size=24):
    return (f'<svg class="icon" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>')


def head(title, desc, og_image):
    return f'''<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="icon" href="/favicon.png" type="image/png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{og_image}">
<meta property="og:type" content="website">
<meta property="og:locale" content="de_DE">
<meta name="theme-color" content="#0a121c">
<link rel="preload" href="/assets/fonts/cormorant-garamond-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/manrope-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/styles.css">
<script src="/site.js" defer></script>
</head>
<body>
<a class="skip" href="#inhalt">Zum Inhalt springen</a>
'''


def nav(active):
    links = "\n".join(
        f'    <a class="nav-link{" active" if href == active else ""}" href="{href}"{CUR if href == active else ""}>{label}</a>'
        for href, label in NAV)
    return f'''<header class="nav" data-nav>
  <a class="brand" href="/"><img src="/assets/logo-weiss.png" alt="Glanzhof Fahrzeugaufbereitung, zur Startseite" width="1322" height="586"></a>
  <nav class="nav-links" id="hauptmenue" aria-label="Hauptmenü">
{links}
    <a class="btn btn--solid nav-cta-mobile" href="/kontakt">Termin anfragen {ARW}</a>
  </nav>
  <div class="nav-right">
    <a class="btn btn--small" href="/kontakt">Termin anfragen {ARW}</a>
    <button class="nav-toggle" type="button" aria-label="Menü öffnen" aria-expanded="false" aria-controls="hauptmenue"><span></span><span></span><span></span></button>
  </div>
</header>
'''


FOOTER = f'''<footer class="footer">
  <div class="wrap">
    <div class="footer-grid">
      <div>
        <img class="footer-logo" src="/assets/logo-weiss.png" alt="Glanzhof Fahrzeugaufbereitung" width="1322" height="586" loading="lazy">
        <p>Glanzhof Fahrzeugaufbereitung · Christian Di Luca</p>
      </div>
      <div>
        <h2>Seiten</h2>
        <ul>
{chr(10).join(f'          <li><a href="{h}">{l}</a></li>' for h, l in NAV)}
        </ul>
      </div>
      <div>
        <h2>Kontakt</h2>
        <ul>
          <li>Hintere Gasse 1, 70825 Münchingen</li>
          <li><a href="tel:+4915906246105">+49 159 062 461 05</a></li>
          <li><a href="mailto:info@glanzhof.de">info@glanzhof.de</a></li>
        </ul>
      </div>
      <div>
        <h2>Rechtliches</h2>
        <ul>
          <li><a href="/impressum">Impressum</a></li>
          <li><a href="/datenschutz">Datenschutz</a></li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <span>Glanzhof Fahrzeugaufbereitung</span>
      <span>Hintere Gasse 1, 70825 Münchingen</span>
    </div>
  </div>
</footer>
</body>
</html>
'''


def crumbs(label):
    return f'<ol class="breadcrumb" aria-label="Brotkrumen"><li><a href="/">Start</a></li><li aria-current="page">{label}</li></ol>'


def shot(src, title, caption, alt, w, h, ratio="r-34", lazy=True):
    return (f'<a class="shot rv {ratio}" href="/assets/{src}" data-zoom data-title="{title}" data-caption="{caption}">'
            f'<img src="/assets/{src}" alt="{alt}" width="{w}" height="{h}"{LAZY if lazy else ""} decoding="async"></a>')


def page(name, title, desc, og, active, main):
    html = head(title, desc, og) + nav(active) + f'<main id="inhalt">\n{main}</main>\n' + FOOTER
    # Relative Pfade: die Seite läuft so auch in einem Unterverzeichnis (z. B. GitHub Pages).
    html = html.replace('href="/"', 'href="./"').replace('href="/', 'href="').replace('src="/', 'src="')
    (OUT / f"{name}.html").write_text(html, encoding="utf-8")


# ---------- Start ----------
SERVICES = ["Handwäsche", "Innenreinigung", "Felgenreinigung", "Nassreinigung Sitze", "Kunststoff- &amp; Gummipflege", "Hochglanzpolitur", "Motorwäsche"]
TRACK = "".join(f"<li>{s}</li>" for s in SERVICES)


def tier(name, price, rows, top=False):
    lis = "".join(f"<li>{r}</li>" for r in rows)
    return f'''      <a class="tier{" tier--top" if top else ""}" href="/leistungen">
        <h3>{name}</h3>
        <p class="tier-price">{price}</p>
        <ul class="rows">{lis}</ul>
        <span class="more">Details {ARW}</span>
      </a>'''


HOME_SHOTS = [
    ("gt3.jpg", "Porsche 911 GT3", "Nach der kompletten Aufbereitung unter der Hexagon-Beleuchtung.", "Porsche 911 GT3 nach der Aufbereitung", 1152, 2048),
    ("g-klasse.jpg", "Mercedes G-Klasse", "Handwäsche, Lackpflege und Innenreinigung.", "Mercedes G-Klasse nach der Aufbereitung", 1536, 2048),
    ("911-cabrio.jpg", "Porsche 911 Cabrio", "Lack poliert und versiegelt, Verdeck gepflegt.", "Porsche 911 Cabrio nach der Aufbereitung", 1536, 2048),
]


def fig(s):
    return f'      <figure>{shot(*s)}<figcaption><p class="cap-title">{s[1]}</p></figcaption></figure>'


page("index", "Glanzhof Fahrzeugaufbereitung | Münchingen",
     "Fahrzeugaufbereitung von Hand in Münchingen: Handwäsche, Innenreinigung und Hochglanzpolitur. Pakete ab 99 €.",
     "/assets/hero-a.png", "/", f'''<section class="hero">
  <img class="hero-bg" src="/assets/hero-a.png" alt="Frisch aufbereiteter Porsche 911 GT3 in der Halle von Glanzhof" width="1344" height="752" fetchpriority="high">
  <div class="hero-overlay"></div>
  <div class="hero-inner wrap">
    <h1>Aufbereitung von Hand, Fahrzeug für Fahrzeug.</h1>
    <p class="hero-lede">Handwäsche, Innenreinigung und Hochglanzpolitur. Jedes Fahrzeug wird von Hand aufbereitet.</p>
    <div class="actions">
      <a class="btn btn--solid" href="/kontakt">Termin anfragen {ARW}</a>
      <a class="btn" href="/galerie">Vorher / Nachher {ARW}</a>
    </div>
    <dl class="hero-meta">
      <div><dt>Standort</dt><dd>Münchingen</dd></div>
      <div><dt>Pakete</dt><dd>ab 99 €</dd></div>
      <div><dt>Rückmeldung</dt><dd>innerhalb von 24 Stunden</dd></div>
    </dl>
  </div>
</section>

<div class="marquee">
  <ul class="marquee-track" aria-label="Leistungen">{TRACK}</ul>
  <ul class="marquee-track" aria-hidden="true">{TRACK}</ul>
</div>

<section class="section">
  <div class="wrap">
    <div class="head">
      <h2>Drei Stufen, ein Anspruch.</h2>
      <p>Jedes Paket gibt es für Kleinwagen, Mittelklasse und Oberklasse. Die angegebenen Preise gelten ab Kleinwagen.</p>
    </div>
    <div class="tiers">
{tier("Glanz Basic", "ab 99 €", ["Handwäsche", "Innenreinigung", "Felgenreinigung"])}
{tier("Glanz Boost", "ab 149 €", ["Alles aus Glanz Basic", "Nassreinigung Sitze", "Kunststoff- &amp; Gummipflege"])}
{tier("Glanz Premium", "ab 299 €", ["Alles aus Glanz Boost", "Hochglanzpolitur", "Motorwäsche"], top=True)}
    </div>
  </div>
</section>

<section class="section section--tight">
  <div class="wrap">
    <div class="head head--link">
      <h2>Aus der Halle.</h2>
      <a class="more" href="/galerie">Alle Arbeiten {ARW}</a>
    </div>
    <div class="gallery-3">
{chr(10).join(fig(s) for s in HOME_SHOTS)}
    </div>
  </div>
</section>

<section class="section section--alt">
  <div class="wrap">
    <div class="head">
      <h2>Vom Anruf zur Übergabe.</h2>
    </div>
    <ol class="steps">
      <li><span class="label">01 / 03</span><h3>Anfrage</h3><p>Sie nennen uns Paket, Fahrzeug und Wunschtermin. Wir melden uns innerhalb von 24 Stunden.</p></li>
      <li><span class="label">02 / 03</span><h3>Aufbereitung</h3><p>Handwäsche und Innenreinigung, auf Wunsch Politur und Motorwäsche.</p></li>
      <li><span class="label">03 / 03</span><h3>Übergabe</h3><p>Wir gehen das Fahrzeug gemeinsam durch. Erst dann ist die Arbeit fertig.</p></li>
    </ol>
  </div>
</section>

<section class="section">
  <div class="wrap split">
    <div>
      <h2>Geschult durch die SONAX Detailing Academy.</h2>
      <p>Von der richtigen Waschtechnik bis zur professionellen Lackpolitur. Das Wissen aus der Schulung wenden wir an jedem Fahrzeug an.</p>
      <div class="actions"><a class="more" href="/ueber-uns">Über den Betrieb {ARW}</a></div>
    </div>
    <div class="frame cert rv"><img src="/assets/zertifikat-sonax.jpg" alt="SONAX Basic Zertifikat für Christian Di Luca" width="1098" height="1433" loading="lazy" decoding="async"></div>
  </div>
</section>

<section class="section section--alt">
  <div class="wrap split">
    <h2>Bringen Sie Ihr Fahrzeug vorbei.</h2>
    <div>
      <p class="lede">Paket wählen, Wunschtermin nennen, Fahrzeug beschreiben. Wir melden uns innerhalb von 24 Stunden mit einer Bestätigung.</p>
      <div class="actions">
        <a class="btn btn--solid" href="tel:+4915906246105">+49 159 062 461 05 {ARW}</a>
        <a class="btn" href="/kontakt">Nachricht schreiben {ARW}</a>
      </div>
    </div>
  </div>
</section>
''')

# ---------- Leistungen ----------
CLASS_ROWS = [("klein", "Kleinwagen"), ("mittel", "Mittelklasse"), ("ober", "Oberklasse / SUV")]


def plan(no, name, prices, includes, top=False):
    rows = "".join(f'<li>{icon(i)}<span>{l}</span><strong>{p} €</strong></li>' for (i, l), p in zip(CLASS_ROWS, prices))
    inc = "".join(f"<li>{x}</li>" for x in includes)
    tag = f'Paket {no}'
    flag = '<span class="plan-flag">Empfohlen</span>' if top else ''
    q = name.replace(" ", "%20")
    return f'''      <article class="plan{" plan--top" if top else ""}">
        {flag}<div class="plan-head"><h2>{name}</h2><span class="label">{tag}</span></div>
        <ul class="prices">{rows}</ul>
        <ul class="includes">{inc}</ul>
        <a class="btn btn--block{" btn--solid" if top else ""}" href="/kontakt?paket={q}">{name} anfragen {ARW}</a>
      </article>'''


BASIC = ["Handwäsche", "Innenreinigung", "Felgenreinigung"]
BOOST = BASIC + ["Nassreinigung Sitze", "Kunststoff- &amp; Gummipflege"]
PREMIUM = BOOST + ["Hochglanzpolitur", "Motorwäsche"]

page("leistungen", "Leistungen & Pakete | Glanzhof Fahrzeugaufbereitung",
     "Glanz Basic, Glanz Boost und Glanz Premium – Aufbereitungspakete für Kleinwagen, Mittelklasse und Oberklasse.",
     "/assets/studio-wand.jpg", "/leistungen", f'''<section class="page-hero page-hero--image">
  <img class="hero-bg" src="/assets/studio-wand.jpg" alt="" width="3024" height="4032" fetchpriority="high">
  <div class="hero-overlay"></div>
  <div class="page-hero-inner wrap">
    {crumbs("Leistungen")}
    <h1>Drei Pakete, drei Fahrzeugklassen.</h1>
    <p>Der Preis richtet sich nach der Größe Ihres Fahrzeugs: Kleinwagen, Mittelklasse oder Oberklasse.</p>
    <ul class="classes">
      <li>{icon("klein", 22)}Kleinwagen</li>
      <li>{icon("mittel", 22)}Mittelklasse / Kombi</li>
      <li>{icon("ober", 22)}Oberklasse / SUV</li>
    </ul>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="plans">
{plan("01", "Glanz Basic", [99, 119, 139], BASIC)}
{plan("02", "Glanz Boost", [149, 169, 189], BOOST)}
{plan("03", "Glanz Premium", [299, 349, 399], PREMIUM, top=True)}
    </div>
    <p class="note">Die Preise gelten je Fahrzeugkategorie. Starke Verschmutzungen berechnen wir je nach Aufwand separat.</p>
  </div>
</section>

<section class="section section--alt">
  <div class="wrap split">
    <div>
      <h2>Motorräder und Sonderwünsche</h2>
      <p>Motorräder, Roller und andere Sonderfälle bereiten wir auf Anfrage auf. Weil der Aufwand hier sehr unterschiedlich ist, gibt es dafür keinen festen Paketpreis.</p>
      <p>Schreiben Sie uns in der Anfrage, um welches Fahrzeug es geht und was gemacht werden soll. Wir melden uns mit einem passenden Angebot.</p>
      <div class="actions"><a class="btn" href="/kontakt?paket=Individuelle%20Anfrage">Angebot anfragen {ARW}</a></div>
    </div>
    {shot("vespa.jpg", "Vespa 50", "Zweiräder bereiten wir auf Anfrage auf.", "Aufbereitete Vespa in der Halle", 1536, 2048, "r-43")}
  </div>
</section>
''')

# ---------- Galerie ----------
COMPARE = [
    ("ba-tuergriff.jpg", "Lackpolitur", "Waschkratzer und Hologramme entfernt, Lack versiegelt. Links der Zustand bei der Annahme, rechts nach der Politur.", "Lack an der Fahrertür vor und nach der Politur", "Waschkratzer und Hologramme entfernt, Lack versiegelt"),
    ("ba-felge.jpg", "Felgenreinigung", "Bremsstaub und Flugrost gelöst, Felgenrand aufpoliert.", "Mercedes Felge vor und nach der Reinigung", "Bremsstaub und Flugrost gelöst, Felgenrand aufpoliert"),
    ("ba-innenraum.jpg", "Innenreinigung", "Sitze, Teppich und Einstiege gründlich gereinigt.", "Innenraum eines Kleinwagens vor und nach der Reinigung", "Sitze, Teppich und Einstiege gründlich gereinigt"),
]
RESULTS = HOME_SHOTS[:0] + [
    ("gt3.jpg", "Porsche 911 GT3", "Nach der kompletten Aufbereitung unter der Hexagon-Beleuchtung.", "Porsche 911 GT3", 1152, 2048),
    ("g-klasse.jpg", "Mercedes G-Klasse", "Handwäsche, Lackpflege und Innenreinigung.", "Mercedes G-Klasse", 1536, 2048),
    ("911-cabrio.jpg", "Porsche 911 Cabrio", "Lack poliert und versiegelt, Verdeck gepflegt.", "Porsche 911 Cabrio", 1536, 2048),
    ("mercedes-haube.jpg", "Hochglanzpolitur", "Motorhaube nach der Politur, klare Spiegelung im Lack.", "Polierte Motorhaube mit klarer Spiegelung", 1152, 2048),
    ("panamera.jpg", "Porsche Panamera", "Außenaufbereitung mit Hochglanzpolitur.", "Porsche Panamera", 1536, 2048),
    ("macan.jpg", "Porsche Macan", "Aufbereitung innen und außen.", "Porsche Macan", 1152, 2048),
    ("vespa.jpg", "Vespa 50", "Zweiräder bereiten wir auf Anfrage auf.", "Vespa 50 nach der Aufbereitung", 1536, 2048),
    ("audi-cockpit.jpg", "Audi Cockpit", "Armaturen, Displays und Mittelkonsole gereinigt und gepflegt.", "Audi Cockpit nach der Innenreinigung", 1536, 2048),
    ("audi-tuer.jpg", "Audi Einstieg", "Türverkleidung, Einstiege und Rücksitze gereinigt.", "Audi Einstieg und Rücksitze", 1536, 2048),
    ("audi-felge.jpg", "Audi Felge", "Felge tiefengereinigt und versiegelt.", "Audi Felge nach der Reinigung", 1536, 2048),
    ("alcantara.jpg", "Alcantara Rücksitzbank", "Nassreinigung der Polster, Fasern wieder aufgerichtet.", "Alcantara Rücksitzbank nach der Nassreinigung", 1152, 2048),
]


def compare(c, i):
    src, title, cap, alt, short = c
    return f'''      <figure>
        <div class="compare">
          {shot(src, title, cap, alt, 2048, 2048, "r-11", lazy=i > 0)}
          <span class="tag tag--before">Vorher</span><span class="tag tag--after">Nachher</span>
        </div>
        <figcaption><h2>{title}</h2><p>{short}</p></figcaption>
      </figure>'''


page("galerie", "Galerie – Vorher / Nachher | Glanzhof Fahrzeugaufbereitung",
     "Ergebnisse aus der Halle in Münchingen: Lackpolitur, Innenreinigung und Felgenaufbereitung im Vorher-Nachher-Vergleich.",
     "/assets/studio-wand.jpg", "/galerie", f'''<section class="page-hero">
  <div class="page-hero-inner wrap">
    {crumbs("Galerie")}
    <h1>Den Unterschied sieht man erst im Vergleich.</h1>
    <p>Echte Aufnahmen aus unserer Halle. Links jeweils der Zustand bei der Annahme, rechts nach der Aufbereitung. Bild anklicken für die große Ansicht.</p>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="compare-grid">
{chr(10).join(compare(c, i) for i, c in enumerate(COMPARE))}
    </div>
  </div>
</section>

<section class="section section--alt">
  <div class="wrap">
    <div class="head">
      <h2>Fahrzeuge nach der Übergabe.</h2>
    </div>
    <div class="gallery">
{chr(10).join(fig(s) for s in RESULTS)}
    </div>
  </div>
</section>
''')

# ---------- Über uns ----------
page("ueber-uns", "Über uns | Glanzhof Fahrzeugaufbereitung",
     "Christian Di Luca, geschult durch die SONAX Detailing Academy. Jedes Fahrzeug wird von Hand aufbereitet.",
     "/assets/studio-wand.jpg", "/ueber-uns", f'''<section class="page-hero">
  <div class="page-hero-inner wrap about">
    {shot("inhaber.jpg", "Christian Di Luca", "Inhaber von Glanzhof Fahrzeugaufbereitung.", "Christian Di Luca, Inhaber von Glanzhof Fahrzeugaufbereitung", 1086, 1448, "r-34", lazy=False)}
    <div>
      {crumbs("Über uns")}
      <h1>Aufbereitung mit Anspruch</h1>
      <p>Glanzhof Fahrzeugaufbereitung wird von Christian Di Luca in Münchingen geführt. Jedes Fahrzeug wird persönlich angenommen, begutachtet und von Hand aufbereitet: von der Handwäsche über die Innenreinigung bis zur Hochglanzpolitur.</p>
      <p>Die Aufbereitung richtet sich nach dem Fahrzeug und seinem Zustand, ob Kleinwagen, Limousine, Coupé oder SUV.</p>
      <p class="signature">Christian Di Luca · Inhaber</p>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="head">
      <h2>Eigene Halle, volles Licht.</h2>
      <p>Unter der Hexagon-Beleuchtung wird jeder Kratzer sichtbar. Genau dafür ist sie da: was man nicht sieht, kann man nicht korrigieren.</p>
    </div>
    {shot("studio-wand.jpg", "Arbeitsbereich", "Pflegemittel, Maschinen und Werkzeug an der Wand.", "Arbeitsbereich mit Pflegemitteln und Werkzeug", 3024, 4032, "r-wide")}
  </div>
</section>

<section class="section section--alt">
  <div class="wrap split">
    <div>
      <h2>SONAX Detailing Academy</h2>
      <p>Unser Fachwissen ist durch die SONAX Detailing Academy geschult und zertifiziert, von der richtigen Waschtechnik bis zur professionellen Lackpolitur.</p>
      <p class="note">SONAX Basic Seminar, abgeschlossen am 05.02.2025.</p>
    </div>
    <a class="shot cert rv" href="/assets/zertifikat-sonax.jpg" data-zoom data-title="SONAX Basic Zertifikat" data-caption="SONAX Basic Seminar, abgeschlossen am 05.02.2025."><img src="/assets/zertifikat-sonax.jpg" alt="SONAX Basic Zertifikat für Christian Di Luca" width="1098" height="1433" loading="lazy" decoding="async"></a>
  </div>
</section>

<section class="section">
  <div class="wrap band">
    <div>
      <h2>Überzeugen Sie sich selbst</h2>
      <p>Fragen Sie einen Termin an. Wir melden uns kurzfristig mit einer Bestätigung.</p>
    </div>
    <a class="btn btn--solid" href="/kontakt">Termin anfragen {ARW}</a>
  </div>
</section>
''')

# ---------- Kontakt ----------
page("kontakt", "Kontakt & Terminanfrage | Glanzhof Fahrzeugaufbereitung",
     "Termin anfragen: Hintere Gasse 1, 70825 Münchingen. Rückmeldung innerhalb von 24 Stunden.",
     "/assets/studio-wand.jpg", "/kontakt", f'''<section class="page-hero">
  <div class="page-hero-inner wrap">
    {crumbs("Kontakt")}
    <h1>Termin anfragen, Fahrzeug beschreiben.</h1>
    <p>Paket wählen, Wunschtermin nennen und das Fahrzeug kurz beschreiben. Die Anfrage öffnet sich als fertige E-Mail an uns.</p>
  </div>
</section>

<section class="section">
  <div class="wrap contact">
    <form class="form" data-anfrage action="mailto:info@glanzhof.de" method="post" enctype="text/plain">
      <div class="form-row">
        <label class="field"><span>Name</span><input class="input" name="name" type="text" required autocomplete="name" placeholder="Ihr Name"></label>
        <label class="field"><span>E-Mail oder Telefon</span><input class="input" name="kontakt" type="text" required placeholder="Für die Rückmeldung"></label>
      </div>
      <div class="form-row">
        <label class="field"><span>Paket</span>
          <select class="input" name="paket">
            <option value="Glanz Basic">Glanz Basic (ab 99 €)</option>
            <option value="Glanz Boost">Glanz Boost (ab 149 €)</option>
            <option value="Glanz Premium">Glanz Premium (ab 299 €)</option>
            <option value="Noch unentschieden">Noch unentschieden, bitte beraten</option>
            <option value="Individuelle Anfrage">Individuelle Anfrage (Motorrad, Sonderwunsch)</option>
          </select>
        </label>
        <label class="field"><span>Fahrzeugkategorie</span>
          <select class="input" name="klasse">
            <option value="Kleinwagen">Kleinwagen</option>
            <option value="Mittelklasse / Kombi">Mittelklasse (Limousine, Coupé, Kombi)</option>
            <option value="Oberklasse / SUV">Oberklasse / SUV</option>
            <option value="Motorrad / Roller">Motorrad / Roller (auf Anfrage)</option>
          </select>
        </label>
      </div>
      <label class="field"><span>Wunschtermin</span><input class="input" name="termin" type="date"></label>
      <label class="field"><span>Ihr Fahrzeug &amp; Anmerkungen</span><textarea class="input" name="fahrzeug" rows="4" placeholder="z. B. BMW 3er Touring, Innenraum stark verschmutzt, Tierhaare. Bei Motorrädern oder Sonderwünschen bitte kurz beschreiben, was gemacht werden soll."></textarea></label>
      <button class="btn btn--solid btn--block" type="submit">Anfrage per E-Mail senden {ARW}</button>
      <p class="form-hint">Es öffnet sich Ihr E-Mail-Programm mit der fertigen Anfrage an info@glanzhof.de. Nichts wird automatisch versendet.</p>
    </form>

    <aside>
      <dl class="facts">
        <div><dt>Inhaber</dt><dd>Christian Di Luca</dd></div>
        <div><dt>Telefon</dt><dd><a class="text-link" href="tel:+4915906246105">+49 159 062 461 05</a></dd></div>
        <div><dt>Adresse</dt><dd>Hintere Gasse 1, 70825 Münchingen</dd></div>
        <div><dt>E-Mail</dt><dd><a class="text-link" href="mailto:info@glanzhof.de">info@glanzhof.de</a></dd></div>
      </dl>
      <div class="aside-note">
        <h2>Zertifiziert</h2>
        <p>Durch die SONAX Detailing Academy geschultes Fachwissen.</p>
      </div>
    </aside>
  </div>
</section>
''')

# ---------- Rechtstexte ----------
TEL = '<a class="text-link" href="tel:+4915906246105">+49 159 062 461 05</a>'
MAILTO = '<a class="text-link" href="mailto:info@glanzhof.de">info@glanzhof.de</a>'


def legal(name, title, desc, h1, sections, note):
    body = "\n".join(f'      <section><h2>{h}</h2><p>{p}</p></section>' for h, p in sections)
    page(name, title, desc, "/assets/studio-wand.jpg", "", f'''<section class="page-hero">
  <div class="page-hero-inner wrap">
    {crumbs(h1)}
    <h1>{h1}</h1>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="prose">
{body}
      <p class="note">{note}</p>
    </div>
  </div>
</section>
''')


legal("impressum", "Impressum | Glanzhof Fahrzeugaufbereitung", "Impressum und Anbieterkennzeichnung der Glanzhof Fahrzeugaufbereitung.", "Impressum", [
    ("Angaben gemäß § 5 DDG", "Glanzhof Fahrzeugaufbereitung<br>Christian Di Luca<br>Hintere Gasse 1<br>70825 Münchingen"),
    ("Kontakt", f"Telefon: {TEL}<br>E-Mail: {MAILTO}"),
    ("Verantwortlich für den Inhalt", "Christian Di Luca, Adresse wie oben."),
    ("Umsatzsteuer", "Umsatzsteuer-Identifikationsnummer gemäß § 27a UStG: bitte hier ergänzen."),
    ("Streitschlichtung", "Wir sind nicht verpflichtet und nicht bereit, an einem Streitbeilegungsverfahren vor einer Verbraucherschlichtungsstelle teilzunehmen."),
    ("Bildnachweis", "Die Fahrzeug- und Hallenaufnahmen sind eigene Fotos. Das Titelbild der Startseite ist eine digital erstellte Darstellung unserer Halle."),
], "Dieser Text ist eine Vorlage und keine Rechtsberatung. Bitte vor der Veröffentlichung prüfen und die offenen Angaben ergänzen.")

legal("datenschutz", "Datenschutz | Glanzhof Fahrzeugaufbereitung", "Datenschutzerklärung der Glanzhof Fahrzeugaufbereitung.", "Datenschutz", [
    ("Verantwortlicher", f"Christian Di Luca, Glanzhof Fahrzeugaufbereitung, Hintere Gasse 1, 70825 Münchingen, {MAILTO}"),
    ("Kontaktformular", "Das Formular auf der Kontaktseite speichert keine Daten auf dieser Website. Ihre Eingaben werden nur in eine E-Mail übertragen, die sich in Ihrem eigenen E-Mail-Programm öffnet. Erst wenn Sie diese Mail absenden, erhalten wir Ihre Angaben und verarbeiten sie zur Bearbeitung der Anfrage (Art. 6 Abs. 1 lit. b DSGVO)."),
    ("Server-Protokolle", "Beim Aufruf der Seite erhebt der Hosting-Anbieter technisch notwendige Zugriffsdaten wie IP-Adresse, Zeitpunkt und aufgerufene Datei. Diese Daten sind für den Betrieb und die Sicherheit der Website erforderlich (Art. 6 Abs. 1 lit. f DSGVO)."),
    ("Cookies und Analyse", "Diese Website setzt keine Cookies zu Werbe- oder Analysezwecken und nutzt keine Tracking-Dienste."),
    ("Speicherdauer", "Anfragen bewahren wir so lange auf, wie es zur Bearbeitung und für gesetzliche Aufbewahrungsfristen nötig ist, danach werden sie gelöscht."),
    ("Ihre Rechte", f"Sie haben das Recht auf Auskunft, Berichtigung, Löschung, Einschränkung der Verarbeitung, Datenübertragbarkeit und Widerspruch. Außerdem können Sie sich bei der zuständigen Aufsichtsbehörde beschweren. Für alle Anliegen genügt eine Nachricht an {MAILTO}."),
], "Dieser Text ist eine Vorlage und keine Rechtsberatung. Bitte vor der Veröffentlichung prüfen und an Ihren Hosting-Anbieter anpassen.")

print("ok")
