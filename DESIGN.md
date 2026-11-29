---
name: Glanzhof Fahrzeugaufbereitung
description: Die Halle bei Nacht. Dunkles Marineblau, Haarlinien, leichte Serifen, das Licht kommt von den Fotos.
colors:
  bg: "#0a121c"
  bg-2: "#0f1a28"
  surface: "#152334"
  surface-hover: "#1a2b40"
  ink: "#e8edf3"
  ink-dim: "#a9b6c6"
  ink-muted: "#8292a6"
  accent: "#8db3de"
  accent-2: "#c3d8ef"
  line: "rgba(232, 237, 243, 0.12)"
  line-strong: "rgba(232, 237, 243, 0.26)"
  veil: "rgba(6, 11, 18, 0.96)"
typography:
  display:
    fontFamily: "'Cormorant Garamond', 'EB Garamond', Georgia, serif"
    fontSize: "clamp(44px, 7vw, 96px)"
    fontWeight: 300
    lineHeight: 1
    letterSpacing: "-0.01em"
  headline:
    fontFamily: "'Cormorant Garamond', 'EB Garamond', Georgia, serif"
    fontSize: "clamp(34px, 4.2vw, 68px)"
    fontWeight: 300
    lineHeight: 1.04
    letterSpacing: "-0.01em"
  title:
    fontFamily: "'Cormorant Garamond', 'EB Garamond', Georgia, serif"
    fontSize: "clamp(24px, 2vw, 30px)"
    fontWeight: 400
    lineHeight: 1.15
    letterSpacing: "-0.01em"
  figure:
    fontFamily: "'Cormorant Garamond', 'EB Garamond', Georgia, serif"
    fontSize: "clamp(44px, 4.4vw, 68px)"
    fontWeight: 300
    lineHeight: 1
    fontFeature: "'lnum'"
  lede:
    fontFamily: "'Cormorant Garamond', 'EB Garamond', Georgia, serif"
    fontSize: "clamp(20px, 1.7vw, 24px)"
    fontWeight: 400
    lineHeight: 1.38
  body:
    fontFamily: "'Manrope', system-ui, -apple-system, 'Segoe UI', sans-serif"
    fontSize: "16px"
    fontWeight: 400
    lineHeight: 1.6
  label:
    fontFamily: "'Manrope', system-ui, -apple-system, 'Segoe UI', sans-serif"
    fontSize: "11px"
    fontWeight: 500
    lineHeight: 1.6
    letterSpacing: "0.22em"
  action:
    fontFamily: "'Manrope', system-ui, -apple-system, 'Segoe UI', sans-serif"
    fontSize: "12px"
    fontWeight: 500
    lineHeight: 1.2
    letterSpacing: "0.2em"
rounded:
  none: "0px"
spacing:
  gutter: "clamp(20px, 4vw, 64px)"
  section: "clamp(72px, 9vw, 140px)"
  grid-gap: "clamp(14px, 1.8vw, 28px)"
  head-gap: "clamp(40px, 5vw, 72px)"
  field-gap: "26px"
  row: "12px"
components:
  button:
    backgroundColor: "transparent"
    textColor: "{colors.ink}"
    typography: "{typography.action}"
    rounded: "{rounded.none}"
    padding: "17px 28px"
  button-hover:
    backgroundColor: "{colors.accent}"
    textColor: "{colors.bg}"
  button-solid:
    backgroundColor: "{colors.accent}"
    textColor: "{colors.bg}"
    typography: "{typography.action}"
    rounded: "{rounded.none}"
    padding: "17px 28px"
  button-solid-hover:
    backgroundColor: "{colors.accent-2}"
    textColor: "{colors.bg}"
  button-small:
    backgroundColor: "transparent"
    textColor: "{colors.ink}"
    rounded: "{rounded.none}"
    padding: "12px 18px"
  more-link:
    backgroundColor: "transparent"
    textColor: "{colors.ink}"
    typography: "{typography.action}"
    padding: "0 0 6px"
  more-link-hover:
    textColor: "{colors.accent-2}"
  nav-link:
    textColor: "{colors.ink}"
    rounded: "{rounded.none}"
    padding: "8px 0"
  input:
    backgroundColor: "rgba(232, 237, 243, 0.03)"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.none}"
    padding: "14px 16px"
    height: "52px"
  input-focus:
    backgroundColor: "rgba(141, 179, 222, 0.07)"
    textColor: "{colors.ink}"
  plan:
    backgroundColor: "transparent"
    textColor: "{colors.ink}"
    rounded: "{rounded.none}"
    padding: "clamp(30px, 3.2vw, 48px) clamp(22px, 2.8vw, 40px)"
  plan-hover:
    backgroundColor: "{colors.bg-2}"
  plan-top:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
  plan-top-hover:
    backgroundColor: "{colors.surface-hover}"
  tag-before:
    backgroundColor: "rgba(10, 18, 28, 0.84)"
    textColor: "{colors.ink}"
    rounded: "{rounded.none}"
    padding: "6px 12px"
  tag-after:
    backgroundColor: "{colors.accent}"
    textColor: "{colors.bg}"
    rounded: "{rounded.none}"
    padding: "6px 12px"
  lightbox-button:
    backgroundColor: "rgba(10, 18, 28, 0.6)"
    textColor: "{colors.ink}"
    rounded: "{rounded.none}"
    size: "50px"
  lightbox-button-hover:
    backgroundColor: "{colors.accent}"
    textColor: "{colors.bg}"
