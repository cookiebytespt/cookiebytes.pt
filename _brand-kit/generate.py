# CookieBytes brand kit generator — writes the files in assets/brand/ (SVG, PNG, PDF).
# Usage: python3 _brand-kit/generate.py <fonts-dir> assets/brand
#   <fonts-dir> needs fraunces900-op24.ttf (Fraunces 900, opsz 24) and dmmono500.ttf (DM Mono 500),
#   both from Google Fonts. Needs: pip install fonttools uharfbuzz cairosvg shapely
# The cookie geometry is the same as _includes/cookie-logo.html; text is converted to outlines.
# Afterwards, zip the folder: (cd assets/brand && zip -r cookiebytes-logos.zip . -x cookiebytes-logos.zip)
import sys, os, json
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
import cairosvg

FONTS, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)

C = dict(chip="#2D1E0F", cream="#FDF6EC", cookie="#C97B3A", cookie_mid="#D4893F",
         chipdot="#7A3E10", cookie_dark="#8B4F1A", cookie_light="#F0C98A")

class Font:
    def __init__(self, path):
        self.tt = TTFont(path); self.gs = self.tt.getGlyphSet()
        self.upem = self.tt['head'].unitsPerEm
        blob = hb.Blob.from_file_path(path); self.hbf = hb.Font(hb.Face(blob))
    def shape(self, text, size, tracking_em=0.0):
        buf = hb.Buffer(); buf.add_str(text); buf.guess_segment_properties()
        hb.shape(self.hbf, buf, {"kern": True, "liga": True})
        sc = size / self.upem; x = 0; d = []; bp = BoundsPen(self.gs)
        order = self.tt.getGlyphOrder(); xmin=ymin=1e9; xmax=ymax=-1e9
        n = len(buf.glyph_infos)
        for i,(info,pos) in enumerate(zip(buf.glyph_infos, buf.glyph_positions)):
            name = order[info.codepoint]
            t = (sc,0,0,-sc, x + pos.x_offset*sc, -pos.y_offset*sc)
            sp = SVGPathPen(self.gs); self.gs[name].draw(TransformPen(sp, t)); d.append(sp.getCommands())
            b = BoundsPen(self.gs); self.gs[name].draw(TransformPen(b, t))
            if b.bounds:
                xmin=min(xmin,b.bounds[0]); ymin=min(ymin,b.bounds[1]); xmax=max(xmax,b.bounds[2]); ymax=max(ymax,b.bounds[3])
            x += pos.x_advance*sc + (tracking_em*size if i < n-1 else 0)
        return " ".join(d), (xmin, ymin, xmax, ymax)

fr = Font(f"{FONTS}/fraunces900-op24.ttf"); mono = Font(f"{FONTS}/dmmono500.ttf")

BITES = [(56,10,6,7),(67,13,5.5,6.5),(75,22,5,6),(60,22,6,7),(71,30,5,6),(24,70,5.5,6.5),(13,67,5,6),(5,58,4.5,5.5),(20,58,5.5,6.5),(9,50,4.5,5.5)]
CHIPS = [(26,34,4.5),(46,32,3.5),(52,50,4),(32,52,3),(44,56,3.5),(22,50,2.5),(36,44,3)]

from shapely.geometry import Point
from shapely import affinity
from shapely.ops import unary_union
RES = 96
def _ell(cx, cy, rx, ry):
    return affinity.scale(Point(cx, cy).buffer(1, resolution=RES), rx, ry)
_BITES = unary_union([_ell(*b) for b in BITES])
_CHIPS = unary_union([Point(a, b).buffer(r, resolution=RES) for a, b, r in CHIPS])
def _d(geom):
    polys = getattr(geom, "geoms", [geom]); out = []
    for p in polys:
        for ring in [p.exterior, *p.interiors]:
            c = list(ring.coords)[:-1]
            out.append("M" + " L".join(f"{x:.3f} {y:.3f}" for x, y in c) + "Z")
    return "".join(out)
def _clean(g, r=1.1):
    # morphological opening: drops the thin slivers left between overlapping bites
    g = g.buffer(-r, resolution=RES).buffer(r, resolution=RES)
    if hasattr(g, "geoms"):
        from shapely.geometry import MultiPolygon
        g = MultiPolygon([p for p in g.geoms if p.area > 4])
    return g.simplify(0.01)
OUTER = _clean(Point(40, 40).buffer(36, resolution=RES).difference(_BITES))
INNER = Point(40, 40).buffer(30, resolution=RES).difference(_BITES).intersection(OUTER.buffer(-0.01))
CHIPG = _CHIPS.intersection(OUTER)
MONO = _clean(OUTER.difference(_CHIPS), 0.9)

