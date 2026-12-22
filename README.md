# iwrap.nl

De hoofdsite. Kozijnwrap.nl en houtnerffolie.nl leggen uit; **deze site offreert**.

## Het idee erachter

Je hebt geen tekort aan aanvragen — je hebt een tekort aan tijd. De planning zit vol,
de omzet is goed, en het knelpunt zit in de mail: elke offerte kost drie of vier
berichten heen en weer over aantallen, welke delen, hoe hoog het zit en welke kleur.

Deze site is daarom niet gebouwd om méér leads te vangen, maar om **completere leads**
te vangen. Het hart is `/offerte`: de klant laat op zijn eigen manier zien wat er moet
gebeuren (een foto aanstrepen, de maten erbij zetten, of tekenen op papier), altijd met
een foto van elk heel kozijn. Jij krijgt daar één mail van, met de foto's als bijlage,
waar je direct een offerte van kunt maken. Er staan bewust geen bedragen op de site
(zie "Wat er níet op de site mag").

Daarnaast staat er expliciet op de site wat je **niet** doet (krom kozijn, kapot beslag,
lekkage, aluminium schil). Dat scheelt de aanvragen die toch nergens toe leiden.

## Hoe alles samenhangt

Eén klant, van eerste vraag tot horren in de juiste kleur. Elke stap verwijst naar de
volgende, en jij ziet alles terug in de Max-modus (`/max`):

```
iwrap.nl/offerte          De klant laat zien wat er moet gebeuren (aanstrepen, maten
       |                  of op papier), met een foto van elk kozijn.
       v
mail in je Outlook        Per kozijn het werk, de foto's als bijlage, aanvraag.json.
       |                  Onderaan een link "maak er een klus van".
       v
Max-modus > Aanvragen     Dezelfde aanvraag, met de foto's. Knop "Klus aanmaken":
       |                  naam, adres, mail en het werk staan dan al in de klus.
       v
Max-modus > Klussen       Op locatie: de kozijncheck (zes onderdelen, stoplicht).
       |
       v
iwrap.nl/r/<id>           Het opleverrapport voor de klant: wat er gedaan is, de
       |                  garantie, de kozijncheck. Staan de horren op oranje of rood:
       |                  een tip met de kleur die bij de folie hoort.
       v
kozijnhorren.nl           Bestellen met die kleur al gekozen (/bestellen?kleur=7016).
       |
       v
Max-modus > kozijnhorren.nl   De bestelling, betaald via Mollie.
```

Verder verwijzen de sites naar elkaar waar het de klant helpt:

- Kiest iemand in het formulier **een andere kleur**, dan staat erbij dat de horren daarna
  nog de oude kleur hebben, met een link naar kozijnhorren.nl.
- Het formulier, de bevestigingsmail, de werkwijze en de homepage noemen de **gratis
  kozijncheck** bij de oplevering.
- **De familieregel** (19 november 2026, Max): onderaan alle drie de sites staat "De sites van
  iWrap", drie kaartjes met elk de naam in zijn eigen woordmerk en wat die site doet
  (`render_familie` in `build.py`, opmaak `.familie` in `style.css`; dezelfde opbouw op de
  zustersites). iwrap.nl linkt naar beide zustersites; **de zustersites linken alleen naar
  iwrap.nl, niet naar elkaar** (Max: de bedoeling van alle sites is een aanvraag bij iWrap).
  Zolang `"live"` in `backend/data/winkel.json` uit staat, noemt hij kozijnhorren.nl niet.
- **De knop naar iWrap** is op kozijnwrap.nl en houtnerffolie.nl dezelfde: de knopkleur van
  iwrap.nl (`#2f5a50`) met het beeldmerk van iWrap ervoor (`.knop-iwrap`), "Offerte bij iWrap" in
  de kopbalk en "Offerte aanvragen bij iWrap" in de blokken.
- **kozijnhorren.nl staat nog niet online** (en het domein is nog vrij). Daarom staat
  `"live": false` in `backend/data/winkel.json` (`KOZIJNHORREN_LIVE` in `build.py` leest hem):
  dan noemt de site kozijnhorren.nl nergens, en geeft het opleverrapport geen horrentip.
  Alles tussen `<!-- als kozijnhorren -->` en `<!-- /als kozijnhorren -->` in de bron valt
  weg (de horrentip in het formulier, het horrenblok op /kozijncheck), en de footer noemt de
  winkel niet (audit M16, 18 november 2026). Zet hem op `True` zodra kozijnhorren.nl werkt
  en bouw opnieuw: dan komen naam, link (`{{kozijnhorren}}`) en tips terug.
- **Knoppen van de zustersites.** kozijnwrap.nl (keuzehulp en de knop op de
  herstelpagina) en houtnerffolie.nl (de knop "Offerte aanvragen bij iWrap") linken naar
  `iwrap.nl/contact/` met utm-codes. Zolang iwrap.nl op WordPress draait is dat de
  contactpagina daar. Na de overstap stuurt `vercel.json` die links door naar
  `/offerte`, en een VvE uit de keuzehulp (`utm_campaign=herstel-zakelijk`) naar
  `/vve-en-woningcorporaties`. Gewone bezoekers van /contact merken daar niets van.
- **Herkomst in de aanvraag.** Het formulier leest `klacht` (van de klachtenkaarten op de
  homepage of uit de keuzehulp) en `utm_source`/`utm_medium`, en zet dat als "Herkomst"
  in de aanvraag, bijvoorbeeld "klacht: folie laat los · kozijnwrap.nl (keuzehulp)". Zo
  zie je wat de zustersites opleveren.
- **kozijnhorren.nl noemt iWrap** op "Over ons" (met het reviewcijfer uit
  `reviews.json`), in de veelgestelde vragen ("Wie zit er achter kozijnhorren.nl?") en
  in de footer, met een link naar de offerte voor wie het kozijn zelf wil laten herstellen.
  De winkel houdt wel zijn eigen uiterlijk (oranje, crème, Nunito): het is een winkel,
  geen dienst, en dat mag je zien.

## Wat er nieuw is ten opzichte van de oude site