---

# Design System: Glanzhof Fahrzeugaufbereitung

## Overview

**Creative North Star: "Die Halle bei Nacht"**

Die Seite ist so dunkel wie der Raum, in dem gearbeitet wird, und das Licht kommt von den Fotos. Der Grund ist tiefes Marineblau in drei eng gestaffelten Stufen, der Text kühles Weiß, und ein einziges helles Stahlblau aus dem Logo markiert alles, was sich anklicken oder hervorheben lässt. Vorlage für den Stil ist die vom Inhaber genannte Referenz mak-garten.de, übersetzt von Grün in Marineblau: große, leichte Serifen-Überschriften, gesperrte Versalien für alles Funktionale, viel Abstand.

Flächen werden nicht in Kästen gepackt. Die Seite gliedert sich über Haarlinien in zwei Stärken und über einen kaum merklichen Tonwechsel zwischen den Abschnitten. Es gibt keine Rundungen und keine weichen Schatten. Preise, Fakten und Listen stehen als Zeilen zwischen Linien, nicht als Karten. Bilder sind die hellsten Flächen der Seite und bekommen die großzügigsten Formate.

Bewegung ist langsam und gerichtet: Füllungen steigen von unten auf, Bilder öffnen sich per Beschnitt von unten, der Hero tritt gestaffelt auf. Text ist immer sichtbar und wird nie eingeblendet. Die Welt ersetzt eine frühere helle Fassung mit runden weißen Karten und Pillen-Buttons; diese ist ausdrücklich verworfen.

**Key Characteristics:**
- Dunkles Marineblau in drei Stufen, nur ein Farbmodus (`color-scheme: dark`)
- Ein Akzent: helles Stahlblau, mit einer helleren Stufe für Hover
- Cormorant Garamond leicht und groß, Satzschreibweise mit Punkt am Ende
- Manrope für Fließtext und gesperrte Versalien-Labels
- Haarlinien statt Kästen, Eckenradius überall 0
- Buttons als Rahmen mit von unten aufsteigender Füllung
- Fotos als Lichtquelle, mit festen Seitenverhältnissen

## Colors

Eine kühle, fast monochrome Palette: drei dunkle Blautöne für den Raum, drei kühle Weißtöne für Text, ein Stahlblau als einzige Farbe.

### Primary
- **Stahlblau** (`accent`): Der einzige Akzent, aus dem Logo. Füllt den Hauptbutton, die aufsteigende Hover-Füllung, das „Nachher“-Etikett und die „Empfohlen“-Marke; als Linie unter aktiven Navigationspunkten, als Strich vor enthaltenen Leistungen, als Farbe der Fahrzeug-Icons, der Fußzeilen-Überschriften, des Fokusrahmens und der Textauswahl. Text auf Stahlblau steht immer in `bg`.
- **Helles Stahlblau** (`accent-2`): Nur Zustandsfarbe. Hover-Füllung des gefüllten Buttons und Hover-Farbe von Textlinks.

