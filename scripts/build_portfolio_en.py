"""Erzeugt portfolio-en.html aus portfolio.html (Deutsch ist die Quelle).
Nach jeder Änderung an portfolio.html neu laufen lassen:  python3 scripts/build_portfolio_en.py
Bricht ab, wenn ein deutscher Text keine Übersetzung hat."""
import html, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC, DST = os.path.join(ROOT, "portfolio.html"), os.path.join(ROOT, "portfolio-en.html")

TEXT = {
    'Österreich · Weißbach bei Grödig': 'Austria · Weißbach near Grödig',
    'Weißbach bei Grödig': 'Weißbach near Grödig',
    'Spanien, Frankreich, Österreich': 'Spain, France, Austria',
    'Rafting · Verdon · Fotos: Verdon-Pictures.com': 'Rafting · Verdon · Photos: Verdon-Pictures.com',
    '4 Touren, je ein Reel': '4 tours, one reel each',
    '3 Reels, 10 Fotos': '3 reels, 10 photos',
    '3 Reels, 7 Fotos': '3 reels, 7 photos',
    'Kajak und Rafting auf der Salza, fotografiert und gefilmt für die Website und die Kanäle von AOS rafting.at.': 'Kayaking and rafting on the Salza, photographed and filmed for the website and channels of AOS rafting.at.',
    'Rafting · Salza, Region Gesäuse': 'Rafting · Salza, Gesäuse region',
    '3 Touren, je ein Reel': '3 tours, one reel each',
    'Aquatrekking · Couloir Samson': 'Aqua trekking · Couloir Samson',
    'Aquatrekking · L&#x27;Imbut': 'Aqua trekking · L&#x27;Imbut',
    'Aquatrekking · Pont du Tusset · Fotos im Reel: VERDON PHOTO': 'Aqua trekking · Pont du Tusset · Photos in the reel: VERDON PHOTO',
    'Deine nächste Tour bei Torrent Outdoor buchen': 'Book your next tour with Torrent Outdoor',
    'Affiliate-Link · Buchung direkt beim Anbieter': 'Affiliate link · you book directly with the provider',
    'Aquatrekking · Couloir Samson und L&#x27;Imbut': 'Aqua trekking · Couloir Samson and L&#x27;Imbut',
    'Aquatrekking · Pont du Tusset': 'Aqua trekking · Pont du Tusset',
    '3 Reels, 4 Fotos': '3 reels, 4 photos',
    'Spanien': 'Spain',
    'Canyon bei Nizza': 'Canyon near Nice',
    'Canyons, die ich selbst gegangen bin. Pro Canyon ein Reel und die besten Fotos.': 'Canyons I have done myself. One reel and the best photos for each.',
    '4 Fotos': '4 photos',
    '2 Fotos': '2 photos',
    '1 Foto': '1 photo',
    'Canyoning in Strubklamm und Almbach, Rafting': 'Canyoning in the Strubklamm and Almbach, rafting',
    'Canyoning · Almbach': 'Canyoning · Almbach',
    'Canyoning · Strubklamm': 'Canyoning · Strubklamm',
    'Pro Ort ein Reel und Fotos': 'One reel and photos per place',
    'Bei Nizza': 'Near Nice',
    'Abseilen, Wasserfälle, Klammen': 'Abseiling, waterfalls, gorges',
    'Frankreich · bei Nizza': 'France · near Nice',
    'Orte': 'Places',
    'Sierra de Guara, bei Nizza': 'Sierra de Guara, near Nice',
    'Spanien · Sierra de Guara': 'Spain · Sierra de Guara',
    'Spanien, Frankreich': 'Spain, France',
    'Namibia · Verdon · Salzburg · Gesäuse · Canyoning': 'Namibia · Verdon · Salzburg · Gesäuse · Canyoning',
    'Touren, die ich selbst mitgegangen bin, in Spanien und Frankreich. Die Liste wird länger.': 'Trips I went on myself, in Spain and France. The list keeps growing.',
    "Afrika": "Africa",
    "Frankreich": "France",
    "Steiermark": "Styria",
    "Österreich": "Austria",
    "3 Reels, 7 Fotos": "3 reels, 7 photos",
    "Aquatrekking im Couloir Samson, bei L'Imbut und am Pont du Tusset": "Aqua trekking in the Couloir Samson, at L'Imbut and at the Pont du Tusset",
    "Canyoning in der Strubklamm, Rafting": "Canyoning in the Strubklamm, rafting",
    "Mehrere Tage mit den Gruppen im Wasser und an der Felswand. Der Couloir Samson liegt am Eingang des Grand Canyon, L'Imbut tief unten in der Schlucht, und am Pont du Tusset springen schon die Kleinsten ins Becken.":
        "Several days with the groups in the water and on the rock face. The Couloir Samson sits at the entrance to the Grand Canyon, L'Imbut deep down in the gorge, and at the Pont du Tusset even the youngest jump into the pool.",
    "Pont du Tusset · Fotos: VERDON PHOTO": "Pont du Tusset · Photos: VERDON PHOTO",
    '2 Reels, 7 Fotos': '2 reels, 7 photos',
    '3 Reels, 16 Fotos': '3 reels, 16 photos',
    "Aquatrekking im Couloir Samson und bei L'Imbut": "Aqua trekking in the Couloir Samson and at L'Imbut",
    'Canyoning am Almbach und in der Strubklamm, Rafting': 'Canyoning at the Almbach and in the Strubklamm, rafting',
    'Das vollständige Portfolio und Preise schicke ich euch auf Anfrage.': "I'll send you the full portfolio and pricing on request.",
    'Ein Rundgang-Reel und zwei Reels im Stil von Gästevideos (UGC), dazu Fotos von Tieren, Landschaft und Menschen unterwegs.': 'One walkthrough reel and two guest-style reels (UGC), plus photos of wildlife, landscape and people on the move.',
    'Ein Tag auf der Gästefarm': 'A day on the guest farm',
    'Eine Saison': 'One season',
    'Fotos': 'Photos',
    'Gespräch vereinbaren': 'Book a call',
    'Gästefarm': 'Guest farm',
    'Ich komme mit': "I'll come along",
    'auf eure Tour.': 'on your tour.',
    'In den Klammen rund um Salzburg und im Wildwasser. Das ist mein Heimrevier.': 'In the gorges around Salzburg and on whitewater. This is my home turf.',
    'Internationaler Tourenanbieter': 'International tour operator',
    'Kajak und Rafting': 'Kayaking and rafting',
    'Kajak und Rafting auf der Salza, fotografiert für die Website und die Kanäle von AOS rafting.at.': 'Kayaking and rafting on the Salza, photographed for the website and channels of AOS rafting.at.',
    'Kunde': 'Client',
    "Mehrere Tage mit den Gruppen im Wasser und an der Felswand. Der Couloir Samson liegt am Eingang des Grand Canyon, L'Imbut tief unten in der Schlucht.": "Several days with the groups in the water and on the rock face. The Couloir Samson sits at the entrance to the Grand Canyon, L'Imbut deep down in the gorge.",
    'Salza bei Palfau, Region Gesäuse': 'Salza near Palfau, Gesäuse region',
    'Nationalpark Gesäuse': 'Gesäuse National Park',
    'Ort': 'Location',
    'Pirschfahrt, Farmalltag, Atlantikküste': 'Game drives, farm life, Atlantic coast',
    'Rundgang: Safari und Pirschfahrt': 'Walkthrough: safari and game drive',
    'Steiermark, Gesäuse': 'Styria, Gesäuse',
    'Thema': 'Topic',
    'Umfang': 'Scope',
    'Von der Wüste ans Meer': 'From desert to ocean',
    'Weitere Reels: zur Seite wischen': 'More reels: swipe sideways',
    'Zeitraum': 'Period',
    'Zu den Arbeiten ↓': 'See the work ↓',
    'Arbeiten nach Thema': 'Work by topic',
    'Portfolio': 'Portfolio',
    "AGB": "Terms",
    "AQUATREKKING": "AQUA TREKKING",
    "Alle": "All",
    "Angebot anfragen": "Request a quote",
    "Aqua-Trekking in den Gorges du Verdon: der Couloir Samson am Eingang des Grand Canyon und die tiefe Schlucht bei L'Imbut. Oben die Reels im Hochformat, darunter die Fotos.":
        "Aqua trekking in the Gorges du Verdon: the Couloir Samson at the entrance to the Grand Canyon and the deep gorge at L'Imbut. Reels in portrait format on top, photos below.",
    "Arbeiten ansehen ↓": "See the work ↓",
    "Arbeiten nach Thema": "Work by topic",
    "Back to Outdoor · Bastian Prein · Salzburg, Österreich": "Back to Outdoor · Bastian Prein · Salzburg, Austria",
    "Canyoning in den Klammen rund um Salzburg: Almbach und Strubklamm. Oben die Reels im Hochformat, darunter die Fotos.":
        "Canyoning in the gorges around Salzburg: Almbach and Strubklamm. Reels in portrait format on top, photos below.",
    "Content, der bewegt:": "Content that moves:",
    "Das vollständige Portfolio schicke ich euch gern auf Anfrage.": "Happy to send you the full portfolio on request.",
    "Datenschutz": "Privacy",
    "Eine Auswahl aus meinen Drehs. Die Preise richten sich nach dem Umfang, ein Angebot bekommt ihr auf Anfrage.":
        "A selection from my shoots. Pricing depends on the scope, you get a quote on request.",
    "Eine Saison mit Torrent Outdoor auf dem Fluss und in der Schlucht, Bundesland Salzburg.":
        "A season with Torrent Outdoor on the river and in the gorge, Salzburg region.",
    "Erzählt mir kurz von eurem Angebot. Spätestens nach zwei Werktagen habt ihr eine Antwort von mir.":
        "Tell me briefly about what you offer. You'll hear back from me within two working days.",
    "Fotos und Videos aus Produktionen für Tourenanbieter, eine Gästefarm und Outdoor-Marken. So sieht es aus, wenn ich bei euch vor Ort drehe.":
        "Photos and videos from shoots for tour operators, a guest farm and outdoor brands. This is what it looks like when I film on location with you.",
    "Fotos · wischen": "Photos · swipe",
    "FÜR AKTIVANBIETER": "FOR ACTIVITY PROVIDERS",
    "FÜR LODGES &amp; REISEVERANSTALTER": "FOR LODGES &amp; TOUR OPERATORS",
    "Für AOS rafting.at: Boote, Ufer und das türkisgrüne Wasser im Nationalpark Gesäuse.":
        "For AOS rafting.at: boats, riverbanks and the turquoise water of Gesäuse National Park.",
    "Gedreht und fotografiert für eine Gästefarm, auf Pirschfahrten und unterwegs im Busch.":
        "Filmed and photographed for a guest farm, on game drives and out in the bush.",
    "GÄSTEFARM": "GUEST FARM",
    "Impressum": "Imprint",
    "Jetzt anfragen →": "Get in touch →",
    "KAJAKEN": "KAYAKING",
    "Kontakt": "Contact",
    "Kostenloses Gespräch vereinbaren": "Book a free call",
    "KÜSTE": "COAST",
    "Leistungen": "Services",
    "Mehrere Tage mit den Gruppen eines internationalen Tourenanbieters, im Wasser und an der Felswand.":
        "Several days with the groups of an international tour operator, in the water and on the rock face.",
    "Mein Portfolio.": "My portfolio.",
    "Outdoor-Aktivitäten": "Outdoor activities",
    "Pirschfahrt, Gästefarm und Atlantikküste: ein Rundgang-Reel und zwei Reels im Stil von Gästevideos (UGC), alle im Hochformat, dazu Fotos von Tieren, Landschaft und Menschen unterwegs.":
        "Game drive, guest farm and Atlantic coast: one walkthrough reel and two guest-style reels (UGC), all in portrait format, plus photos of wildlife, landscape and people on the move.",
    "Portfolio | Back to Outdoor: Rafting, Canyoning &amp; Safari": "Portfolio | Back to Outdoor: Rafting, Canyoning &amp; Safari",
    "Reise & Lifestyle": "Travel & lifestyle",
    "Rundgang": "Walkthrough",
    "Salzburg, Österreich": "Salzburg, Austria",
    "So etwas auch für euch? Angebot anfragen": "Want this for you? Request a quote",
    "Steiermark / Gesäuse": "Styria / Gesäuse",
    "Tiere": "Wildlife",
    "Verdon, Frankreich": "Verdon, France",
    "Zur Website": "To the website",
    "draußen wie digital.": "outdoors and online.",
    "Über uns": "About",
    "← Wischen für weitere Reels →": "← Swipe for more reels →",
    "· Almbach": "· Almbach",
    "· Ein Tag auf der Gästefarm": "· A day on the guest farm",
    "· Safari &amp; Pirschfahrt": "· Safari &amp; game drive",
    "· Von der Wüste ans Meer": "· From desert to ocean",
}
ATTR = {
    'Video: Unter dem Wasserfall, Weißbach bei Grödig': 'Video: under the waterfall, Weißbach near Grödig',
    'Video: Durch die Klamm, Weißbach bei Grödig': 'Video: through the gorge, Weißbach near Grödig',
    'Reel: Rafting im Verdon': 'Reel: rafting in the Verdon',
    'Porträt als Rafting-Guide im Verdon': 'Portrait as a rafting guide in the Verdon',
    'Raft in der Gischt, Verdon': 'Raft in the spray, Verdon',
    'Giraffen in der Savanne, Namibia': 'Giraffes in the savanna, Namibia',
    'Blick in die Schlucht am Couloir Samson': 'View into the gorge at the Couloir Samson',
    'Reel: Rafting auf grünem Wasser, Gesäuse': 'Reel: rafting on green water, Gesäuse',
    'Reel: Mitten ins Wildwasser, Gesäuse': 'Reel: right into the whitewater, Gesäuse',
    'Reel: Die Schlucht von oben, Gesäuse': 'Reel: the gorge from above, Gesäuse',
    'Raft auf der Salza, von oben': 'Raft on the Salza, from above',
    'Gruppe beim Aquatrekking an der Felswand, Couloir Samson': 'Group aqua trekking along the rock face, Couloir Samson',
    'Blick in die Verdon-Schlucht bei L&#x27;Imbut': 'View into the Verdon gorge at L&#x27;Imbut',
    'Panorama der Verdon-Schlucht beim Pont du Tusset': 'Panorama of the Verdon gorge at the Pont du Tusset',
    'Lachend in Rafting-Ausrüstung, Gesäuse': 'Smiling in rafting gear, Gesäuse',
    'Rafting-Pause im Fluss, Gesäuse': 'Rafting break in the river, Gesäuse',
    'Reel: Die Wand hinunter, Strubklamm': 'Reel: down the rock face, Strubklamm',
    'Reel: Paddel hoch, Rafting Salzburg': 'Reel: paddles up, rafting Salzburg',
    'Canyoning-Gruppe im Abstieg, Strubklamm': 'Canyoning group on the way down, Strubklamm',
    'Schwimmen in der engen Klamm, Strubklamm': 'Swimming through the narrow gorge, Strubklamm',
    'Grüne Gumpe zwischen Felswänden, Strubklamm': 'Green pool between rock walls, Strubklamm',
    'Jubel im Raft, Salzburg': 'Cheering in the raft, Salzburg',
    'Rafting-Gruppe in der Welle, Salzburg': 'Rafting group in the wave, Salzburg',
    'Raft mitten in der Welle, Salzburg': 'Raft right in the wave, Salzburg',
    'Blaues Raft im Wildwasser, Salzburg': 'Blue raft in whitewater, Salzburg',
    'Reel: Rutschen durch die Almbachklamm, Salzburg': 'Reel: sliding through the Almbach gorge, Salzburg',
    'Sprung in die grüne Gumpe, Almbachklamm': 'Jumping into the green pool, Almbach gorge',
    'Gruppe im Becken vor dem Wasserfall, Almbachklamm': 'Group in the pool below the waterfall, Almbach gorge',
    'Selfie mit Helm in der Almbachklamm': 'Selfie with helmet in the Almbach gorge',
    'Wasserfall unter der Staumauer, Almbach': 'Waterfall below the dam, Almbach',
    'Reel: Canyoning unter dem Wasserfall, Strubklamm': 'Reel: canyoning under the waterfall, Strubklamm',
    'Rutschen über eine Stufe, Strubklamm': 'Sliding down a step, Strubklamm',
    'Reel: Rafting bei Hochwasser, Salzburg': 'Reel: rafting at high water, Salzburg',
    'Reel: Rafting durch die Wellen, Salzburg': 'Reel: rafting through the waves, Salzburg',
    'Reel: Canyoning am Almbach, Salzburg': 'Reel: canyoning on the Almbach, Salzburg',
    'Blick von oben in die Klamm, bei Nizza': 'Looking down into the gorge, near Nice',
    'Almbach-Fotos öffnen': 'Open Almbach photos',
    'Strubklamm-Fotos öffnen': 'Open Strubklamm photos',
    'Rafting-Fotos öffnen': 'Open rafting photos',
    'Reel: Canyoning in der Almbachklamm, Salzburg': 'Reel: canyoning in the Almbach gorge, Salzburg',
    'Almbach-Fotos': 'Almbach photos',
    'Strubklamm-Fotos': 'Strubklamm photos',
    'Rafting-Fotos': 'Rafting photos',
    'Canyoning-Gruppe auf den Felsen in der Almbachklamm': 'Canyoning group on the rocks in the Almbach gorge',
    'Schwimmen in einer Gumpe, Almbachklamm': 'Swimming in a pool, Almbach gorge',
    'Ausgewaschener Fels mit Gumpen, Almbachklamm': 'Water-worn rock with pools, Almbach gorge',
    'Gruppe steigt über Felsblöcke, Almbachklamm': 'Group climbing over boulders, Almbach gorge',
    'Reel: Canyoning bei Nizza, Frankreich': 'Reel: canyoning near Nice, France',
    'Abseilen am Wasserfall, Sierra de Guara': 'Abseiling down a waterfall, Sierra de Guara',
    'Abseilen neben dem Wasserfall, von oben fotografiert, bei Nizza': 'Abseiling beside the waterfall, shot from above, near Nice',
    'Canyoning-Fotos Frankreich': 'Canyoning photos France',
    'Canyoning-Fotos Spanien': 'Canyoning photos Spain',
    'Grimasse mit Helm und Neopren, Sierra de Guara': 'Pulling a face in helmet and wetsuit, Sierra de Guara',
    'Gruppe vor dem Wasserfall, bei Nizza': 'Group in front of the waterfall, near Nice',
    'Guide zeigt auf den Abseilenden am Wasserfall': 'Guide pointing at the abseiler by the waterfall',
    'Jubel in der Klamm, Sierra de Guara': 'Cheering in the gorge, Sierra de Guara',
    'Pause im Trockenanzug mit Ausrüstung, Sierra de Guara': 'Break in a drysuit with gear, Sierra de Guara',
    'Reel: Canyoning in der Sierra de Guara, Spanien': 'Reel: canyoning in the Sierra de Guara, Spain',
    'Team am Fuß eines hohen Wasserfalls, bei Nizza': 'Team at the foot of a tall waterfall, near Nice',
    'Wasserfall mit rotem Seil, Sierra de Guara': 'Waterfall with a red rope, Sierra de Guara',
    "Revier wählen": "Choose a region",
    "Reel: Aqua-Trekking am Pont du Tusset, Verdon": "Reel: aqua trekking at the Pont du Tusset, Verdon",
    "Akazie im Sonnenuntergang, Namibia": "Acacia at sunset, Namibia",
    "Akaziendornen im Detail, Namibia": "Acacia thorns up close, Namibia",
    "Aquatrekking im Verdon": "Aqua trekking in the Verdon",
    "Back to Outdoor Shirt am Fluss, Gesäuse": "Back to Outdoor shirt by the river, Gesäuse",
    "Baum am Felsweg, Namibia": "Tree by a rocky trail, Namibia",
    "Blick in die Verdon-Schlucht mit türkisem Fluss": "View into the Verdon gorge with its turquoise river",
    "Canyoning am Wasserfall, Salzburg": "Canyoning at a waterfall, Salzburg",
    "Canyoning-Gruppe im Abstieg, Salzburg": "Canyoning group on the way down, Salzburg",
    "Drei Giraffen im Busch, Namibia": "Three giraffes in the bush, Namibia",
    "Felshügel mit Bäumen, Namibia": "Rocky hill with trees, Namibia",
    "Flussoase aus der Luft, Namibia": "River oasis from the air, Namibia",
    "Fotos und Reels aus meinen Produktionen: Aquatrekking im Verdon, Rafting und Canyoning in Salzburg, Kajak im Gesäuse und Safari in Namibia.":
        "Photos and reels from my shoots: aqua trekking in the Verdon, rafting and canyoning in Salzburg, kayaking in the Gesäuse and safari in Namibia.",
    "Gelbe Blüte im Gras, Namibia": "Yellow flower in the grass, Namibia",
    "Giraffe schaut in die Kamera, Namibia": "Giraffe looking into the camera, Namibia",
    "Giraffen und Impalas, Namibia": "Giraffes and impalas, Namibia",
    "Gruppe beim Aqua-Trekking im Fluss, L&#x27;Imbut": "Group aqua trekking in the river, L&#x27;Imbut",
    "Gruppe beim Aquatrekking an der Felswand im Verdon": "Group aqua trekking along the rock face in the Verdon",
    "Gruppe unter der Felswand, L&#x27;Imbut": "Group below the rock face, L&#x27;Imbut",
    "Kajakfahrer im türkisgrünen Wasser, Steiermark": "Kayaker in turquoise water, Styria",
    "Lachend in Rafting-Ausrüstung, Steiermark": "Smiling in rafting gear, Styria",
    "Leopardschildkröte im Geröll, Namibia": "Leopard tortoise among the rocks, Namibia",
    "Menü öffnen": "Open menu",
    "Namibia-Fotos": "Namibia photos",
    "Panorama der Verdon-Schlucht mit Fluss": "Panorama of the Verdon gorge and river",
    "Rafting-Boot in Stromschnellen, Salzburg": "Raft in the rapids, Salzburg",
    "Rafting-Pause im Fluss, Steiermark": "Rafting break in the river, Styria",
    "Rafting-Team im Wildwasser, Salzburg": "Rafting team in whitewater, Salzburg",
    "Reel: Aqua-Trekking an L&#x27;Imbut, Verdon": "Reel: aqua trekking at L&#x27;Imbut, Verdon",
    "Reel: Aqua-Trekking im Couloir Samson, Verdon": "Reel: aqua trekking in the Couloir Samson, Verdon",
    "Reel: Canyoning am Almbach, Salzburg": "Reel: canyoning at the Almbach, Salzburg",
    "Reel: Canyoning in der Strubklamm, Salzburg": "Reel: canyoning in the Strubklamm, Salzburg",
    "Rundgang-Reel: Safari und Pirschfahrt in Namibia": "Walkthrough reel: safari and game drive in Namibia",
    "Salzburg-Fotos": "Salzburg photos",
    "Schildkröte am Felshang, Namibia": "Tortoise on a rocky slope, Namibia",
    "Strauß im Abendlicht, Namibia": "Ostrich in the evening light, Namibia",
    "Teilnehmer beim Aquatrekking im Wasser, Verdon": "Aqua trekking participants in the water, Verdon",
    "Tiere der Savanne, Namibia": "Savanna wildlife, Namibia",
    "UGC-Reel: Ein Tag auf der Gästefarm in Namibia": "UGC reel: a day on a guest farm in Namibia",
    "UGC-Reel: Von der Wüste an den Atlantik, Namibia": "UGC reel: from the desert to the Atlantic, Namibia",
    "Unterwegs im Busch, Namibia": "Out in the bush, Namibia",
    "Verdon-Fotos": "Verdon photos",
    "Warzenschweine auf dem Pfad, Namibia": "Warthogs on the trail, Namibia",
    "Weite Savanne unter Wolken, Namibia": "Wide savanna under clouds, Namibia",
    "Weiter": "Next",
    "Zurück": "Back",
}
SAME = {"3", "↗", "2", "Canyons", "Rafting", "05", "Canyoning", "Sierra de Guara", "Gesäuse", "Salzburg", "Verdon", "01", "02", "03", "04", "AOS rafting.at", "Almbach", "Couloir Samson", "L&#x27;Imbut", "Reels", "Strubklamm", "Torrent Outdoor", "Namibia · Verdon · Salzburg · Gesäuse", "Back to", "Back to Outdoor", "Back to Outdoor Logo", "CANYONING", "COULOIR SAMSON", "DE", "EN", "Instagram", "Journal",
        "L'IMBUT", "Media Kit", "Namibia", "Outdoor", "Portfolio", "RAFTING", "REELS", "Reel", "Reels · 9:16", "SAFARI", "UGC",
        "Video", "info@backtooutdoor.com", "|", "·", "‹", "›", "· Couloir Samson", "· L&#x27;Imbut", "· Strubklamm"}