| | Oud | Nieuw |
|---|---|---|
| Techniek | WordPress + Slider Revolution | Statische HTML, geen build-afhankelijkheden behalve Python |
| Offerte | Contactformulier (Tripetto, foto's achter de WordPress-login) | Drie manieren: foto aanstrepen, foto met maten, of op papier; één mail met alle foto's als bijlage |
| Prijzen | Niet genoemd | Eigen pagina: wat de prijs bepaalt, zonder bedragen |
| Zakelijk | Niets | Pagina's voor VvE's/corporaties en voor kozijndealers |
| Merken | Opsomming in een zin | Eigen pagina per merk (8 stuks) |
| Bewijs | Drie reviews | Voor/na-schuifbalken met je eigen foto's |

De pagina `/voor-kozijnbedrijven` is de belangrijkste toevoeging voor de lange termijn:
het verwijzingsmodel (Weru en anderen) levert de best voorgekwalificeerde klanten en
stond nergens uitgelegd.

## Bewerken en bouwen

De HTML in de repo-root is **gegenereerd** — bewerk die bestanden niet met de hand.
De bron staat in `src/pages/`, de gedeelde `<head>`, navigatie en footer in `build.py`.

```bash
python3 build.py
```

Dat schrijft alle pagina's naar de root en genereert `sitemap.xml` en `robots.txt`
opnieuw. Draai het na élke wijziging in `src/`, `css/` of `js/` — die bestanden krijgen
een versiehash mee in de URL, en die wordt bij het bouwen bepaald.

**Het mailadres van de zaak staat niet in `build.py`.** Het script leest het uit de
instelling `IWRAP_EMAIL`: uit je omgeving (eenmalig `export IWRAP_EMAIL=...` in
`~/.bash_profile`), of anders uit een bestand `.env` in de hoofdmap (`IWRAP_EMAIL=...`;
staat niet in git en gaat niet online). Zonder die instelling stopt het bouwen met een
melding. Reden: de privacy-plugin van Claude weigert een script dat het mailadres naast
klantgegevens (de reviews) bevat; zo kan Claude zelf blijven bouwen.

Lokaal bekijken:

```bash
python3 serve.py
```

Dan draait de site op http://localhost:8010 met dezelfde schone URL's als op Vercel
(`/kosten` in plaats van `/kosten.html`).

### Een pagina toevoegen

Eén bestand in `src/pages/` zetten en bouwen. Elk bronbestand begint met een JSON-blok
in een HTML-comment (titel, omschrijving, welke stylesheets en scripts, structured data,
kruimelpad), gevolgd door de inhoud. Moet de pagina in de navigatie, zet hem dan in
`NAV` bovenin `build.py`; `FOOTER_KOLOMMEN` staat er direct onder.

### Een kozijnmerk toevoegen

Een blok bijzetten in `src/merken.json` en bouwen. Alle merkpagina's delen de opmaak
van `src/merk-sjabloon.html`, maar elk merk heeft zijn **eigen tekst**: wie het merk is
(`over`), hoe je het herkent (`herkennen`), waar het bij dat merk op aankomt (`letop`) en
drie eigen vragen (`faq`, die ook als gegevens voor Google meegaan). Dat is met opzet:
pagina's die alleen in de merknaam verschillen, ziet Google als dubbele inhoud en slaat
het over. Neem dus geen tekst van een ander merk over.

- Schrijf alleen feiten over een merk die na te zoeken zijn (de site van het merk zelf),
  en schrijf niets over wat wij bij dat merk meemaken zonder dat Max het bevestigd heeft.
- `beschrijving` is de regel onder de titel in Google: hooguit 160 tekens, de build
  controleert dat.
- Zet `"dealer": true` bij een merk waarvan de dealers naar je doorverwijzen. Dan komt
  daar een extra blok op.

### Een foto toevoegen

Zet het origineel in `images/` als `naam-640.webp`, `naam-1000.webp`,
`naam-1600.webp` en `naam-1000.jpg`. In de bron schrijf je dan:

```html
<x-beeld src="naam" alt="Wat er te zien is" sizes="(max-width:900px) 100vw, 560px">
```

De generator maakt daar een volledige `<picture>` van, met de juiste afmetingen erbij
(tegen verspringende pagina's) en lazy loading. Zet `eager` erbij voor de eerste foto
boven de vouw — dat is er nu precies één, op de homepage.

## Structuur

```
build.py                  Generator
serve.py                  Lokale server met schone URL's
vercel.json               cleanUrls, cachekoppen, redirects van oude URL's
src/pages/                De bron van elke pagina
src/merk-sjabloon.html    Eén opmaak voor alle merkpagina's
src/film.html             De film: teksten en opmaak, via {{film}} op een pagina
src/doorsnede.html        De doorsnede van een onderdorpel, via {{doorsnede}}
src/vergelijking.html     Nieuw kozijn of herstellen, via {{vergelijking}}

index.html                Homepage                              (gegenereerd)
offerte.html              Het aanvraagformulier — de kern       (gegenereerd)
tekenblad.html            Tekenblad om te printen (op papier)   (gegenereerd)
kunststof-kozijn-herstellen.html  De belangrijkste SEO-pagina   (gegenereerd)
werkwijze.html            Zes stappen met foto's                (gegenereerd)
kosten.html               Prijzen en waar ze vandaan komen      (gegenereerd)
voorbeelden.html          Voorbeelden van ons werk              (gegenereerd)
veelgestelde-vragen.html  Alle vragen op één plek               (gegenereerd)
werkgebied.html           Regio's waar je gewerkt hebt          (gegenereerd)
vve-en-woningcorporaties.html                                   (gegenereerd)
voor-kozijnbedrijven.html Het verwijzingsmodel                  (gegenereerd)
over-iwrap.html           (gegenereerd)
contact.html              (gegenereerd)
kozijnmerken/             Hub + 8 merkpagina's                  (gegenereerd)
kozijncheck.html          Uitleg van de gratis kozijncheck      (gegenereerd)
rapport.html              Het opleverrapport, op /r/<id>        (gegenereerd, noindex)
max.html                  De Max-modus, op /max                 (gegenereerd, noindex)
404.html                  (gegenereerd)

css/style.css             Gedeeld: kleuren, typografie, knoppen, kaarten, header, footer
css/home.css              Alleen de homepage
css/content.css           Tekstpagina's
css/offerte.css           Alleen het formulier, ook het aanstreepscherm
css/tekenblad.css         Het tekenblad, op het scherm en geprint op A4
css/rapport.css           Het rapport en de kozijncheck-pagina
css/max.css               De Max-modus
css/film.css              De film (homepage en /werkwijze)
css/doorsnede.css         De doorsnede en de vergelijking eronder
css/iwrap-site.css        De kleine bewegingen, de kaart en het kozijn in 3D (zie Beweging)
js/main.js                Menu, voor/na-schuif, scroll-animaties
js/film.js                De film van 16 seconden op de homepage
js/doorsnede.js           Speelt de doorsnede één keer af als hij in beeld komt
js/iwrap-site.js          Kleine bewegingen die iets uitleggen, per pagina (zie Beweging)
js/kozijn-3d.js           Het kozijn in 3D op de homepage; gebouwd uit beweging/3d kozijn/
js/offerte.js             Het stappenformulier
js/fotos.js               Foto's verkleinen op de telefoon en bewaren in de browser
js/aanstrepen.js          Het aanstreepscherm (met de vinger op de foto)
js/rapport.js             Vult het rapport vanuit de API
js/max.js                 De Max-modus
js/vendor/                QR-code-bibliotheek (MIT), ongewijzigd
images/                   Elke foto als webp op drie breedtes, met een jpg als terugval
images/logo/              Het logo als SVG (liggend, licht, wit) en de oude PNG's
media/                    Videobestanden die op de site staan (de klusfilm)
favicon.ico, favicon.svg, apple-touch-icon.png, icon-192/512.png, site.webmanifest
                          Het icoon in het tabblad en op een telefoon

api/index.py              Vercel-ingang van de achterkant
backend/                  De achterkant: rapporten, kassa, mails (zie hieronder)
backend/data/             Kozijncheck, horren, prijzen, kleuren, winkelgegevens
tests/test_backend.py     Loopt de hele stroom door, van klus tot "past alles?"
prijslijst.py             Inkoopprijzen + marge -> verkoopprijzen voor de winkel
beweging/                 De bron van de animaties en video's (niet online, zie Beweging)
kozijnhorren/             kozijnhorren.nl: eigen site, eigen Vercel-project
video/                    Neemt de film op als MP4 (niet op de site, niet in git)
```

## Huisstijl

- **Kleur.** Mint (`--mint`, uit je logo) en antraciet (`--ink`). Daarnaast een terracotta
  (`--rust`) die uit de baksteen op je eigen foto's komt. Dat is geen willekeurige derde
  kleur: op de hele site staat terracotta voor "voor"/schade en mint voor "na"/hersteld.
- **Let op bij het mint.** `--mint` is voor vlakken, randen en iconen. Zodra er tekst op
  wit komt, gebruik je `--mint-ink` — `--mint` haalt met wit maar 1,7:1 en is dan
  onleesbaar.
- **Letters.** Koppen, menu, knoppen, opschriften en FAQ-vragen in **Montserrat** (sinds 17
  november 2026, zelf gehost in `css/fonts.css`, `--kop`); de lopende tekst in het lettertype van
  het apparaat (`--tekst`: San Francisco op een Mac en iPhone, Segoe UI op Windows, Roboto op
  Android), 18px. **Eén reeks maten** (compositieronde, 19 november 2026), op een breed scherm:
  h1 50px, h2 37px, h3 20px, de inleiding onder een kop 19,5px, lopende tekst 18px; op een
  telefoon 34 / 26 / 18px. In een kaart is de titel altijd `1.18rem` en de tekst `1.02rem` grijs.
  Maak een kop niet groter dan zijn kolom aankan: een kop mag niet op een los woord breken
  ("Kunststof / kozijnen / herstellen met"), en titels in een rij kaarten staan allemaal op één
  regel.
- **De stijl (november 2026, "iets meer Apple", zoals houtnerffolie.nl).** Licht en rustig:
  papier (`--paper`) met witte vlakken, een zachte **mintgloed** bovenaan elke pagina en
  achter de hero, een wit **doorschijnend menu** dat blijft staan, kaarten met een zachte
  rand in plaats van een schaduw, ronde knoppen in het donkere mint (`--mint-deep`), en
  gecentreerde kopjes boven de secties op de homepage. Het werkwijzeblok is licht, het
  slotblok mint, de voet licht; alleen "Waarom iWrap" is nog antraciet, voor de nadruk.
- **Voor oudere bezoekers.** Lopende tekst 18px, kleine teksten minstens 15px, grijze tekst
  (`--sub`) donker genoeg voor 7:1, knoppen minstens 54px hoog, geen piepkleine hoofdletters
  met spaties ertussen (de kopjes boven een titel zijn gewone letters in het mint), en het
  offerteformulier een maat groter. Zet er geen lichtgrijze of kleine tekst bij: sinds de
  audit (18 november 2026) is alle zichtbare tekst op de openbare pagina's minstens `.94rem`
  (15px). Teksten in de film schalen mee met de film (`cqw`), maar op de site nooit kleiner
  dan 15px (`max(.94rem, …)`); de opname (`.film.opname`) houdt de exacte maten. Alleen de
  letters in getekende illustraties (SVG) schalen mee met de tekening.
- **Uitlijning.** Op een breed scherm staan sectiekoppen gecentreerd boven een rij kaarten
  en links als er iets naast staat (een foto, of de pijltjes bij de reviews). Op een
  telefoon (tot 700px) staat alles links: gecentreerde alinea's lezen slecht. Sinds de
  uitlijnronde van 18 november 2026:
  - **Eén rand.** De kopbalk is even breed als de inhoud (`.nav` en `.wrap` allebei 1140px met
    24px marge): het logo staat recht boven de koppen, de offerteknop eindigt waar de inhoud
    eindigt, en op een telefoon staan logo, menu en tekst allemaal op 24px. Ook de lijn boven
    de onderste footerregel loopt van rand tot rand van de inhoud.
  - **Wat onder een gecentreerde kop staat, staat ook in het midden.** Zet het slot van een
    sectie (een korte zin en/of knoppen) in `<div class="sectie-voet">` of geef de knoprij de
    klasse `sectie-voet`: dan staat het op een vaste afstand onder de inhoud, in het midden
    onder een gecentreerde kop en links onder een linkse kop. Geen losse `style="margin-top"`
    meer. Een losse figuur direct onder de paginakop (/voorbeelden, /werkgebied) staat op de
    linkerrand, net als de kop.
  - **Witruimte tussen secties: één keer.** Elke sectie heeft boven en onder dezelfde ruimte.
    `markeer_vlakken()` in `build.py` geeft een sectie met dezelfde achtergrond als die ervoor
    de klasse `zelfde-vlak` (geen ruimte erboven) en de sectie direct onder de paginakop
    `na-hero` (samen één keer). Zo is de afstand tussen twee blokken overal even groot:
    116px op een breed scherm, 64px op een telefoon, en twee keer zoveel waar de achtergrond
    wisselt (aan elke kant van de kleurrand één keer). Wat als eerste of laatste in een sectie
    staat, voegt geen eigen marge toe.
  - **Lijstjes.** Gewone lijstjes in lopende tekst springen in; lijsten met een eigen opmaak
    (vinkjes, kruisjes, genummerde stappen, de artikelen van de voorwaarden) staan op de
    tekstrand. Op een telefoon vullen knoppen in een knoprij de regel, zodat gestapelde knoppen
    even breed zijn.
  - **Regellengte.** Lopende tekst niet breder dan zo'n 85 tekens: de inleiding onder een kop en
    op een paginakop `34em`, de slotzin van een sectie `35em`, de tekst in een kanttekening `36em`,
    en de tekstkolom naast een zijkolom (`.zij-indeling`) maximaal 660px; de zijkolom staat op de
    rechterrand. Let op: `ch` is in deze letter breder dan een gemiddeld teken (62ch is zo'n 94
    tekens), reken dus in `em`.
  - **Compositie.** Wat naast elkaar staat, is ongeveer even hoog. De homepage-hero heeft twee
    even brede kolommen (tekst en knoppen links, de voor/na-foto rechts) en daaronder een strook
    in dezelfde kolommen (`.hero-voet`: het reviewcijfer onder de tekst, de zes punten onder de
    foto). Een losse foto of tekening krijgt zijn uitleg of kop ernaast (/voorbeelden,
    /werkgebied) in plaats van een halflege rij. Lange rijen redenen staan in twee kolommen, niet
    in vier smalle. De korte zin bij knoppen (`.bijschrift`) staat altijd op een eigen regel.
  - **Controleren.** Na een wijziging in de opmaak: de afstanden tussen secties meten op 390,
    768 en 1440px (alleen 64/128, 65/131 en 116/232 zijn goed), en de pagina's bekijken met
    een schermafdruk die scherm voor scherm wordt gemaakt. Een schermafdruk van de hele pagina
    in één keer (`fullPage`) geeft in Chrome afwijkingen en is niet te vertrouwen. Bekijk de
    homepage ook op 1440x900 (een gewone laptop): de hele hero, met de strook eronder, past dan
    op het eerste scherm.
- **Deelafbeelding.** De homepage en /offerte delen `images/og/iwrap-voor-na-v1.jpg`
  (1200x630: logo, de kop van de homepage, de onderdorpel voor en na). Opnieuw maken met
  `python3 deelafbeelding.py`; geef een nieuwe versie een nieuw nummer (`/images/` staat een
  jaar in de cache). Andere pagina's tonen hun eigen foto (`ogimage`, de jpg-variant van
  1000px).
- **Logo.** Als SVG in `images/logo/` (`iwrap-logo-liggend.svg`, `-licht` voor donker,
  `-wit` voor op mint), gemaakt uit de officiële logobestanden. Het logo in de kop staat
  in de pagina zelf (`logo_kop()` in `build.py`), zodat het kan uitrollen. Alle andere
  versies (gestapeld, met tagline, PNG, deelafbeelding) staan in
  `~/Documents/iWrap/iWrap in beweging/5 - Logo's`.

## Het offerteformulier

### Het idee

Je wilt niet langs, en toch snel een offerte kunnen maken. Klanten vinden het lastig om
op te schrijven welke delen er moeten gebeuren, en ze zijn niet allemaal even handig met
een telefoon. Daarom kiest de klant zelf **hoe** hij laat zien wat er moet gebeuren, uit vier manieren:

| Manier | Voor wie | Wat de klant doet |
|---|---|---|
| **Foto en aanstrepen** (het snelst) | Wie denkt: ik maak een foto en streep het aan | Per kozijn een foto; daarna opent vanzelf een scherm waarop hij met zijn vinger aanstreept wat er moet gebeuren. Of hij tikt "het hele kozijn". Maten mogen erbij, hoeven niet. |
| **Foto en maten** (het preciest) | Wie een rolmaat pakt | Per kozijn een foto, en per deel de lengte: hij tikt "+ Onderdorpel" en typt `1,60`, tikt "+ Stijl", zet het aantal op 2 en typt `130`. Moet het hele kozijn, dan alleen breedte × hoogte. |
| **Op papier** | Wie liever met pen en papier werkt | Kozijnen natekenen (op een gewoon vel, of op het tekenblad van `/tekenblad`), arceren wat er moet gebeuren, en er een foto van maken. Een maattekening van de leverancier mag ook. |
| **Gewoon een mail** (zonder formulier) | Wie de andere drie niet lukken | Een uitleg in vier punten wat er in de mail moet, en een knop die een mail aan info@iwrap.nl opent met al die vragen erin. Plus een knop om het mailadres te kopiëren, voor wie met webmail werkt. De stappen hierna zijn dan niet nodig. Hetzelfde mailsjabloon zit achter de uitweg bovenaan het formulier. |

Daaronder staat sinds 17 november 2026 een vijfde, brede keuze: **Voor een complex of meerdere
woningen** (VvE, corporatie, beheerder). Geen kaarten per kozijn, maar de naam van de VvE of
organisatie, het aantal woningen, waar het complex staat, wat er moet gebeuren en eventueel
een paar foto's (`foto-1.jpg` …). "Voor wie" staat dan vanzelf op VvE. De mail heet
`Aanvraag VvE De Linde, Etten-Leur: complex van 36 woningen, opname`, en de klant krijgt te
horen dat we een opname komen inplannen (geen offerte op foto's). De knoppen op de VvE-pagina
openen het formulier met deze keuze al aangevinkt (`/offerte?manier=complex`).

**Bij alle drie hoort een foto van elk kozijn in zijn geheel.** Dat staat al op het
keuzescherm, zodat niemand erdoor verrast wordt. Daaraan zie je het profiel, de kleur en
of herstel kan.

Een aanklikbare kozijntekening (vorm kiezen, delen aantikken) is bewust **niet** gebouwd:
te veel kozijntypes en maten, en voor ouderen te ingewikkeld. Ook een aanvinklijst per
kozijn zit er niet in: klanten kennen "onderdorpel" en "stijl" wel, en met de lengte
erbij heb je meer aan wat ze zelf typen.

### De stappen

1. **Manier**: de drie kaarten hierboven. Wisselen kan later altijd; de foto's blijven staan.
2. **Kozijnen**: per kozijn een kaart met drie genummerde vragen: (1) de foto, (2) wat er
   moet gebeuren (aanstrepen of maten, afhankelijk van de manier), (3) waar het zit
   (begane grond, verdieping, dakkapel; per kozijn, want daar hangt de steiger van af).
   Onderaan: "Komt dit kozijn vaker voor, met hetzelfde werk?" Drie gelijke
   slaapkamerramen zijn dus één kaart met één foto. Bij "Op papier" in plaats van
   kaarten: foto's van de tekening, foto's van de kozijnen (genummerd) en waar ze zitten.
3. **Kleur**: welke kleur de kozijnen nu hebben (verplicht, met "Weet ik niet"), dezelfde
   houden of een andere, buitenkant/binnenkant/allebei, en of er rolluikkasten mee moeten.
4. **Gegevens**: naam, mail, telefoon, adres, voor wie (particulier, VvE, corporatie,
   bedrijf), wanneer (mag leeg), hoe ze iWrap kennen (mag leeg; bij "via mijn kozijndealer"
   ook welke dealer), opmerking.

Bij "Waar zit dit kozijn?" kiest de klant sinds 17 november 2026 uit begane grond,
1e verdieping, 2e verdieping of hoger en dakkapel, en (mag leeg) voorkant, achterkant of
zijkant: zo zie je meteen of iets hoog aan de achterkant zit. In `aanvraag.json` heten die
`waar` (`verdieping` = 1e, `hoog` = 2e of hoger) en `kant`; de korte vragen heten
`kleur_nu`, `zijde`, `rolluik`, `klant`, `wanneer`, `bron` en `dealer` (`details()` in
`backend/aanvragen.py` zet ze in de mail en de Max-modus).
5. **Versturen**: een overzicht met per kozijn een fotootje en wat er moet gebeuren, met
   bij elk blok een "Wijzig"-knop. Dan pas "Aanvraag versturen".

Klopt een kozijn nog niet, dan staat **bij die kaart** in gewone taal wat er ontbreekt
("Kies waar dit kozijn zit."), en de kop van de kaart wordt groen met "Compleet" zodra
alles er is. Maten mogen op elke manier worden getypt: `160`, `1,60` en `1.6` zijn
allemaal 160 cm, en naast het vak staat meteen "1,60 m" zodat de klant ziet dat het
klopt. Tot en met 10 lezen we als meters (`cm()` in `backend/aanvragen.py` en in
`offerte.js`, die twee moeten gelijk blijven).

### Het aanstreepscherm

Aanstrepen gebeurt op een eigen scherm dat de hele telefoon vult (`js/aanstrepen.js`).
Op een foto ín het formulier botst tekenen met scrollen: wie de pagina verschuift, zet
dan per ongeluk een streep. Het scherm gaat vanzelf open zodra er een foto gekozen is.
Er zijn drie knoppen (Ongedaan maken, Alles wissen, Klaar) en een link "Moet het hele
kozijn? Tik dan hier".

Er zijn **twee stiften**, bovenin het scherm te kiezen: **geel voor het kozijn** (de vaste
delen) en **rood voor een draairaam of deur** (wat opengaat). De gekozen stift heeft een
witte rand en een vinkje, en de uitleg zegt in één zin welke kleur wat is. Bij het openen
staat altijd geel klaar. Beide kleuren hebben een donkere rand: zonder die rand viel een
streep weg tegen baksteen, en daar zitten de meeste kozijnen in.

De strepen worden bewaard als lijnen in verhoudingen van de foto, met per streep de stift
(`{k: "kozijn" | "draai", p: [...]}`), en bij het versturen op ware grootte op de foto
gezet (`kozijn-1-aangestreept.jpg`). Rechtsonder op die foto staat een kleine legenda met
de kleuren die gebruikt zijn, zodat de foto ook los te begrijpen is. In de mail staat bij
het kozijn bijvoorbeeld "Aangestreept op de foto (geel = kozijn, rood = draairaam of
deur)", en in `aanvraag.json` staat het als `aanstreping: ["kozijn", "draai"]`.

### Foto's

`js/fotos.js` verkleint elke foto op de telefoon tot 1600 pixels (een telefoonfoto van
2 tot 12 MB wordt rond de 300 kB) en zet hem rechtop. De foto's worden in de browser
bewaard (IndexedDB), de antwoorden in localStorage: wie halverwege wegklikt, gaat later
verder waar hij was, mét foto's. Er gaat niets naar de server tot de klant op
"Aanvraag versturen" drukt.

### Versturen, en wat jij binnenkrijgt

In drie stappen (`backend/aanvragen.py`), zodat ook tien foto's op een matige
verbinding heel aankomen:

1. `POST /api/aanvragen`: de antwoorden. De server controleert alles en zegt welke foto's
   hij verwacht.
2. `PUT /api/aanvragen/<id>/fotos/<naam>`: elke foto apart, opnieuw geprobeerd als de
   verbinding hapert.
3. `POST /api/aanvragen/<id>/versturen`: alles compleet? Dan één mail aan jou en een
   bevestiging aan de klant. Nog een keer drukken stuurt niets dubbel.

**De mail aan jou** komt rechtstreeks in je eigen Outlook (zie "Mail via Microsoft 365"):

- Onderwerp: `Aanvraag Joke Jansen, Hilversum: 2 kozijnen, foto en maten`.
- Bovenin telefoon, mail, adres met een link naar Google Maps, de manier en de kleur.
- Per kozijn: waar het zit, hoe vaak het voorkomt, wat er moet gebeuren (bij maten in
  meters, met de opgegeven lengte al opgeteld) en welke foto's erbij horen.
- Onderaan "Samen": aantal kozijnen, opgegeven lengte, en hoeveel er op de verdieping of
  de dakkapel zitten.
- **Bijlagen** met een naam die zegt wat het is: `kozijn-1-foto.jpg`,
  `kozijn-1-aangestreept.jpg`, `kozijn-1-dichtbij.jpg`, `tekening-1.jpg`, plus
  `aanvraag.json` met alle gegevens.
- **Antwoorden** op die mail gaat naar de klant.

**Voor Claude (de offerte-ochtendronde):** de aanvraag is een gewone mail met gewone
jpg-bijlagen, dus die worden in de mailbox gelezen zoals elke andere mail met foto's. Lees
eerst `aanvraag.json`: daar staat alles als gegevens in (lengtes in centimeters, per
kozijn `regels` met deel, lengte en aantal, `aantal` = hoe vaak dat kozijn voorkomt,
`heel` = het hele kozijn). Bij de manier "streep" staat in `kozijn-N-aangestreept.jpg`
wat er moet gebeuren, bij "papier" op `tekening-N.jpg`; de `kozijn-N-foto.jpg` is altijd
het hele kozijn, voor profiel en kleur.

**De klant** krijgt een bevestiging met wat hij gestuurd heeft, en dat je een offerte met
een vaste totaalprijs stuurt. Bewust zonder termijn.

Op de server blijven een aanvraag en zijn foto's dertig dagen staan als reserve (een niet
verstuurde aanvraag twee dagen). De mail is het archief.