### Neutral
- **Nachtblau** (`bg`): Grundfläche der Seite und Textfarbe auf Akzentflächen.
- **Hallenblau** (`bg-2`): Wechselabschnitte, Fußzeile, mobiles Menü, Hover-Ton von Paketspalten.
- **Schieferblau** (`surface`): Hervorgehobene Paketspalte und Platzhalter hinter Bildern, solange sie laden.
- **Schieferblau hell** (`surface-hover`): Hover-Ton der hervorgehobenen Paketspalte. Im Stylesheet als fester Wert geführt, nicht als Custom Property.
- **Kühles Weiß** (`ink`): Überschriften, Preise, Button-Text, Eingaben.
- **Gedämpftes Weiß** (`ink-dim`): Fließtext, Listenzeilen, Feldbeschriftungen.
- **Stahlgrau** (`ink-muted`): Kleine Labels, Hinweise, Platzhalter, nicht enthaltene Leistungen.
- **Haarlinie** (`line`): Trennlinien zwischen Zeilen, Spalten und Abschnitten.
- **Starke Haarlinie** (`line-strong`): Rahmen von Buttons und Feldern, Oberkante von Tabellen und Schritten, Unterstrich von Textlinks.
- **Schleier** (`veil`): Hintergrund der Bildansicht. Fotos tragen außerdem Verläufe aus `bg` mit wechselnder Deckkraft, damit Text darauf lesbar bleibt.

### Named Rules
**Die Ein-Akzent-Regel.** Stahlblau ist die einzige Farbe. Eine gefüllte Stahlblau-Fläche gibt es pro Ansicht für die Hauptaktion und für das, was ausdrücklich hervorgehoben wird (Nachher, Empfohlen). Alles andere ist Linie, Strich oder Textfarbe.

**Die Licht-kommt-vom-Foto-Regel.** Keine Fläche der Oberfläche ist heller als `surface`. Helligkeit gehört den Bildern.

## Typography

**Display Font:** Cormorant Garamond (mit EB Garamond, Georgia, serif), variabel 300 bis 500, normal und kursiv
**Body Font:** Manrope (mit system-ui, -apple-system, Segoe UI, sans-serif), variabel 300 bis 600
**Label Font:** Manrope, gesperrt in Versalien

Beide Schriften liegen selbst gehostet als WOFF2 in `assets/fonts/`; es wird kein externer Schriftdienst geladen.

**Character:** Eine leichte, hohe Antiqua für alles, was gelesen und geglaubt werden soll, gegen eine nüchterne Grotesk für alles, was bedient wird. Der Kontrast entsteht durch Größe und Gewicht, nicht durch Farbe.

### Hierarchy
- **Display** (300, clamp 44 bis 96 px, Zeilenhöhe 1): Die eine Hauptüberschrift je Seite. Im Hero höchstens 15 Zeichen je Zeile, auf Unterseiten bis 92 px und 17 Zeichen, auf Kontakt und Rechtsseiten kompakt bis 64 px.
- **Headline** (300, clamp 34 bis 68 px, Zeilenhöhe 1,04): Abschnittsüberschriften, höchstens 15 bis 17 Zeichen je Zeile.
- **Title** (400, clamp 24 bis 30 px, Zeilenhöhe 1,15): Paketnamen, Schritte, Bildunterschriften (dort 22 px).
- **Figure** (300, clamp 44 bis 68 px, Zeilenhöhe 1, Versalziffern): Preise in der Paketübersicht. In Preiszeilen 32 px in 400 mit Tabellenziffern, in der Faktenzeile des Hero 22 bis 28 px.
- **Lede** (400 kursiv, clamp 20 bis 24 px, Zeilenhöhe 1,38): Ein einleitender Satz in Serifen-Kursiv, in `ink`.
- **Body** (400, 16 px, Zeilenhöhe 1,6; 15 px unter 640 px): Fließtext in `ink-dim`, höchstens 62 Zeichen je Zeile. Einleitungen 17 bis 18 px, Hinweise 13 bis 14 px.
- **Label** (500, 11 px, Sperrung 0,22em, Versalien): Begriffe in Faktenlisten, Feldbeschriftungen, Fußzeilen-Überschriften, Etiketten auf Bildern.
- **Action** (500, 12 px, Sperrung 0,2em, Versalien): Buttons und Pfeil-Links. Navigation 12 px mit 0,16em, kleiner Button 11 px mit 0,18em.

### Named Rules
**Die Satzschreibweise-Regel.** Überschriften sind Sätze: Großschreibung wie im Fließtext, leichtes Gewicht, gern mit Punkt am Ende. Versalien und Sperrung gehören allein Manrope in 11 bis 12 px.

**Die Versalziffern-Regel.** Zahlen stehen überall als Versalziffern (`lining-nums`), in Preiszeilen zusätzlich als Tabellenziffern. Cormorants Mediävalziffern erscheinen nirgends.

## Layout

