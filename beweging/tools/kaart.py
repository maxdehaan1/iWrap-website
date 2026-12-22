"""Tekent de kaart op /werkgebied: src/kaart.html (een SVG in de pagina zelf, zonder script).
Gebruik, vanuit de hoofdmap: python3 beweging/tools/kaart.py
De plaatsen komen uit REGIOS in build.py (alleen waar echt gewerkt is); hieronder staan hun coördinaten.
Komt er een plaats bij in REGIOS, zet hem dan ook hier en draai dit script opnieuw."""
import json, os, re, ast
HIER = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HIER))
bron = open(os.path.join(HIER, "..", "src", "pages.src.js"), encoding="utf-8").read()
blok = re.search(r"var PLACES = (\[.*?\]\]);", bron, re.S).group(1)
PLAATS = {p[0]: (p[1], p[2]) for p in ast.literal_eval(blok)}
regios = ast.literal_eval(re.search(r"^REGIOS = (\[.*?^\])", open(os.path.join(ROOT, "build.py"), encoding="utf-8").read(), re.S | re.M).group(1))
nl = json.load(open(os.path.join(HIER, "..", "nl.json")))

def prj(p): return ((p[0] - 5.30) * 0.61291 * 300, -(p[1] - 52.15) * 300)
def n(x): return ("%.1f" % x).rstrip("0").rstrip(".")
def ring(r): return "M" + "L".join(n(x) + " " + n(y) for x, y in r) + "Z"

# Bij deze plaatsen staat de naam op de kaart: [kant, dx, dy]
NAAM = {"Groningen": ("middle", 0, -17), "Zwolle": ("start", 13, 8), "Rotterdam": ("end", -13, 22),
        "Eindhoven": ("end", -13, 9), "Middelburg": ("middle", 24, -14), "Maastricht": ("end", -13, 9), "Hilversum": ("start", 18, 9)}
land = "".join(ring(r) for r in nl["land"])
alle = [p for r in nl["land"] for p in r]
x0, x1 = min(p[0] for p in alle) - 6, max(p[0] for p in alle) + 6
y0, y1 = min(p[1] for p in alle) - 6, max(p[1] for p in alle) + 6
stippen, namen = [], []
for _, plaatsen in regios:
    for pl in plaatsen:
        x, y = prj(PLAATS[pl])
        if pl != "Hilversum": stippen.append('<circle cx="%s" cy="%s" r="5"/>' % (n(x), n(y)))
        if pl in NAAM:
            kant, dx, dy = NAAM[pl]
            namen.append('<text x="%s" y="%s"%s%s>%s</text>' % (n(x + dx), n(y + dy), "" if kant == "start" else ' text-anchor="%s"' % kant, ' class="thuis"' if pl == "Hilversum" else "", pl))
hx, hy = prj(PLAATS["Hilversum"])
svg = """<!-- Gemaakt door beweging/tools/kaart.py; niet met de hand aanpassen. -->
<figure class="nl-kaart">
  <svg viewBox="%s %s %s %s" role="img" aria-label="Kaart van Nederland met de plaatsen waar iWrap gewerkt heeft, van Groningen tot Zeeland en Limburg">
    <path class="land" d="%s"/><path class="water" d="%s"/><path class="land" d="%s"/>
    <g class="plaatsen">%s</g>
    <circle class="basis" cx="%s" cy="%s" r="9"/>
    <g class="namen">%s</g>
  </svg>
  <figcaption><span class="punt punt-basis"></span>Onze basis in Hilversum <span class="punt"></span>Hier hebben we gewerkt</figcaption>
</figure>
""" % (n(x0), n(y0), n(x1 - x0), n(y1 - y0), land, ring(nl["lake"]), ring(nl["flevo"]), "".join(stippen), n(hx), n(hy), "".join(namen))
uit = os.path.join(ROOT, "src", "kaart.html")
open(uit, "w", encoding="utf-8").write(svg)
print(uit, len(svg), "bytes,", len(stippen) + 1, "plaatsen")