### De uitweg

Boven het formulier staat in gewone taal: *"Lukt het formulier u niet? Stuur ons gewoon
een mail."* Die mailtolink is voorgevuld met een kort lijstje. Lukt het versturen niet
(geen verbinding, server onbereikbaar), dan blijft alles staan en zijn er twee knoppen:
nog een keer proberen, of een mail met de antwoorden erin waar de klant zijn foto's bij
doet.

### Lokaal uitproberen

`python3 serve.py`, dan http://localhost:8010/offerte. Zonder Microsoft-koppeling komt
de mail in `.data/uitbak/` terecht: een HTML-bestand met de mail, en een map ernaast met
de bijlagen precies zoals ze verstuurd zouden worden. `python3 tests/test_backend.py`
loopt alle drie de manieren door, inclusief een ontbrekende foto en dubbel versturen.

### Valkuil bij het bewerken

Nederlandse teksten met een apostrof (`foto's`) in JavaScript altijd tussen dubbele
aanhalingstekens. `build.py` controleert dat, want die fout heeft het formulier een keer
stilgelegd. **Na elke wijziging in `js/`: open `/offerte` en kijk in de console.**

Tweede valkuil, ook een keer gebeurd (november 2026): een `var` met dezelfde naam als een
functie (`var ontbreekt` in `kozijnenGeldig`). `var` geldt voor de hele functie, dus de
functie `ontbreekt()` was daar onbereikbaar en stap 2 liep vast bij foto en aanstrepen.
Geef zo'n variabele een eigen naam, en loop na een wijziging alle routes helemaal door
(aanstrepen, maten, papier, complex), niet alleen de route die je aanpaste.