Alle Inhalte sitzen in einem zentrierten Rahmen von höchstens 1440 px mit fließendem Seitenrand (`gutter`, 20 bis 64 px). Abschnitte haben oben und unten denselben fließenden Abstand (`section`, 72 bis 140 px); jeder zweite inhaltliche Block darf als Wechselabschnitt in `bg-2` mit Haarlinie oben und unten stehen.

Die Raster sind bewusst ungleich: Abschnittsköpfe teilen sich 1 zu 1,1 (Überschrift links unten, Text rechts), zweispaltige Abschnitte 1,1 zu 0,9, das Kontaktformular 7 zu 4, die Fußzeile 1,5 / 1 / 1,2 / 1. Dreiergruppen (Pakete, Schritte, Vergleiche, Bildreihe) sind gleich breit. Paketspalten haben keinen Abstand untereinander, sondern eine Haarlinie; Bildraster haben 14 bis 28 px Abstand.

Bilder stehen in festen Seitenverhältnissen: 3:4 für Fahrzeuge, 1:1 für Vorher-Nachher, 4:3 und 3:2 für Querformate, 16:10 für doppelt breite Galeriefelder.

Umbrüche: Unter 1100 px wird die Galerie dreispaltig, die Paketspalten stapeln sich (höchstens 640 px breit), Vergleiche zweispaltig, Fußzeile zweispaltig. Unter 900 px werden alle zweispaltigen Raster einspaltig und die Navigation zum Seitenmenü. Unter 640 px laufen Buttons in Aktionsgruppen auf volle Breite, Bildraster werden zweispaltig mit einem vollbreiten ersten Bild, Formularzeilen und Fußzeile einspaltig.

Der Hero der Startseite füllt die Ansicht (höchstens 980 px hoch), Inhalt unten links, abgeschlossen von einer starken Haarlinie mit drei Fakten. Unterseiten beginnen mit einem Seitenkopf: mit Bild (68vh), ohne Bild, oder kompakt für Kontakt und Rechtsseiten. Die Navigation liegt fest über dem Inhalt.

## Elevation & Depth

Das System ist flach. Tiefe entsteht durch drei Tonstufen (`bg`, `bg-2`, `surface`) und durch Haarlinien, nicht durch Schatten. Es gibt keinen weichen Schlagschatten an irgendeinem Element. `box-shadow` wird nur als ein Pixel starke Linie eingesetzt.

### Shadow Vocabulary
- **Navigationslinie** (`box-shadow: 0 1px 0 var(--line)`): Unterkante der Navigation, sobald gescrollt wurde.
- **Akzentkante** (`box-shadow: inset 0 1px 0 var(--accent)`): Oberkante der hervorgehobenen Paketspalte.
- **Textschleier** (`text-shadow: 0 1px 14px rgba(6,11,18,.7)`): Nur auf Navigationspunkten, damit sie über dem Hero-Bild lesbar bleiben.

Über Fotos liegen Verläufe aus `bg`: im Hero von unten und von links, in Seitenköpfen von unten bis in den Seitengrund. Die Navigation trägt einen nach unten auslaufenden Verlauf und nach dem Scrollen eine fast deckende Fläche mit 12 px Weichzeichnung dahinter.

### Named Rules
**Die Haarlinien-Regel.** Was getrennt werden muss, bekommt eine 1 px starke Linie in `line` oder `line-strong`, keinen Kasten und keinen Schatten. Die starke Linie eröffnet eine Gruppe, die schwache trennt ihre Zeilen.

## Shapes

Alles ist rechtwinklig: Eckenradius 0 an Buttons, Feldern, Bildern, Etiketten und Menüs. Rahmen sind 1 px stark. Bilder werden hart beschnitten und füllen ihr Format. Die wenigen Zeichen der Oberfläche sind dünn gezeichnete Linien: ein 22 px langer Pfeil mit 1,1 px Strich, der die Textfarbe übernimmt; drei Fahrzeug-Icons als Inline-SVG mit 1,3 px Strich in Stahlblau; ein 14 px langer Strich vor enthaltenen Leistungen; eine auf die Spitze gestellte 9 px große Raute als Trenner im Laufband; Kreuz und Menüstriche in 1,5 px.

## Components

Bewegung folgt einer Kurve, `cubic-bezier(.2, .7, .2, 1)`, mit 0,3 bis 0,5 s für Zustände und 1,2 bis 1,3 s für Bilder. Bei `prefers-reduced-motion` entfallen Animationen, Bilder sind sofort unbeschnitten sichtbar und das Laufband wird von Hand scrollbar.