LINKS = {
    'href="index.html#kontakt"': 'href="index-en.html#kontakt"', 'href="index.html#leistungen"': 'href="index-en.html#leistungen"',
    'href="index.html#mediakit"': 'href="index-en.html#mediakit"', 'href="index.html#ueberuns"': 'href="index-en.html#ueberuns"',
    'href="index.html#journal"': 'href="journal-en.html"', 'href="index.html"': 'href="index-en.html"',
    '<html lang="de">': '<html lang="en">', 'content="de_AT"': 'content="en_GB"',
    '<link rel="canonical" href="https://backtooutdoor.com/portfolio.html">': '<link rel="canonical" href="https://backtooutdoor.com/portfolio-en.html">',
    '<meta property="og:url" content="https://backtooutdoor.com/portfolio.html">': '<meta property="og:url" content="https://backtooutdoor.com/portfolio-en.html">',
    '"url": "https://backtooutdoor.com/portfolio.html"': '"url": "https://backtooutdoor.com/portfolio-en.html"',
    '<a href="portfolio.html" class="active" hreflang="de">DE</a>': '<a href="portfolio.html" hreflang="de">DE</a>',
    '<a href="portfolio-en.html" hreflang="en">EN</a>': '<a href="portfolio-en.html" class="active" hreflang="en">EN</a>',
}