### Bedankt en het mailadres

Na het versturen staat het adres op `/offerte/bedankt` (eigen adres voor metingen, audit
F7); wie dat adres herlaadt, krijgt het gewone formulier (`vercel.json` en `serve.py`
sturen het naar `/offerte`). Het mailadres wordt in de browser net zo gecontroleerd als op
de server (`pattern` op `#email`), met de melding "Vul je volledige e-mailadres in,
bijvoorbeeld naam@voorbeeld.nl."

## Kozijncheck, Max-modus en het opleverrapport

Uitgewerkt uit het productplan "Horren op maat + kozijncheck" (september 2026). Bij elke
klus vult Max op zijn telefoon in tien minuten een kozijncheck in. De klant krijgt bij de
oplevering een persoonlijk rapport via een link of een QR-code.

| Waar | Voor wie | Wat |
|---|---|---|
| `/kozijncheck` | iedereen | Uitleg: zes onderdelen, stoplicht, voorbeeldrapport. Extra reden om voor iWrap te kiezen. |
| `/max` | Max | Invulscherm voor op locatie, plus de bestellingen van kozijnhorren.nl. Wachtwoord. |
| `/r/<id>` | de klant | Het opleverrapport. Niet vindbaar in Google, alleen met de link. |

**De zes onderdelen** (rubbers, kitwerk, glas, hang- en sluitwerk, horren, rolluiken) met
hun groen/oranje/rood en de adviestekst staan in `backend/data/kozijncheck.json`. De
Max-modus, het rapport én de uitlegpagina lezen daaruit. Een tekst aanpassen is daar één
keer doen en `python3 build.py`.

**Het rapport is meer dan de check.** Het is ook het opleverbewijs: wat er gedaan is,
welke folie, de opleverdatum en tot wanneer de garantie loopt (de termijnen komen uit
`FEITEN` in `build.py`). Daarnaast onderhoudstips voor de folie, een reviewknop (het
moment na de oplevering is het beste moment om een review te vragen) en, als de horren op
oranje of rood staan, een tip met een link naar kozijnhorren.nl. In die link zit de
horkleur die bij de folie hoort (`/bestellen?kleur=6009`, en bij een niet-standaardkleur
meteen de Luxe). De klant vult daar zelf de maten in; horren worden niet meer in de
Max-modus ingemeten. Het rapport noemt geen prijzen.

**Eerlijk invullen.** Bij de meeste klanten is bijna alles groen, en dat moet het rapport
ook laten zien; juist daardoor wordt een rood advies geloofd. De knop "Rest op groen" is
daarom een snelkoppeling voor wat je bekeken hebt, geen standaard.

### Zo werkt de Max-modus op locatie

De Max-modus heeft drie tabs, in de volgorde van een klus: **Aanvragen** (wat er via
de site binnenkwam), **Klussen** (kozijncheck en rapport) en **kozijnhorren.nl** (de
bestellingen).

1. `/max`, inloggen (de telefoon onthoudt het 120 dagen). Komt de klus uit een aanvraag
   van de site: **Aanvragen** > de aanvraag > **Klus aanmaken**. Klant en werk staan dan
   al ingevuld, en in de klus staat een link terug naar de aanvraag en de foto's. Anders:
   **Klussen** > **Nieuwe klus**.
2. Klant, oplevering (datum, wat gedaan, welke folie). De folie bepaalt ook de horkleur in
   de link naar kozijnhorren.nl, via de kleurentabel in `backend/data/folies.json`.
3. Kozijncheck: één tik per onderdeel. Bij oranje of rood een notitie en een foto.
4. **Rapport klaarzetten.** Daarna: laat de klant de QR-code scannen, of stuur de link
   via WhatsApp of mail.

Alles slaat vanzelf op. Zonder bereik bewaart de telefoon het en gaat het later alsnog
naar de server; de balk bovenin zegt wat er aan de hand is.

Zit de oude hor na het herstel te strak, of past hij niet meer bij het kozijn? Zet de horren in
de kozijncheck op oranje of rood: dan verschijnt **Nieuwe horren opmeten**. Die opent de
winkel op je telefoon met de kleur van de folie en je eigen code `MAX` (werkt altijd, zonder
instelling). Meet de openingen op, zet de horren in de winkelmand en stuur ze met **Naar je
klant** via WhatsApp naar de klant, of laat hem de QR-code scannen. De klant krijgt 5% korting
en betaalt zelf met iDEAL; de leverancier bezorgt bij hem thuis, dus je hoeft niet terug te
komen. Met **Nieuwe klant** is de mand weer leeg. In de Max-modus zie je per bestelling via
welke code hij kwam. Het opleverrapport geeft de klant pas een horrentip (met je code erin)
als de winkel open is (`"live"` in `winkel.json`). Zie `kozijnhorren/README.md`.

## De achterkant (`api/` en `backend/`)

Eén kleine Python-app zonder externe pakketten, voor iwrap.nl én kozijnhorren.nl:
rapporten, foto's, prijsberekening, bestellingen, betalen (Mollie), mails en een
dagelijkse taak voor herinneringen. Alle routes staan bovenin `backend/app.py`.

- **Lokaal** hangt `serve.py` hem onder `/api`. Zonder instellingen werkt alles: opslag
  in `.data/`, mails als HTML in `.data/uitbak/`, betalen via een testkassa, Max-modus
  op wachtwoord `test`. Lokale geheimen kun je in een bestand `.env` zetten.
- **Op Vercel** draait hij als functie (`api/index.py`) en slaat hij op in Upstash Redis.
- **Testen:** `python3 tests/test_backend.py` loopt de hele stroom door: een
  offerteaanvraag op alle drie de manieren, en van klus tot "past alles?", tegen een
  lege tijdelijke map.

Belangrijke keuzes:

- De kassa rekent de prijs altijd zelf opnieuw uit; wat de browser zegt telt niet.
- Betaalde bestellingen gaan **niet** vanzelf naar de leverancier zolang
  `LEVERANCIER_AUTOMATISCH` op `nee` staat. Max drukt op "Naar leverancier". Zet het pas
  op `ja` als de eerste twintig bestellingen goed gegaan zijn.
- Zolang er geen leverancier gekozen is, gaat de leveranciersmail naar Max zelf.
- Automatische mails: bevestiging na betaling, "onderweg" als Max op verzonden zet, en
  "past alles?" vijf dagen later.

## Beveiliging

- **De koppen staan in `vercel.json`** en gelden voor elke pagina en voor de API. `serve.py`
  stuurt ze lokaal ook mee, dus wat de browser online tegenhoudt, zie je lokaal al in de console.
- **Content-Security-Policy:** de site laadt alleen scripts, stijlen, lettertypen en
  beelden van zichzelf. Komt er ooit iets van buiten bij (een YouTube-video, een kaart van
  Google, een chatknop), dan werkt dat pas als die bron in de regel in `vercel.json` staat.
  Het ene script dat in de pagina zelf staat (`HEAD` in `build.py`) mag via zijn hash;
  `build.py` houdt die hash in `vercel.json` zelf bij.
- **Alleen de gebouwde site staat online.** De bron (`src/`), de generator, de README en
  LIVEGANG.md staan in `.vercelignore`. `backend/` moet mee omdat de API erop draait;
  een redirect in `vercel.json` zorgt dat die bestanden niet op te vragen zijn. Een nieuw
  bestand in de root dat niet voor bezoekers is, hoort ook in `.vercelignore` (met een
  schuine streep ervoor, anders valt een gelijknamig bestand in `backend/` ook weg).
- **Geheimen** staan alleen in Vercel (omgevingsvariabelen) en lokaal in `.env`, nooit in
  de repo.

## Livegang