### Buttons
Ruhig und rechtwinklig; die Füllung kommt erst mit der Berührung.
- **Shape:** Rechteck ohne Rundung (0), Rahmen 1 px in `line-strong`, Innenabstand 17 × 28 px. Text in Versalien (Action), rechts der gezeichnete Pfeil.
- **Standard (Rahmen):** Transparent mit Text in `ink`. Für Zweitaktionen und Paketanfragen.
- **Hover / Focus:** Eine Stahlblau-Füllung steigt in 0,5 s von unten auf, Text wechselt auf `bg`, Rahmen auf `accent`, der Pfeil rückt 6 px nach rechts. Beim Drücken sinkt der Button um 1 px.
- **Gefüllt:** Stahlblau mit Text in `bg`, für die Hauptaktion. Beim Hover steigt `accent-2` von unten auf.
- **Klein:** 12 × 18 px, 11 px Schrift, nur in der Navigation. **Volle Breite:** in Paketspalten, im Formular und mobil in Aktionsgruppen.
- **Pfeil-Link:** Dieselbe Versalienschrift ohne Rahmen, 6 px über einer Linie in `line-strong`, mit Pfeil. Hover: Linie in `accent`, Text in `accent-2`, Pfeil 6 px nach rechts. Für „mehr davon“-Verweise.
- **Textlink:** Im Fließtext `ink` mit 1 px Unterstrich in `line-strong`, Hover wie Pfeil-Link.

### Paketspalten
Die Preisdarstellung, auf der Startseite als ganze verlinkte Spalte, auf der Leistungsseite ausführlich.
- **Corner Style:** 0.
- **Background:** Transparent; Hover `bg-2`. Die hervorgehobene Spalte steht in `surface` mit Akzentkante oben, Hover `surface-hover`.
- **Shadow Strategy:** Keine, siehe Elevation.
- **Border:** Gruppe oben `line-strong`, unten `line`; zwischen den Spalten eine senkrechte Haarlinie, gestapelt eine waagrechte.
- **Internal Padding:** 28 bis 48 px vertikal, 22 bis 40 px horizontal.
- **Inhalt:** Paketname in Title bzw. 30 bis 40 px, Preise als Zeilen zwischen Haarlinien (Icon, Fahrzeugklasse, Preis rechts in Serifen), enthaltene Leistungen mit Akzentstrich, nicht enthaltene durchgestrichen in `ink-muted` mit unsichtbarem Zusatz „Nicht enthalten:“ für Screenreader. Die Marke „Empfohlen“ sitzt als gefülltes Stahlblau-Etikett bündig oben rechts.

### Zeilenlisten
Fakten, Leistungen, Kontaktdaten und Schritte stehen als Zeilen mit Haarlinie oben und einer abschließenden Linie unten (12 bis 16 px Innenabstand). Faktenpaare setzen den Begriff als Label und den Wert darunter in `ink`; im Hero steht der Wert in Serifen.

### Inputs / Fields
- **Style:** Rechteck ohne Rundung, 1 px `line-strong`, kaum sichtbare helle Füllung (3 % Weiß), mindestens 52 px hoch, 16 px Schrift. Beschriftung darüber als Label in `ink-dim`, 10 px Abstand. Auswahlfelder tragen einen gezeichneten Stahlblau-Winkel rechts.
- **Hover:** Rahmen heller (42 % Weiß).
- **Focus:** Rahmen in `accent`, Füllung in 7 % Stahlblau; der globale Fokusrahmen entfällt hier zugunsten des Rahmenwechsels.
- **Hinweis:** Darunter 13 px in `ink-muted`.

### Navigation
- **Style:** Fest am oberen Rand über dem Inhalt, Logo in Weiß links (58 px hoch), fünf Punkte in Versalien 12 px mit 0,16em, rechts der kleine Rahmen-Button „Termin anfragen“.
- **Zustände:** Punkte ruhen bei 82 % Deckkraft; Hover und aktive Seite volle Deckkraft mit einer Stahlblau-Linie, die von links einläuft und nach rechts ausläuft. Nach 40 px Scrollweg wird die Leiste flacher (Logo 46 px), fast deckend, mit Weichzeichnung dahinter und Haarlinie unten.
- **Mobil (unter 900 px):** Ein quadratischer 46 px großer Rahmen-Button mit drei Strichen, der sich zum Kreuz dreht. Das Menü fährt als Seitenfläche in `bg-2` von rechts ein (höchstens 340 px), Punkte 15 px mit Haarlinie darunter, aktive Seite in `accent`, darunter der gefüllte Button. Schließt mit Escape, Klick daneben und beim Wechsel auf breite Ansicht.