def main():
    s = open(SRC, encoding="utf-8").read()
    head, body = s.split("<body", 1)
    # Sichtbare Texte im Body (ohne Skripte/Styles) übersetzen
    parts = re.split(r"(<script.*?</script>|<style.*?</style>)", body, flags=re.S)
    missing = set()
    def tx(m):
        raw = m.group(1); t = raw.strip()
        if not t or t.startswith("{"): return m.group(0)
        if t in TEXT: return ">" + raw.replace(t, TEXT[t]) + "<"
        if t not in SAME: missing.add(t)
        return m.group(0)
    for i in range(0, len(parts), 2):
        parts[i] = re.sub(r">([^<>]+)<", tx, parts[i])
    body = "".join(parts)
    def ta(m):
        v = m.group(2)
        if v in ATTR: return f'{m.group(1)}="{ATTR[v]}"'
        if v not in SAME and not v.startswith(("http", "/", "assets", "#")) and m.group(1) != "content": missing.add(v)
        return m.group(0)
    body = re.sub(r'(alt|aria-label|title)="([^"]+)"', ta, body)
    # Kopf: Titel, Beschreibung
    for de, en in list(TEXT.items()) + list(ATTR.items()):
        head = head.replace(f'content="{de}"', f'content="{en}"').replace(f"<title>{de}</title>", f"<title>{en}</title>")
        head = head.replace(f'"description": "{de}"', f'"description": "{en}"').replace(f'"name": "{de}"', f'"name": "{en}"')
    s = head + "<body" + body
    # Reels auf englische Versionen umstellen
    s = re.sub(r'assets/video/((?:namibia|verdon|salzburg|canyoning|gesaeuse)-[a-z-]+?)\.(mp4|jpg)', r'assets/video/\1-en.\2', s)
    for a, b in LINKS.items(): s = s.replace(a, b)
    if missing:
        sys.exit("Ohne Übersetzung:\n  " + "\n  ".join(sorted(missing)))
    open(DST, "w", encoding="utf-8").write(s)
    print("portfolio-en.html geschrieben")


main()