def icon(uid, x, y, size, mode):
    """Cookie mark (same geometry as the site's 80x80 SVG, bites/chips cut as real paths, no masks)."""
    k = size/80
    if mode == "color":
        body = (f'<path fill="{C["cookie"]}" d="{_d(OUTER)}"/><path fill="{C["cookie_mid"]}" d="{_d(INNER)}"/>'
                f'<path fill="{C["chipdot"]}" d="{_d(CHIPG)}"/>')
    else:
        body = f'<path fill="{mode.split(":")[1]}" fill-rule="evenodd" d="{_d(MONO)}"/>'
    return "", f'<g transform="translate({x:.2f},{y:.2f}) scale({k:.5f})">{body}</g>'

# icon visual bounds inside 80 box: circle 4..76
ICON_IN = 4/80

def schemes(kind):
    return {
        "color":         dict(icon="color", word=C["chip"],  dom=C["cookie_dark"]),
        "color-on-dark": dict(icon="color", word=C["cream"], dom=C["cookie_light"]),
        "black":         dict(icon="mono:#000000", word="#000000", dom="#000000"),
        "white":         dict(icon="mono:#FFFFFF", word="#FFFFFF", dom="#FFFFFF"),
    }

WORD_SIZE = 200
def texts():
    wd, wb = fr.shape("CookieBytes", WORD_SIZE, -0.02)
    return wd, wb

def lockup(layout, sch, uid):
    wd, wb = fr.shape("CookieBytes", WORD_SIZE, -0.02)
    ww = wb[2]-wb[0]; cap = -wb[1]  # glyphs above baseline (y negative)
    if layout == "horizontal":
        ds = WORD_SIZE*0.30
        dd, db = mono.shape("cookiebytes.pt", ds, 0.10)
        gap = WORD_SIZE*0.16
        # text block: wordmark top (cap) .. domain bottom
        block_h = (wb[3]-wb[1]) + gap + (db[3]-db[1])
        isz_vis = block_h*1.08
        isz = isz_vis/(1-2*ICON_IN)
        pad = isz_vis*0.28
        ix, iy = pad - isz*ICON_IN, pad - isz*ICON_IN
        tx = pad + isz_vis + WORD_SIZE*0.22
        top = pad + (isz_vis - block_h)/2
        wy = top - wb[1]
        dy = wy + wb[3] + gap - db[1]
        W = tx + max(ww, db[2]-db[0]) + pad; H = pad*2 + isz_vis
        dx = tx - db[0]; wx = tx - wb[0]
    elif layout == "stacked":
        ds = WORD_SIZE*0.34
        dd, db = mono.shape("cookiebytes.pt", ds, 0.10)
        isz_vis = WORD_SIZE*1.9; isz = isz_vis/(1-2*ICON_IN)
        pad = isz_vis*0.22
        W = max(ww, db[2]-db[0]) + 2*pad
        ix = W/2 - isz/2; iy = pad - isz*ICON_IN
        wy = pad + isz_vis + WORD_SIZE*0.28 - wb[1]
        dy = wy + wb[3] + WORD_SIZE*0.2 - db[1]
        H = dy + db[3] + pad
        wx = W/2 - (wb[0]+wb[2])/2; dx = W/2 - (db[0]+db[2])/2
    m, g = icon(uid, ix, iy, isz, sch["icon"])
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W:.0f}" height="{H:.0f}" viewBox="0 0 {W:.2f} {H:.2f}">'
           f'<title>CookieBytes · cookiebytes.pt</title>{g}'
           f'<path transform="translate({wx:.2f},{wy:.2f})" fill="{sch["word"]}" d="{wd}"/>'
           f'<path transform="translate({dx:.2f},{dy:.2f})" fill="{sch["dom"]}" d="{dd}"/></svg>')
    return svg, W, H

def icon_svg(sch, uid):
    S = 1000; pad = 0
    m, g = icon(uid, 0, 0, S, sch["icon"])
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{S}" height="{S}" viewBox="0 0 {S} {S}"><title>CookieBytes</title>{g}</svg>'), S, S

files = []
def emit(name, svg, W, png_w):
    p = f"{OUT}/{name}"
    open(p+".svg","w").write(svg)
    cairosvg.svg2png(bytestring=svg.encode(), write_to=p+".png", output_width=png_w, dpi=300)
    cairosvg.svg2pdf(bytestring=svg.encode(), write_to=p+".pdf")
    files.append(name)

for layout, pw in (("horizontal", 4000), ("stacked", 3000)):
    for key, sch in schemes(layout).items():
        svg, W, H = lockup(layout, sch, f"cb-{layout}-{key}")
        emit(f"cookiebytes-logo-{layout}-{key}", svg, W, pw)
for key in ("color", "black", "white"):
    svg, W, H = icon_svg(schemes("x")[key], f"cb-icon-{key}")
    emit(f"cookiebytes-icon-{key}", svg, W, 2000)
print("\n".join(files))