### Bilder und Bildansicht
- **Bildfeld:** Festes Seitenverhältnis, Platzhalter in `surface`, Bild formatfüllend. Hover und Fokus vergrößern das Bild in 1,2 s auf 105 %. Unterschrift darunter: Titel in Serifen 22 px, Text 14 px.
- **Auftritt:** Bilder öffnen sich beim Scrollen einmalig per Beschnitt von unten in 1,3 s. Nur Bilder; Text bleibt immer sichtbar.
- **Vorher-Nachher:** Ein quadratisches Vergleichsbild mit zwei Etiketten 14 px vom Rand: „Vorher“ links auf dunklem Schleier, „Nachher“ rechts gefüllt in Stahlblau.
- **Bildansicht:** Vollflächiger Dialog auf `veil`, Bild höchstens 70 % der Höhe, Titel und Text zentriert darunter, Zähler in gesperrten Tabellenziffern unten. Quadratische 50 px große Rahmen-Tasten für zurück, weiter und schließen, die sich beim Hover in Stahlblau füllen. Pfeiltasten blättern, das Schließen gibt den Fokus an das Ursprungsbild zurück.

### Hero und Seitenkopf
Vollflächiges Bild mit langsamem Zoom (26 s, hin und zurück, nur Startseite), darüber die Verläufe, Inhalt unten links. Die vier Blöcke treten gestaffelt in 1,2 s von unten auf. Den Abschluss bildet eine starke Haarlinie mit drei Faktenpaaren. Seitenköpfe der Unterseiten enden mit einer Haarlinie.

### Laufband
Ein durchlaufendes Band der Leistungen direkt unter dem Hero: Cormorant kursiv 300 in 28 bis 52 px, `ink-dim`, getrennt durch Stahlblau-Rauten, an beiden Rändern ausgeblendet, 48 s je Durchlauf. Einmal je Seite, nur auf der Startseite gebaut.

## Do's and Don'ts

### Do:
- **Do** alle Farben über die Custom Properties in `styles.css` beziehen (`--bg`, `--bg-2`, `--surface`, `--ink`, `--ink-dim`, `--ink-muted`, `--accent`, `--accent-2`, `--line`, `--line-strong`).
- **Do** Gruppen mit einer Linie in `line-strong` eröffnen und ihre Zeilen mit `line` trennen.
- **Do** Überschriften in Cormorant Garamond 300 als Satz schreiben und mit `max-width` in Zeichen (15 bis 17ch) umbrechen.
- **Do** Preise und Zahlen als Versalziffern setzen, in Spalten als Tabellenziffern.
- **Do** Text auf Stahlblau immer in `bg` setzen.
- **Do** für jede Hover-Füllung dieselbe Bewegung verwenden: von unten nach oben, `cubic-bezier(.2, .7, .2, 1)`, 0,5 s.
- **Do** Bildern ein festes Seitenverhältnis geben und sie formatfüllend beschneiden.
- **Do** jede neue Bewegung unter `prefers-reduced-motion` abschalten.
- **Do** Seiten über `.impeccable/gen.py` ändern: Die sieben HTML-Seiten werden daraus erzeugt, Handänderungen an den HTML-Dateien gehen beim nächsten Lauf verloren. `styles.css` und `site.js` werden direkt gepflegt.

### Don't:
- **Don't** Rundungen einführen. Der Eckenradius ist überall 0, auch an Buttons, Feldern und Etiketten.
- **Don't** weiche Schlagschatten verwenden. `box-shadow` ist nur als 1 px starke Linie erlaubt.
- **Don't** helle Flächen, weiße Karten oder Pillen-Buttons bauen; das ist die verworfene Vorgängerfassung.
- **Don't** eine zweite Akzentfarbe einführen. Unterscheidung geschieht über Linie, Tonstufe und Schriftgröße.
- **Don't** Text beim Scrollen einblenden. Der Auftritt per Beschnitt gilt nur für Bilder.
- **Don't** Schriften oder andere Dateien von externen Diensten laden.
- **Don't** Überschriften in Versalien oder fett setzen.
- **Don't** Texte, Preise, Bilder oder Kontaktdaten im Zuge von Designarbeit verändern.
