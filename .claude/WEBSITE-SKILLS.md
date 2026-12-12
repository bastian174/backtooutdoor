# Website-Skills für backtooutdoor.com (BACK TO OUTDOOR + OPTIMIST PREIN)

Eingerichtet am 12.12.2026 nach der Anleitung „9 Claude skills for websites that don't look AI-made" (Joanna Stoffregen). Die Skills liegen in `.claude/skills/` und laden in jeder Claude-Sitzung, die in diesem Repo arbeitet. Sie werden nicht mit der Website veröffentlicht (`.vercelignore`).

## Was installiert ist

| # | Skill aus der Anleitung | Ordner in `.claude/skills/` | Wofür |
|---|---|---|---|
| 1 | Frontend Design (Anthropic) | `frontend-design` | Designplan vor dem Code, gegen den KI-Look |
| 2 | Taste (Leonxlnx) | `design-taste-frontend` | arbeitet beim Bauen mit, prüft Desktop + Handy |
| 3 | Impeccable (Paul Bakaus) | `impeccable` | Prüfer: findet KI-Muster, Kontrast, Umbrüche (`impeccable detect <URL>`) |
| 4 | UI UX Pro Max | `ui-ux-pro-max` | Stilrichtung, Paletten, Schriftpaare |
| 5 | GSAP skills (offiziell) | `gsap-*` (8) | Scroll-Animationen, Parallax, gepinnte Abschnitte |
| 6 | Emil Kowalski | `animate`, `emil-design-eng`, `review-animations`, `improve-animations` u. a. | Bewegung bei Buttons, Menüs, kleinen Momenten |
| 7 | Three.js skills | `threejs-*` (13) | 3D, Objekte, die der Maus folgen |
| 8 | ThreeUI (Meng To) | – | nur zum Stöbern auf threeui.com; das npm-Paket ist für React, die Website ist statisches HTML |
| 9 | Meng To's Skills | `no-ai-design-slop`, `audit-ai-design-slop` | nur die zwei Anti-KI-Look-Skills, nicht alle ~270 |

Bewusst weggelassen: die Zusatz-Skills aus dem UI-UX-Pro-Max-Paket (`design`, `brand`, `banner-design`, `slides`, `design-system`, `ui-styling` – u. a. KI-Logo-Erzeugung über fremde Bild-Dienste) und Emils Swift/Expo/Mobile-Skills.

Neu installieren/aktualisieren: `npx skills install` (liest `skills-lock.json`) bzw. `npx skills update -p -y`. Lizenzen: Open Source laut den jeweiligen Repos (Meng To: MIT).

## Regeln, die immer gelten (Basti)

- Bestehendes Design erhalten: Logo, Farben, Schriften, Bildsprache. Keine Neugestaltung ohne Auftrag.
- Nur echte Bilder oder klar gekennzeichnete Platzhalter/Stockmaterial. Keine KI-Outdoor-Bilder.
- Keine erfundenen Logos, Zahlen, Kunden oder Bewertungen.
- Animation nur, wo sie etwas bringt; „Bewegung reduzieren" muss funktionieren.
- Muss auf dem Handy gut aussehen.
- Nichts live ohne Freigabe von Basti.

## Start-Prompt (aus der Anleitung, angepasst)

```
Ich möchte [Seite/Abschnitt] für [was angeboten wird] für [wer kauft].
Hier ist eine Website, die ich mag: [Link]. Lerne, was sie hochwertig wirken lässt
(Schriften, Farben, Abstände, Bewegung). Übernimm weder Inhalt noch Marke.
Bevor du Code schreibst, zeig mir einen kurzen Designplan:
- eine Display-Schrift und eine Text-Schrift (bestehende Markenschriften bevorzugen)
- 4 bis 6 Farben, die zur Marke passen
- das Layout jedes Abschnitts
- den EINEN Moment auf der Seite, der besonders wirken soll
Warte auf mein OK. Dann bauen. GSAP für Scroll-Animationen, Three.js nur wenn 3D nötig.
Danach mit Impeccable prüfen, Gefundenes beheben, Screenshots Desktop + Handy zeigen.
```

## Drei Checks vor dem Teilen

1. Auf dem Handy öffnen (360–390 px): nichts ragt seitlich heraus, Video leicht genug.
2. „Bewegung reduzieren" einschalten: alle Inhalte sichtbar, Hero-Video steht.
3. Ideen von anderen Seiten nur als Anregung – eigene Umsetzung.

Prüfbefehl: `sh .claude/skills/impeccable/scripts/impeccable detect --viewport 390x844 http://localhost:8766/immobilien-showcase.html`
(Hinweis: Kontrastwerte „via canvas-video-underlay" im Hero sind ein Fehlalarm, der Prüfer sieht den dunklen Verlauf über dem Video nicht.)

## Ideen-Quellen

Details.so, Awwwards, recent.design, Codrops, Hover States, SiteInspire, Pinterest („scroll animation").
Beispiele: premotio.com, emblematica.agency, agrumeafarm.it, casamomo.at, seasats.com, 100yearsmonet.com, landonorris.com.