Alles wat er voor de echte domeinen ingesteld moet worden, voor alle vier de sites, staat
in **[LIVEGANG.md](LIVEGANG.md)**: in volgorde, met wie wat doet. Dat is de enige lijst.
Komt er iets bij, dan komt het daar.

## Reviews

Eén bron, live op alle vier de sites.

- **`reviews.json`** is de stand van de laatste build: cijfer, aantal, een handvol
  reviews en de Place ID van iWrap. Die stand staat in de html, ook voor Google zelf (de
  structured data). `build.py` ververst hem bij het bouwen, hooguit eens per uur: van
  Google als de sleutel lokaal staat, anders van de live site. Handmatig kan ook:
  `python3 reviews.py`. Offline of zonder sleutel blijft hij gewoon staan; een build gaat
  hier nooit op stuk.
- **`/api/reviews`** (`backend/reviews.py`) is de live stand. Met `GOOGLE_PLACES_API_KEY`
  in Vercel haalt hij cijfer, aantal en de nieuwste reviews rechtstreeks bij Google,
  hooguit eens per drie uur. `js/main.js` zet die stand in elk cijfer op de pagina
  (`[data-rv]`) en zet nieuwe reviews vooraan in de reviewstrook. kozijnwrap.nl,
  houtnerffolie.nl en kozijnhorren.nl halen hetzelfde adres op.

**Waar ze staan.** Op iwrap.nl: een badge in de kop van elke pagina ("4,9 uit 84
Google-reviews, in 12 jaar duizenden kozijnen hersteld"), de reviewstrook onderaan bijna
elke pagina (acht reviews om doorheen te schuiven, elke kaart opent die review op Google),
het pilletje op de foto's in de afsluitblokken, en de footer. Het opleverrapport heeft een
knop die meteen het venster opent om een review te schrijven. Op kozijnwrap.nl: twee
reviews in het iWrap-blok, het cijfer in de uitkomst van de keuzehulp en bij de
offerteknop. Op houtnerffolie.nl: bij beide offerteblokken. Op kozijnhorren.nl: Over ons
en de FAQ.

**Hoe de omvang erbij staat.** Nooit als "duizenden klanten": naast "84 reviews" gaat een
lezer dan rekenen. Wel in kozijnen en jaren ("in 12 jaar duizenden kozijnen hersteld"), en
waar ruimte is met de uitleg erbij: "een deel van die klanten schreef er een review over".
Het aantal jaren rekent zichzelf uit vanaf 2014, het jaar dat iWrap begon (`opgericht` in `build.py`, en hetzelfde
jaartal in de build van kozijnwrap.nl en kozijnhorren.nl; op houtnerffolie.nl staat "sinds
2014").

Alleen reviews met vier of vijf sterren en een echte tekst (40+ tekens) komen in de rij.
Dat staat er sinds 22 december 2026 ook bij ("een selectie van vier en vijf sterren"): wie
reviews uitkiest, moet dat zeggen. Het cijfer en het aantal zijn altijd de echte.

**De sleutel aanmaken** (eenmalig, een kwartiertje):

1. Ga naar console.cloud.google.com en maak een project, bijvoorbeeld "iwrap-reviews".
2. Koppel facturering. Google vraagt een betaalmethode, ook als je binnen het gratis
   gebruik blijft.
3. APIs & Services > Library > **Places API (New)** > Enable.
4. Credentials > Create credentials > API key. Daarna Edit > API restrictions > alleen
   *Places API (New)*.
5. Quotas: zet het aantal aanvragen per dag op 50. Dan kan het nooit iets kosten.
6. Vercel > iwrap-website > Settings > Environment Variables: `GOOGLE_PLACES_API_KEY` met
   de sleutel als waarde. Daarna Redeploy. **Nooit in de repo zetten, die is openbaar.**
7. Controleer `https://iwrap.nl/api/reviews` (voor de overstap:
   `https://iwrap-website.vercel.app/api/reviews`): daar moet `"bron": "google"` staan. De
   Max-modus laat het ook zien.

Google laat van deze aanvragen ongeveer 1.000 per maand gratis; de site doet er hooguit
zo'n 250. Kijk bij het aanmaken even of dat nog klopt.

**Waarom niet de Trustindex-widget?** Die draait op je huidige site en is wél live, maar
het is een extern script dat de pagina vertraagt en dat verdwijnt zodra iwrap.nl deze
site serveert. Deze opzet houdt de site snel en de reviews in je eigen beheer.

## De film op de homepage

Een film van 16 seconden **in 3D**, met hetzelfde crème kozijn, dezelfde lucht en zon als de
rest van de site. **Sinds 19 november 2026 draait hij om de aanvraag** (Max: "Ja, begin daarmee",
na de review van de drie sites): dat is wat de site van een bezoeker vraagt, en de drie
herstelstappen stonden al op zeven andere plekken. De hoofdstukken (tijden in `WBLOKKEN`):

| Tijd | Links in beeld | In het beeld |
|---|---|---|
| 0-2 | Zo begint het | Het verweerde kozijn van dichtbij, met twee ringen om de schade. Dezelfde kleur als nieuw, maar dof, gebarsten en loslatend (`WFOLIE`: wat meer stukjes die loslaten dan elders, zodat "voor" ook op een telefoon duidelijk anders is dan "na") |
| 2-4,3 | Stap 1 · Foto | Een telefoon fotografeert **het hele kozijn** in de gevel (kader eromheen, "Het hele kozijn in beeld"), daarna een vinkje, zoals in het formulier |
| 4,3-8 | Stap 2 · Aanstrepen | Het streepscherm van het formulier: "Streep aan wat er moet gebeuren", de stiften Kozijn en Draairaam of deur. Een vinger trekt geel over de linkerstijl en de onderdorpel, kiest rood en trekt een streep rond het draairaam, en tikt op Versturen: "Verstuurd". Kleuren, dikte en rand van de strepen zijn die van `js/aanstrepen.js` |
| 8-10,6 | Stap 3 · Vaste prijs | De offerte met dezelfde aangestreepte foto, "Vaste totaalprijs", de werkzaamheden en "Totaal: Vast bedrag" (nooit een bedrag) |
| 10,6-13,6 | Stap 4 · Het werk | Kort, in 3D: de oude folie eraf met warmte, een zachte overgang (`WDIP`; daarin gaan de lijmresten eraf en wordt alles vetvrij, het gereedschap daarvan laten we weg), dan de nieuwe folie met de rakel |
| 13,6-14,6 | Klaar | Glans over de nieuwe folie, het label Na |
| 14,6-16 | (eindkaart) | Logo, drie punten, het reviewcijfer en de knop naar de offerte (HTML) |

Op 22 december 2026 ging hij van 22 naar 16 seconden: de afspraakkaart (dag, monteur, busje) is
eruit, omdat die niets uitlegde wat de bezoeker moest weten, en de rest loopt iets vlotter.

Het beeld tekent `js/kozijn-3d.js` (bron: `beweging/3d kozijn/src/g-werkwijze.js`; de tijden
van de telefoon en de kaarten staan in `WK`, die van het werk in `WT`); `js/film.js` speelt hem
af en laat de teksten links meelopen. Laad `kozijn-3d.js` daarom vóór `film.js`. De poster is
`images/werkwijze-3d-start-v2-*`, zonder WebGL staat er `werkwijze-3d-eind-v2-*` (gemaakt met
`poster.py` in `beweging/3d kozijn`, op 1600×1455, en verkleind). Hij speelt vanzelf af zodra hij
in beeld komt, pauzeert als je wegscrolt en blijft aan het eind op de eindkaart staan. Wie op zijn
telefoon "minder beweging" aan heeft staan, ziet meteen het eindbeeld met een afspeelknop.

**Waar hij staat.** Op de homepage in het donkere werkwijzeblok, en dat blok staat bewust
direct onder de hero: eerst het resultaat (de voor/na-schuif), meteen daarna hoe het gaat.
Op `/werkwijze` staat sinds 22 december 2026 de klusfilm (zie verderop): twee keer dezelfde
film voegde niets toe. Hij komt op de pagina via `{{film}}` in de bron; build.py zet daar
`src/film.html` neer. Elders erbij zetten is
dus één regel `{{film}}` plus `"film"` in de css- en js-lijst van die pagina (hij kan maar
één keer per pagina).

- **Teksten** staan in `src/film.html`, als blokken in `.film-tekst`.
- **Tijden** (wanneer welk blok komt) staan in `WBLOKKEN` in `g-werkwijze.js`. Het laatste blok
  is de eindkaart, het blok ervoor "Klaar" (daar komt het label Na); `film.js` rekent vanaf het
  eind, dus een hoofdstuk erbij of eraf kan zonder `film.js` aan te passen. 
- **Het beeld** tekent `js/kozijn-3d.js` live, in WebGL. Alles is een functie van de tijd:
  `teken(t)`. Er zit dus geen videobestand op de site.

**De MP4** (om te delen via WhatsApp, mail of met dealers) wordt uit precies die code
opgenomen, zodat site en video nooit uit elkaar lopen. Na een wijziging:

```bash
python3 build.py
cd video && npm install && npm run opname
```

Dat levert `video/iwrap-zo-werkt-het.mp4` op: 1920×1080, 23 seconden (de eindkaart
blijft in de video een seconde langer staan), zonder geluid. Het script gebruikt je eigen
Google Chrome en start zelf een server op poort 8011. Met `node opname.mjs --beelden 0,8,15`
krijg je losse PNG's in `video/beelden/` om een moment te bekijken.

## 25 jaar zon: op /levensduur-kozijnfolie

(Tot 22 december 2026 op de homepage. Daar stonden twee 3D-animaties onder elkaar; deze hoort bij de
vraag hoe lang folie meegaat.)

Een animatie van een **nieuw crème kozijn** (houtnerffolie, zijdeglans) waar **25 jaar zon**
overheen gaat. Tot 17 november 2026 was dit de hero; nu staat hij in het blok "Waarom herstellen
werkt". De zon loopt over een boog boven het kozijn en het licht in 3D komt van diezelfde plek: de
schaduwen draaien mee als bij een zonnewijzer. Het eerste jaar gaat rustig (dag en schemer), daarna
steeds sneller; dan trekt de zon een spoor en schommelt het licht nauwelijks nog, zodat er niets
knippert. De teller linksboven telt de boogjes (jaren). De folie verliest eerst zijn glans en wordt
dof en krijtig, en in de laatste jaren komen de barsten en de stukjes die loslaten (`ZFOLIE`, net als
in de werkwijzefilm: duidelijk versleten na 25 jaar). **Hij verkleurt niet**: oud en nieuw hebben
dezelfde kleur, de folie verweert alleen (Max, 16 november 2026). Bij 25 jaar zoomt hij in ("het
kozijn zelf is nog goed"). **Sinds 19 november 2026 is het herstel kort, in één haal** (zoals "van
beschadigd naar mooi"): voorop krult de oude folie eraf, vlak erachter rolt de nieuwe erop, eerst de
dorpel en dan de stijl ("Oude folie eraf, nieuwe erop. Het kozijn blijft zitten."). Hoe het werk echt
gaat, staat in de werkwijzefilm; deze animatie vertelt waarom herstellen werkt. Tot slot schijnt de
zon weer op een kozijn als nieuw. 14,2 seconden (was 18,6); speelt één keer en blijft op het
herstelde kozijn staan. Idee van Max (16 november 2026).

- Crème op een blauwe lucht, zodat het kozijn afsteekt. De folie is `ZFOLIE` in `f-zon.js`: de kleur
  van `FOLIE.cremeZon` in `c-motor.js` (`oud` = `nieuw`: geen kleurverschil), met `schil` 2,2 (meer
  stukjes die loslaten) en `vuil` 0,3. Antraciet kan ook
  (`FOLIE.antraciet`), maar daar wordt de oude folie grijs, en dat is verkleuren.
- Hetzelfde script en dezelfde motor als dat kozijn (`js/kozijn-3d.js`), met een eigen tijdlijn:
  `beweging/3d kozijn/src/f-zon.js` (tijden, teksten, camera, zon en lucht). De folie die
  verweert staat in `b-shaders.js` (`folieOud`), de lucht met de zonnebaan in `FS_ACHTER`.
  Na een wijziging: `python3 bouw.py` in die map en `kozijn3d.js` kopiëren naar `js/kozijn-3d.js`.
- De poster (het beginbeeld, tot het script tekent; ook voor wie geen WebGL heeft) is
  `images/kozijn-zon-creme-*.webp`, gemaakt met
  `python3 poster.py kozijn3d.js iwrapKozijnZon 1600 1600 0 uit.png` en daarna verkleind naar
  640, 1000 en 1600. Hij is maar 7 tot 26 kB en staat als preload bovenaan de homepage.
- Teller, ondertitel en de drie knoppen (Nieuw, 25 jaar zon, Hersteld) zijn HTML; de opmaak staat
  in `css/iwrap-site.css` onderdeel 13. Een klik op een knop speelt vanaf dat deel.
  Met "minder beweging" aan staat hij meteen op het herstelde kozijn en tonen de knoppen een
  stilstaand beeld.
- De echte voor/na-schuif ("heel belangrijke verkoopfoto", Max) staat sinds 17 november 2026 weer
  in de hero.
- De video om te delen (vierkant, 1080×1080, met teller en ondertitels in beeld) is
  `video/iwrap-25-jaar-zon.mp4`, gemaakt met
  `python3 render_video.py '[{"src": "kozijn3d.js", "obj": "iwrapKozijnZon", "w": 1080, "h": 1080, "video": 1, "uit": "<pad>.mp4", "bitrate": 9000000, "samples": 4}]'`
  in `beweging/3d kozijn`; een kopie staat in `~/Documents/iWrap/iWrap in beweging/3 - Video's/`.

## Het kozijn in 3D, de doorsnede en de vergelijking

**Let op:** dit 3D-kozijn (`iwrapKozijn3D`) staat sinds 17 november 2026 niet meer op de homepage. De beschrijving hieronder geldt voor het
bestand en de video's. **Op de homepage** (blok "Waarom herstellen werkt") stond een hoek van een crème kozijn in
3D (dezelfde motor als de hero hierboven): eerst de verweerde folie, dan de lagen (folie, lijmlaag, kunststof profiel) en dan de
drie vaste stappen: toplaag eraf met warmte, lijmresten eraf met de krabber en vetvrij met
een doek, nieuwe folie met de rakel. Bijna 29 seconden; hij speelt één keer als hij in
beeld komt, pauzeert als je wegscrolt en blijft op het herstelde kozijn staan. De stappen
ernaast lopen mee en zijn aan te klikken. `js/kozijn-3d.js` tekent met WebGL; zonder WebGL
toont de CSS een foto van het herstelde kozijn (`images/kozijn-3d-eind-v2.jpg`), en tot het
script tekent het beginbeeld (`images/kozijn-3d-start-v2.jpg`). Sinds 16 november 2026 staat
hij buiten, net als de hero en de werkwijzefilm: blauwe lucht, de zon linksboven en crème folie
die verweert maar niet verkleurt (`opties.buiten = false` geeft de oude lichte studio). De opmaak staat in
`css/iwrap-site.css` (onderdeel 12). Aanpassen: zie Beweging.

**Op `/kunststof-kozijn-herstellen`** staat een doorsnede van een onderdorpel met
dezelfde drie stappen: de oude folie rolt eraf, de krabber en de doek maken de ondergrond
schoon en vetvrij, de nieuwe folie rolt uit met de rakel. Hij speelt één keer af als hij in
beeld komt en blijft dan op de nieuwe folie staan; een klik op een stap speelt die stap.
Wie "minder beweging" aan heeft ziet meteen het eindbeeld.

- De tekening en de stapteksten staan in `src/doorsnede.html`, de overgangen in
  `css/doorsnede.css`. De kleur is antraciet, de meest voorkomende foliekleur.
- De folie is veel dikker getekend dan hij is. Het bijschrift zegt dat; laat dat staan.
- Daaronder staat `src/vergelijking.html`: een nieuw kozijn tegenover herstellen,
  **zonder bedragen**. Elke regel daarin stond al elders op de site. Zet er geen nieuwe
  beweringen bij die je niet zelf gecontroleerd hebt.

Daarnaast heeft `/dakkapel-kozijnen` een getekende illustratie bij "Hoe we erbij
komen" (valbeveiliging, ladder of steiger, een paar pannen eraf), en heeft elk donker
afsluitblok (`.slot.met-beeld`) rechts een echte werkfoto met het reviewcijfer erop.

## De klusfilm op /werkwijze

Bovenaan **Werkwijze** staat de klusfilm: *van aanvraag tot afgeleverd kozijn*, 30 seconden
(v5, 22 december 2026; v4 duurde 56 seconden en stond op Over iWrap). Iemand ergens in
Nederland stuurt een foto en krijgt een vaste prijs, er komt één monteur (zo gaat het bij
iWrap; Max, 15 november 2026), en dan de drie vaste stappen van dichtbij, tot de oplevering en
de eindkaart. De korte versie is `SC.klusKort` in `beweging/src/film2.src.js` (`TEMPO` bepaalt
hoe snel elk stuk loopt). Als de film is afgelopen, schuift onderin een balk omhoog met de
knop naar de offerte (`js/iwrap-site.js`, onderdeel 7).

- **Ondertitels als tekst.** De versie op de site heeft geen ondertitels in het beeld: die
  waren op een telefoon zo'n 7 pixels hoog. Ze staan nu als tekst onder de video
  (`<p class="video-zin" data-ondertitels='[[van, tot, "tekst"], …]'>` in
  `src/pages/werkwijze.html`); `main.js` zet de juiste zin neer terwijl de film speelt. De
  tijden komen uit de film zelf (`captions` in `beweging/src/film.src.js` en `film2.src.js`):
  verander je daar een zin of een tijd, pas hem dan ook in de pagina aan.
- Het bestand is `media/iwrap-klusfilm-v5.mp4` (1280×720), de poster
  `images/klusfilm-poster-v5.jpg` (de oplevering). Sinds v4 (16 november 2026)
  staat het close-up van het werk buiten, zoals de hero: blauwe lucht en crème die niet verkleurt. Ze hebben een versienummer
  omdat `/media/` dertig dagen en `/images/` een jaar gecachet worden: een nieuwe versie
  krijgt dus een nieuwe naam. Gerenderd zonder ondertitels met
  `python3 tools/render.py '[{"scene":"klusKort","opts":{"ondertitels":false},"w":1920,"h":1080,"out":"<uit>.mp4","codec":"h264","samples":4}]'`
  (in `beweging/`, na `python3 tools/build.py`; ruim 7 minuten) en verkleind met
  `video/node_modules/ffmpeg-static/ffmpeg -i <uit>.mp4 -vf scale=1280:-2 -c:v libx264
  -preset slow -crf 28 -pix_fmt yuv420p -movflags +faststart -an media/iwrap-klusfilm-v5.mp4`.
  De versie mét ondertitels in beeld, om te delen via WhatsApp of mail, staat in
  `~/Documents/iWrap/iWrap in beweging/3 - Video's/Liggend 16x9/`.
- Hij laadt pas als hij in beeld komt (`preload="none"`), speelt dan zonder geluid af,
  pauzeert als je wegscrolt en blijft aan het eind op de eindkaart staan. Dat gedrag zit
  in `main.js` en werkt voor elke `<figure data-video>`.
- In de structured data van de pagina staat een `VideoObject`. Vervang je de video, pas
  dan daar ook de `uploadDate` aan. Let op: `/media/` wordt dertig dagen gecachet; geef
  een nieuwe versie dus een nieuwe naam.
- Lokaal (`serve.py`) kun je in een video niet doorspoelen; op Vercel wel.

## Mail via Microsoft 365

iwrap.nl draait op Microsoft 365 (de MX wijst naar outlook.com). De site mailt daarom
rechtstreeks vanuit info@iwrap.nl, via Microsoft Graph: geen Make, geen Resend, geen
abonnement. Alles wat de site verstuurt staat daarna in je verzonden items, en een
offerteaanvraag komt in je eigen inbox binnen met de foto's als echte bijlagen.

Eenmalig instellen, ongeveer tien minuten, met je beheerdersaccount:

1. Ga naar **entra.microsoft.com** > *Applications* > *App registrations* > *New
   registration*. Naam: `iwrap-website`. Accounttype: alleen deze organisatie. Geen
   redirect-URL. *Register*.
2. Noteer op de overzichtspagina de **Application (client) ID** en de **Directory
   (tenant) ID**.
3. *Certificates & secrets* > *New client secret*, geldig 24 maanden. Kopieer meteen de
   **Value** (die zie je maar één keer). Zet in je agenda wanneer hij verloopt.
4. *API permissions* > *Add a permission* > *Microsoft Graph* > *Application
   permissions* > `Mail.Send` > *Add*. Daarna **Grant admin consent**.
5. In Vercel (Settings > Environment Variables): `MS_TENANT_ID`, `MS_CLIENT_ID`,
   `MS_CLIENT_SECRET`. Optioneel `MAIL_AFZENDER` (standaard `info@iwrap.nl`). Opnieuw
   deployen.
6. In de Max-modus staat bij Status of de mail gekoppeld is.

`Mail.Send` mag in principe namens elke mailbox in je organisatie versturen. Heb je meer
mailboxen dan info@iwrap.nl, beperk de app dan tot die ene met een *application access
policy* in Exchange Online (`New-ApplicationAccessPolicy`, documentatie van Microsoft).
Met alleen info@iwrap.nl hoeft dat niet.

Zolang dit niet is ingesteld komt alles in `.data/uitbak/` terecht (lokaal), of gaat het
op Vercel verloren. **Zet de site dus pas live als de koppeling werkt.**

## Wat er nog moet gebeuren

**Voor de livegang:** zie [LIVEGANG.md](LIVEGANG.md). Hieronder alleen de achtergrond.

**Waarom de overstap zo is opgezet (Google houdt je posities):**

- **iwrap.nl zonder www is het hoofdadres.** Zo kent Google je site nu: de WordPress-site
  heeft `https://iwrap.nl/` als canonical en stuurt www door naar iwrap.nl. De nieuwe site
  gebruikt daarom overal `https://iwrap.nl` (canonical, sitemap, structured data, de
  koppeling met de winkel). Zet in Vercel bij Domains **iwrap.nl** als hoofddomein en
  **www.iwrap.nl** als doorverwijzing naar iwrap.nl. Andersom zou Google elke pagina op
  een nieuw adres zien.
- **Alle 18 pagina's die Google van de oude site kent** (uit de Yoast-sitemaps) komen op
  de nieuwe site op een echte pagina uit: dezelfde URL, of een 301 naar de pagina die
  erop lijkt (de portfolio's naar `/voorbeelden`, drie ervan naar hun eigen project
  daar). Getest op 24 oktober 2026.
- **De Vercel-testadressen** (`*.vercel.app`) sturen de kop `X-Robots-Tag: noindex` mee
  (`vercel.json`), zodat Google ze niet naast iwrap.nl gaat tonen. Op iwrap.nl zelf geldt
  die kop niet.
- De oude site draait op URL's mét slash (`/werkwijze/`), deze op URL's zónder
  (`/werkwijze`). `vercel.json` heeft `trailingSlash: false`, dus Vercel stuurt de oude
  variant automatisch door met een 301. De vier bestaande URL's
  (`/kunststof-kozijn-herstellen`, `/werkwijze`, `/over-iwrap`, `/contact`) zijn
  ongewijzigd overgenomen — dáár zit je ranking, dus die moeten blijven.
- In `vercel.json` staan alvast redirects voor een paar URL's die mensen intypen
  (`/prijzen`, `/faq`, `/kozijnherstel`). Kom je in Search Console andere oude URL's
  tegen met inkomende links, zet ze daar dan bij.

**Later, als je zin hebt:**

- **Voor/na-foto's vallen over elkaar** (26 november 2026, Max: "dat de voor- en na-foto vanuit
  dezelfde hoek genomen lijken te zijn", in redelijkheid). Elke voorfoto is in perspectief op de
  nafoto gelegd, met punten die op beide foto's hetzelfde zijn (het verstek, de randen van de
  dorpel, tegelvoegen) en waar dat hielp fijn bijgesteld op de randen. Hoe en met welke punten:
  `voor-na/paren.py` (`python3 voor-na/paren.py [naam]` zet ze opnieuw in `images/`; per paar een
  controle in `.data/voor-na/`). Is de voorfoto van een iets ander punt genomen (hoger, dichterbij,
  meer van opzij), dan zijn de vlakken van het kozijn (stijl, bovenkant en voorkant van de dorpel,
  het glas dat dieper ligt) op de twee foto's niet even groot en kan één perspectief ze niet
  allemaal goed leggen. Dan legt `voor-na/vervorm.py` de voorfoto **per rand** op zijn plek: elke
  rand die op beide foto's te zien is wordt gevolgd (of met de hand opgemeten als hij niet te
  volgen is) en een gladde vervorming legt ze op elkaar ("lijnen" in `paren.py`). Zo gedaan op 28
  november 2026 bij de groene en de witte dorpel (Max: "deze 2 kloppen niet goed") en bij de twee
  hoeken. Controleer het altijd met het oog (de controle in `.data/voor-na/`): de getallen die
  `paren.py` afdrukt kunnen bij een smalle rand naast een sterkere rand verkeerd meten.
  Op de site: `{{schuif:naam|sizes|alt voor|alt na|positie}}` met `images/project-<naam>-voor` en
  `-na`; de positie zet de schuif zo dat de schade bij het openen te zien is. Een paar dat al online
  staat krijgt bij een nieuwe versie een nieuwe naam (`-v2`, `-v3`), want `images/` staat een jaar in
  de cache. De twee hoeken zijn zo breed in beeld als de voorfoto toelaat (Max: "kunnen deze wat verder
  uitgezoomd?"), maar wel 4:3: vierkant wilde hij niet ("maak ze niet vierkant"). De schuif neemt de
  maat van de foto over. **De hero blijft de schuine dorpel met het opgekrulde stuk
  folie** (`voor-gebarsten-dorpel`, ook bovenaan `/voorbeelden`): Max vindt die foto veel beter dan
  een frontale die preciezer over elkaar viel (26 november 2026). Niet vervangen zonder te vragen.
- **De paren op `/voorbeelden`.** Sinds 28 november 2026 alleen de schuiven, met per foto een kort
  bijschrift (welk deel, welke kleur); geen uitleg erbij (Max: "het spreekt voor zich wat er aan de
  hand is"), geen De Wissel (die staat nog wel op de VvE-pagina) en geen werkstappen (die staan op
  `/werkwijze`), en geen "Meer opgeleverd werk". In rijen van drie (Max: "doe de voorbeelden in
  rijen van 3 naast elkaar"; `content.css`, "Voorbeelden op /voorbeelden"), allemaal 4:3 (Max: "maak ze
  niet vierkant"): de hero-foto, de opengescheurde hoek, de hoek tegen de muur, een klein raam, groen
  (RAL 6009), antracietgrijs
  (RAL 7016), een witte verbinding, een crème onderdorpel en een witte onderdorpel van voren
  (Sony-foto's DSC05993 en DSC06101: op beide zie je de afstandhouder in het glas, dus van dezelfde
  hoogte genomen). De opengescheurde hoek komt uit de originelen in "voor na kozijn 2" (5 maart
  2026); de nafoto IMG_6539 is net als de voorfoto recht van voren genomen, de andere nafoto's meer
  van opzij. De crèmewitte kozijnen
  zijn eruit (op de voorfoto stond een raam open; oude link gaat naar `#projecten`). De
  originelen staan in Documents/iWrap/.../foto's voor website. Greefa, de Avery-fabriek en de
  villa zijn bewust weggelaten (facadefilm), de groene deur ook (alleen de dorpels waren
  hersteld, op de foto lijkt het paneel van kleur veranderd). Komt er ooit weer tekst bij: over hoe
  het eruitziet, nooit over water of lekkage, en zonder datums. Een voorfoto moet echt schade laten
  zien: glad wit of helemaal geel is de tussenstap (oude folie of lijm er al af), niet gebruiken
  (Max, 26 november 2026). Altijd zonder EXIF opslaan (daar zit de GPS van het huis in).
- **Voorbeelden en klachten op de homepage zijn één blok** (28 november 2026, Max: "op de homepagina
  wil ik de voorbeelden ook met sliders. kies hiervoor de 3 beste voorbeelden ... en combineer het ook
  meteen met het blok van [de klachten]. dat maakt alles iets compacter"). Direct onder de hero: drie
  voor/na-schuiven naast elkaar, elk bij de klacht die je op de voorfoto ziet: groen (verweerd of
  gebarsten), de witte dorpel van voren (folie laat los) en de opengescheurde hoek (je ziet er iets geels
  onder). "Dit herken ik" eronder gaat naar `/offerte?klacht=...`, zodat de klacht in de aanvraag staat
  (`offerte.js`, `KLACHTEN`); de andere drie klachten staan eronder als knopjes. Opmaak: `home.css`,
  "Herken je dit?". De vier klusfoto's die naar `/voorbeelden` linkten en de zes klachtkaarten (met de
  ring om de schade) zijn daarmee weg. Op `/voorbeelden` licht een voorbeeld nog steeds even op als je
  er via `#naam` op komt (`content.css`, `iwrap-site.js` 2).
- **Meer merkpagina's.** Eén regel in `MERKEN` per merk. Kandidaten: Rehau, Deceuninck,
  Aluplast, Salamander.
- **Werkgebied uitbreiden.** In `REGIOS` in `build.py` staan alleen plaatsen waar je
  echt geweest bent. Hou dat zo — een lijst met alle Nederlandse gemeenten wordt door
  Google als spam gelezen en werkt averechts.
- **Geen analytics ingebouwd.** Wil je zien hoeveel aanvragen er binnenkomen en waar ze
  vandaan komen, dan is Vercel Analytics één regel werk.

## Beweging

Alles beweegt op dezelfde manier: `--beweeg` (de uitloop), `--kort` en `--middel` in
`:root` van `style.css`. Gebruik die voor nieuwe overgangen in plaats van losse tijden.

- **Inschuiven bij scrollen:** zet `verschijn` op een blok. Is het een raster of rij (grid
  of flex, of `.faq`), dan komen de kaarten erin één voor één binnen; anders het blok zelf.
  Wat bij het laden al in beeld staat, wordt nooit verborgen. `main.js` regelt dit met
  `.wacht` en `.verschijnt`.
- **Telefoonmenu:** op de knop staat het woord "Menu" (open: "Sluiten"), want alleen drie
  streepjes herkent niet iedereen. Het paneel klapt over de pagina heen open met grote regels
  (19px, zo'n 60px hoog) en een donkere laag erachter (`.menu-laag`); een tik daarop of Escape
  sluit het. Op alle drie de sites hetzelfde (19 november 2026; op de zustersites in
  `js/menu.js`).
- **Vragen (`.faq`):** klappen vloeiend open en dicht (`main.js`).
- **Foto's met `loading=lazy`:** komen zacht binnen als ze geladen zijn (`.beeld-fade`).
- **Offertestappen:** de nieuwe stap begint bovenaan en komt zacht binnen (`offerte.js`).
- Wie in zijn toestel "minder beweging" aanzet, krijgt alles zonder animatie.

Daarnaast de bewegingen uit het pakket "iWrap in beweging". De regel daarbij: elke
animatie legt iets uit of helpt de bezoeker verder. Wat alleen mooi is, staat er bewust
niet in (geen glans op knoppen, geen tellers die optellen, geen paginawissel).

- **Het logo rolt uit.** Komt iemand de site binnen (de vorige pagina was niet van deze
  site), dan zet het script bovenin de pagina `.logo-uitrol` op `<html>` en bouwt het logo
  zich in ruim een seconde op: de stippen landen, drie stippen rollen uit tot banen en het
  woord komt achter het beeldmerk vandaan. Alleen CSS ("De uitrol van het logo" in
  `style.css`), geen opslag in de browser. Bij aanwijzen veert het beeldmerk even mee.
- **`js/iwrap-site.js`** (met `css/iwrap-site.css`): elk onderdeel zoekt zijn eigen
  element en doet niets als het er niet is. Hij staat alleen op de pagina's die hem nodig
  hebben (de js-lijst in de bron van de pagina). Onderdeel 1, het logo, is vervangen door
  de CSS hierboven; de nummers van de rest zijn gebleven zoals in het pakket:
  2. de eerste voor/na-schuif gaat één keer zelf heen en weer (homepage, voorbeelden);
  4. offerte: een vinkje per stap, de lader tijdens het versturen en het bedankt-moment;
  5. een ring om de schade op de klachtfoto's (homepage; de plekken staan in `PLEK`, of
     zet `data-ring="x y r"` op een kaart);
  6. de dakkapel-tekening speelt na wat het lijstje eronder zegt;
  7. na de klusfilm de knop naar de offerte (/werkwijze);
  8. het voorbeeld op het tekenblad tekent zichzelf (op papier verandert niets);
  9. op Contact krijgt de rij van vandaag een label (in het weekend een zin eronder);
  10. op Kozijnmerken: drie kunststof profielen krijgen folie, een aluminium schil niet.
- **Geen uitlegscènes meer.** Tot 22 december 2026 stonden er getekende scènes op Werkgebied,
  Kosten, Offerte en de VvE-pagina, met een eigen motor van 184 kB. Die herhaalden wat er al
  stond en vertraagden de pagina. Op Werkgebied staat nu een stilstaande kaart (`{{kaart}}`)
  met plaatsen die ook echt op die pagina genoemd worden.

### De bron van de animaties: `beweging/`

De logo-animaties, de scènes, de klusfilm, het 3D-kozijn en alle video's komen uit één bron:
`beweging/` (gemaakt op 15 november 2026 in een ander Claude-account, als het pakket
"iWrap in beweging"; zie `beweging/LEES MIJ.txt`). Die map gaat niet online. Het hele
pakket, met de video's (283 MB) en de logoset, staat in `~/Documents/iWrap/iWrap in beweging/`.

- **De klusfilm, een scène of het logo aanpassen:** verander `beweging/src/` en draai
  `cd beweging && python3 tools/build.py`. Dat is alleen nog om video's te renderen: de site
  zelf laadt deze motor sinds 22 december 2026 niet meer.
- **De kaart van het werkgebied:** `python3 beweging/tools/kaart.py` maakt `src/kaart.html`.
- **Het 3D-kozijn aanpassen:** verander `beweging/3d kozijn/src/` en draai
  `cd "beweging/3d kozijn" && python3 bouw.py && cp kozijn3d.js ../../js/kozijn-3d.js`.
  Maak dan ook het begin- en eindbeeld opnieuw (`poster.py`, zie de LEES MIJ daar).
- **Een video opnieuw maken:** nooit de MP4 zelf bewerken; verander de bron en render met
  `python3 tools/render.py` (voorbeelden in `beweging/LEES MIJ.txt`). Dat gebruikt je
  eigen Chrome en op de Mac `swiftc`. Zet de nieuwe video op dezelfde plek in
  `~/Documents/iWrap/iWrap in beweging/3 - Video's`, met dezelfde naam.
- Aangepast ten opzichte van het pakket: de offerte-scène zegt "Inclusief voorrijden en
  materiaal" (voorrijden staat nooit apart in een offerte) en de VvE-scène noemt alleen
  de blokken, zonder weeknummers. Het logo in de kop en het logo op het busje in de film
  gebruiken de motor niet meer.


## Algemene voorwaarden

De tekst staat op één plek: **`voorwaarden.py`**. Dat script maakt de pagina
(`src/pages/algemene-voorwaarden.html`, op /algemene-voorwaarden) én de PDF
(`documenten/algemene-voorwaarden-iwrap.pdf`, in de opmaak van de offertes). Wijzig je
iets: pas het daar aan, zet `VERSIE` goed en draai `python3 voorwaarden.py && python3
build.py`. Kopieer de nieuwe PDF daarna naar `Documents/iWrap/Algemene voorwaarden
iWrap.pdf`, de versie die bij offertes meegaat. Artikel 2.5 en de offertes noemen het
adres www.iwrap.nl/algemene-voorwaarden; verander dat adres dus niet.

## Privacy, lettertypen en bezoekersmeting

- **`/privacy`** beschrijft wat de site echt doet. Verandert er iets aan het formulier,
  de opslag of de diensten die we gebruiken, pas de pagina dan mee aan.
- **Geen cookies, dus geen cookiebanner.** De lettertypen staan in `fonts/` en
  `css/fonts.css`, niet bij Google. Haal ze nooit meer van fonts.googleapis.com: dan gaat
  bij elk bezoek het IP-adres van de bezoeker naar Google.
- **Bezoekersmeting:** Vercel Web Analytics (`ANALYTICS` in `build.py`), zonder cookies.
  Niet op de Max-modus en het rapport, want die adressen bevatten een sleutel. Aanzetten
  doe je in Vercel (zie LIVEGANG.md).
- **De functies draaien in Frankfurt** (`regions` in `vercel.json`).

## Feiten die op meerdere sites staan

Deze staan óók op kozijnwrap.nl en houtnerffolie.nl. Verander je ze hier, verander ze
daar dan mee — drie sites die verschillende garantietermijnen noemen is voor een klant
alleen maar verwarrend. Ze staan hier op één plek, in `FEITEN` in `build.py`:

- Tien jaar Renolit-garantie op de folie, vijf jaar garantie op de uitvoering (zoals de voorwaarden, artikel 13; Max, 17 november 2026)
- Kunststof profiel gaat 50 tot 75 jaar mee
- De folie die er nu op zit, hield het vijftien tot vijfentwintig jaar (`feit.levensduur_folie`):
  dat gaat over de **oude** folie. De nieuwe folie is veel sterker en gaat naar verwachting veel
  langer mee; daar hangen we **geen jaartal** aan (Max, 19 november 2026: "dat weten we simpelweg
  niet"). Tien jaar is de **garantie**, niet de verwachte levensduur. Schrijf "versleten",
  "aangetast" of "aan vervanging toe", niet "de folie is op"
- Doorlooptijd: een tot twee dagen
- Seizoen: het meeste werk van maart tot november. Van december tot en met februari
  plannen we in principe geen klussen; bij uitzondering wel op een droge dag, onder
  voorbehoud in de agenda, en dan verwarmen we de folie met de föhn (Max, 17 november
  2026; ook in de voorwaarden, artikel 6.6). Grote projecten nooit in de winter
  (`feit.seizoen`, de FAQ, de VvE-pagina, en op houtnerffolie.nl het buitenseizoen en de
  FAQ). Van half november tot en met februari toont de offertepagina vanzelf een
  wintermelding (`data-winter`; het script bovenin de pagina zet `winter` op `<html>`).

## Wat er níet op de site mag

Drie dingen die er ooit op stonden en er bewust af zijn. Zet ze er niet opnieuw in:

- **Geen bedragen.** Niet in de teksten, niet in het formulier, niet in de structured
  data. Alleen bij een paar strekkende meter is een bedrag betrouwbaar; daarboven is het
  niet in te schatten, en een indicatie die niet klopt is verwarrend en schrikt af bij
  klussen die juist overzichtelijk zijn. Wat er wél staat: een vaste totaalprijs op basis
  van foto's, en waar die prijs vanaf hangt. Ook geen bandbreedte dus.
- **Geen reactietijd.** Er stond "reactie binnen één werkdag"; dat kan iWrap niet
  garanderen.
- **Geen gespecificeerde offerte.** Het is een opsomming van de werkzaamheden met
  daaronder één totaalprijs. Schrijf dus nergens dat steiger, reiskosten of
  bereikbaarheid apart in de offerte staan — dat gebeurt niet.

**Let op bij kozijnwrap.nl:** daar staan de bedragen nog wél (de keuzehulp noemt €500 en
€500–€3.000, en het kostenartikel noemt €1.200–€2.500 voor vervangen). Die site linkt
hierheen. Overleg met Max of die er daar ook af moeten.

## Verhouding tot de andere twee sites

- **iwrap.nl** (deze) — hier wordt besloten en aangevraagd. Enige plek met een formulier.
- **kozijnwrap.nl** — vangt wie nog niet weet dat folieherstel bestaat, en doet de
  diagnose herstellen-of-vervangen. Stuurt door hierheen.
- **Kleur veranderen** (Max, 19 november 2026), op alle drie de sites hetzelfde: we herstellen
  aangetaste kozijnen, en in 90 tot 95% van de klussen komt dezelfde kleur er weer op. Wil
  iemand bij het herstel meteen een andere kleur, dan kan dat. Kozijnen omkleuren waarvan de
  folie nog goed is (wrappen), en nieuwe kozijnen wrappen, doen we niet.
- **houtnerffolie.nl** — de diepte over de folie zelf: decors, kleuren, specificaties.
- **kozijnhorren.nl** (`kozijnhorren/`) — verkoopt horren in de kleur van het kozijn. Een
  zelfstandige winkel met prijzen, want het is een product met een vaste prijs per maat.
  De iWrap-klant komt er via de tip in het opleverrapport; de achterkant deelt hij met deze
  site. De kleurentabel folie > horkleur staat dáár, niet hier.

Bouw op deze site dus géén kleurenoverzicht en géén keuzehulp — dan gaan de drie sites
met elkaar concurreren in plaats van elkaar aanvullen. Waar het onderwerp langskomt,
wordt er doorverwezen (op `/offerte` bij de kleurkeuze, op `/kosten` bij de
herstellen-of-vervangen-vraag).
