# Hikâye kitabı sahneleri için çizim parçaları (30 Ara 2026). Sahne 1200x800 SVG.
# Karakterler: teknik_ingilizce/tool/gen_kitap_karakter.dart çıktısı (kendi çizimlerimiz).
import math, random
K = "#4a2410"          # dış çizgi
KAR = ""               # karakter klasörü (uret.py doldurur)
_no = [0]
def _id():
    _no[0] += 1; return f"g{_no[0]}"
def grad(a, b, yon="d"):
    i = _id(); x, y = ("0", "1") if yon == "d" else ("1", "0")
    return f'<linearGradient id="{i}" x1="0" y1="0" x2="{x}" y2="{y}"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>', f"url(#{i})"
def rect(x, y, w, h, f, r=0, s=K, sw=5, ek=""): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" stroke="{s}" stroke-width="{sw}" {ek}/>'
def el(x, y, a, b, f, s=K, sw=5, ek=""): return f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="{f}" stroke="{s}" stroke-width="{sw}" {ek}/>'
def yol(d, f="none", s=K, sw=5, ek=""): return f'<path d="{d}" fill="{f}" stroke="{s}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round" {ek}/>'
def g(ic, x=0, y=0, o=1, a=0, ek=""): return f'<g transform="translate({x} {y}) rotate({a}) scale({o if not isinstance(o, tuple) else f"{o[0]} {o[1]}"})" {ek}>{ic}</g>'
def golge(x, y, a, b=None): return el(x, y, a, b or a * .16, "#1f1633", "none", 0, 'opacity=".16"')

def kar(ad, x, y, b=420, ters=False, a=0, ek="", ucan=False):
    """Karakter: x gövde ortası, y ayak hizası, b görsel boyu."""
    ox = .447 if ad.startswith("s-") else .5
    oy = .848 if ad.startswith("s-") else .862
    bacak = ''
    if ad in ('h-duck', 'h-rooster', 'h-marti', 'h-chick', 'h-penguin') and not ucan:
        bacak = ''.join(yol(f'M{(q-ox)*b:.0f} {(.74-oy)*b:.0f}V{(.835-oy)*b:.0f}', s=c, sw=w*b) for q in (.434, .564) for c, w in ((K, .03), ('#f59e0b', .018)))
    im = bacak + f'<image href="{KAR}/{ad}.png" x="{-ox*b:.0f}" y="{-oy*b:.0f}" width="{b}" height="{b}"/>'
    return f'<g transform="translate({x} {y}) rotate({a}) scale({-1 if ters else 1} 1)" {ek}>{im}</g>'

def ses(t, x, y, b=80, r="#ef4444", a=-8, ic="#fff"):
    """Çizgi roman ses yazısı."""
    return f'<g transform="translate({x} {y}) rotate({a})"><text text-anchor="middle" font-family="Baloo" font-weight="800" font-size="{b}" fill="{r}" stroke="{ic}" stroke-width="{b*.2:.0f}" stroke-linejoin="round" paint-order="stroke">{t}</text></g>'
def balon(t, x, y, w, h=110, kx=0, ky=None, b=46, r="#1f1633"):
    """Konuşma balonu; kx,ky kuyruğun ucu (balon merkezine göre)."""
    ky = ky if ky is not None else h
    s = -1 if ky < 0 else 1; tx = max(-w/2+50, min(w/2-50, kx*.5))
    sat = t.split("|"); d = b*1.08
    y0 = y - (len(sat)-1)*d/2 + b*.34
    yz = "".join(f'<text x="{x}" y="{y0+i*d:.0f}" text-anchor="middle" font-family="Baloo" font-weight="700" font-size="{b}" fill="{r}">{q}</text>' for i, q in enumerate(sat))
    kuy = f"M{x+tx-24} {y+s*(h/2-8)} L{x+kx} {y+ky} L{x+tx+24} {y+s*(h/2-8)}"
    return rect(x-w/2, y-h/2, w, h, "#fff", h*.42, K, 5) + yol(kuy, "#fff") + rect(x+tx-26, y+(s*(h/2-14) if s > 0 else -h/2+3), 52, 11, "#fff", 0, "none", 0) + yz
def dusunce(ic, x, y, w=230, h=170, kx=-90, ky=130):
    b = "".join(el(x+math.cos(i*math.pi/5)*w*.36, y+math.sin(i*math.pi/5)*h*.32, w*.19, h*.24, "#fff") for i in range(10))
    d = "".join(el(x+math.cos(i*math.pi/5)*w*.36, y+math.sin(i*math.pi/5)*h*.32, w*.19-3, h*.24-3, "#fff", "none", 0) for i in range(10))
    return b + el(x, y, w*.42, h*.4, "#fff", "none", 0) + d + el(x+kx*.75, y+ky*.72, 15, 12, "#fff") + el(x+kx, y+ky, 9, 7, "#fff") + g(ic, x, y)

# ---- arka planlar ----
def bulut(x, y, o=1, f="#fff", op=.95): return g(f'<path d="M-90 30a38 38 0 0 1 4-76a58 58 0 0 1 108-12a44 44 0 0 1 62 40a26 26 0 0 1 2 48z" fill="{f}" opacity="{op}"/>', x, y, o)
def gunes(x=1040, y=130, r=62, yuz=True):
    i = "".join(f'<path d="M0 {-r-14} l11 -34 l-22 0z" fill="#fbbf24" transform="translate({x} {y}) rotate({a}) scale(1 -1) translate(0 {2*r+62})"/>' for a in range(0, 360, 30))
    y_ = yol(f"M{x-20} {y+14}q20 20 40 0", sw=5, s="#b45309") + el(x-20, y-8, 6, 8, "#b45309", "none", 0) + el(x+20, y-8, 6, 8, "#b45309", "none", 0) if yuz else ""
    return el(x, y, r*2.3, r*2.3, "#fef3c7", "none", 0, 'opacity=".35"') + i + el(x, y, r, r, "#fcd34d", "#f59e0b", 5) + y_
def ay(x=1020, y=140, r=66): return el(x, y, r*2, r*2, "#fef9c3", "none", 0, 'opacity=".13"') + el(x, y, r, r, "#fef3c7", "none", 0) + el(x-20, y-16, 12, 12, "#fde68a", "none", 0) + el(x+22, y+14, 17, 17, "#fde68a", "none", 0) + el(x-10, y+30, 8, 8, "#fde68a", "none", 0)
def yildizlar(n=45, h=430, t=1):
    r = random.Random(t); s = ""
    for _ in range(n):
        x, y, b = r.randint(10, 1190), r.randint(10, h), r.choice([2, 3, 3, 4, 6])
        s += el(x, y, b, b, "#fef9c3", "none", 0, f'opacity="{r.choice([.5,.8,1])}"') if b < 6 else f'<path d="M0-13l4 9 9 4-9 4-4 9-4-9-9-4 9-4z" fill="#fef9c3" transform="translate({x} {y})"/>'
    return s
def gok(a="#7dd3fc", b="#e0f2fe"):
    d, f = grad(a, b); return d + rect(0, 0, 1200, 800, f, 0, "none", 0)
def tepe(y, f, k=60, faz=0, s="none"):
    p = f"M0 800L0 {y}" ; p += f"C200 {y-k+faz} 400 {y-k} 600 {y}S1000 {y+k-faz} 1200 {y-10}L1200 800z"
    return yol(p, f, s, 4)
def ot(x, y, f="#15803d", o=1): return g(yol("M-16 0q2-20-6-30M0 0q0-26 2-38M14 0q0-18 10-28", s=f, sw=6), x, y, o)
def cicek(x, y, f="#f472b6", o=1): return g(yol("M0 0v-34", s="#15803d", sw=6) + "".join(el(math.cos(i*1.257)*13, -46+math.sin(i*1.257)*13, 10, 10, f, "none", 0) for i in range(5)) + el(0, -46, 8, 8, "#fde047", "none", 0), x, y, o)
def mantar(x, y, o=1): return g(rect(-14, -36, 28, 38, "#fef3c7", 10) + yol("M-46-34a46 42 0 0 1 92 0z", "#ef4444") + el(-18, -52, 8, 7, "#fff", "none", 0) + el(14, -58, 9, 8, "#fff", "none", 0) + el(26, -42, 5, 4, "#fff", "none", 0), x, y, o)
def agac(x, y, o=1, f="#22c55e", f2="#16a34a", gv="#92400e"):
    d, r = grad(f, f2)
    return d + g(yol("M-34 0q14-90 2-200h64q-10 110 4 200z", gv) + yol("M-14-60v-60M8-30v-50", s="#6b2e0a", sw=4, ek='opacity=".5"') +
        f'<path d="M-120-190a66 66 0 0 1-14-116a78 78 0 0 1 92-104a86 86 0 0 1 140 24a72 72 0 0 1 32 122a62 62 0 0 1-66 76z" fill="{r}" stroke="{K}" stroke-width="5"/>' +
        yol("M-70-300q20-30 50-26M20-350q30-6 44 20M40-240q24 0 36-18", s="#fff", sw=7, ek='opacity=".35"'), x, y, o)
def cam(x, y, o=1, f="#15803d", f2="#166534", karli=False):
    d, r = grad(f, f2); k = lambda a: yol(a, "#fff", "none", 0) if karli else ""
    return d + g(rect(-16, -50, 32, 52, "#92400e", 4) + yol("M-110-40L0-190 110-40q-110 26-220 0z", r) + yol("M-88-140L0-270 88-140q-88 22-176 0z", r) + yol("M-64-230L0-340 64-230q-64 18-128 0z", r) +
        k("M-38-275L0-340 38-275q-16 12-22-2-14 16-30 0-10 12-16 2z") + k("M-52-190 -28-228q28 10 56 0l24 38q-18 12-28-4-18 18-36 0-12 16-40 8z"), x, y, o)
def cali(x, y, o=1, f="#22c55e"): return g(f'<path d="M-90 0a40 40 0 0 1 8-66a48 48 0 0 1 80-26a48 48 0 0 1 78 24a40 40 0 0 1 14 68z" fill="{f}" stroke="{K}" stroke-width="5"/>' + yol("M-50-46q14-18 30-14M20-64q20 0 28 16", s="#fff", sw=6, ek='opacity=".35"'), x, y, o)
def cimen(gece=False, t=1, cic=True):
    a, b = ("#1e6b4a", "#14513a") if gece else ("#86efac", "#22c55e")
    r = random.Random(t); d, f = grad(a, b)
    s = tepe(520, "#14532d" if gece else "#4ade80", 70, 20) + d + tepe(590, f, 26)
    for _ in range(14): s += ot(r.randint(20, 1180), r.randint(630, 790), "#0f3d2a" if gece else "#16a34a", r.uniform(.6, 1))
    if cic and not gece:
        for _ in range(8): s += cicek(r.choice([r.randint(20, 260), r.randint(940, 1180)]), r.randint(650, 780), r.choice(["#f472b6", "#fff", "#c084fc", "#fb923c"]), r.uniform(.6, .9))
    return s
def orman(gece=False, t=1, **k):
    if gece: s = gok("#1e1b4b", "#4338ca") + yildizlar(t=t) + ay()
    else: s = gok() + gunes() + bulut(220, 120) + bulut(640, 90, .7)
    c = ("#14532d", "#0f3d2a") if gece else ("#4ade80", "#16a34a")
    cm = ("#166534", "#0f3d2a") if gece else ("#22c55e", "#15803d")
    s += "".join(cam(x, 545, o, *cm) for x, o in ((60, .8), (190, .6), (1010, .65), (1140, .85), (820, .5)))
    return s + cimen(gece, t, **k) + agac(70, 640, .95, *c)
def oda(duvar="#fde7c7", yer="#d99a5b", gece=False, kagit="#fbd9ab", hali="#c084fc"):
    if gece: duvar, yer, kagit, hali = "#3b3a7a", "#4a3560", "#45449a", ("#5b4a9c" if hali else "")
    s = rect(0, 0, 1200, 800, duvar, 0, "none", 0) + "".join(rect(x, 0, 34, 560, kagit, 0, "none", 0, 'opacity=".6"') for x in range(30, 1200, 100))
    s += rect(0, 548, 1200, 260, yer, 0, "none", 0) + rect(-5, 536, 1210, 22, "#fff7ed" if not gece else "#6d6ac0", 0, K, 4)
    s += "".join(yol(f"M0 {y}H1200", s=K, sw=2, ek='opacity=".22"') for y in (610, 670, 740)) + "".join(yol(f"M{x} {y}v{h}", s=K, sw=2, ek='opacity=".22"') for x, y, h in ((200, 558, 52), (620, 558, 52), (980, 558, 52), (380, 610, 60), (840, 610, 60), (120, 670, 70), (560, 670, 70), (1040, 670, 70)))
    return s + (el(600, 715, 430, 62, hali, "none", 0, 'opacity=".55"') + el(600, 715, 370, 48, "none", "#fff", 5, 'opacity=".5" stroke-dasharray="16 14"') if hali else "")
def pencere(x, y, w=250, h=230, ic=None, perde="#f472b6"):
    i = _id(); ic = ic or (gok() + gunes(800, 220, 100, False) + tepe(560, "#4ade80"))
    return f'<clipPath id="{i}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10"/></clipPath><g clip-path="url(#{i})"><g transform="translate({x} {y}) scale({w/1200} {h/800})">{ic}</g></g>' + rect(x, y, w, h, "none", 10, "#fff", 16) + rect(x-8, y-8, w+16, h+16, "none", 14, K, 5) + yol(f"M{x+w/2} {y}V{y+h}M{x} {y+h/2}H{x+w}", s="#fff", sw=11) + \
        yol(f"M{x-24} {y-22}h{w*.36}q-6 {h*.6}-{w*.3} {h+50}h-{w*.07}z", perde) + yol(f"M{x+w+24} {y-22}h-{w*.36}q6 {h*.6} {w*.3} {h+50}h{w*.07}z", perde) + rect(x-44, y-36, w+88, 18, "#b45309", 9)
def yatak(x, y, o=1, ort="#60a5fa", ic="", x0=210, ayak=0, alt=""):
    """Sol başlıklı yatak; ic: yastıktaki karakter (yorganın altında)."""
    return g(golge(330, 6+ayak, 370) + (rect(10, -60, 640, 60+ayak, "#5b2e0e", 0, "none", 0, 'opacity=".28"') if ayak else "") + alt + rect(-10, -300, 44, 300+ayak, "#b45309", 16) + rect(640, -190, 40, 190+ayak, "#b45309", 14) + rect(20, -150, 630, 60, "#f8fafc", 14) + rect(16, -100, 640, 44, "#c2690f", 8) + rect(40, -210, 180, 76, "#fff", 34) + ic +
        yol(f"M{x0}-214q40-22 90-14Q{x0+260}-208 630-218q24 0 22 30v70q-6 20-40 18H{x0+44}q-40 2-44-28z", ort) + yol(f"M{x0}-214q46-24 92-13l-6 128q-46 8-84-8z", "#fff") + "".join(el(a, b, 12, 12, "#fff", "none", 0, 'opacity=".55"') for a, b in ((370, -180), (450, -140), (530, -186), (600, -140), (380, -118), (520, -112))), x, y-ayak*o, o)
def kutu(x, y, o=1, arka=True, on=True):
    s = golge(0, 4, 190) + rect(-150, -170, 300, 170, "#c2843f", 6) if arka else ""
    if on: s += rect(-160, -130, 320, 134, "#e0a35c", 6) + yol("M-160-130l-54-40 28-20 66 44M160-130l54-40-28-20-66 44", "#edbd80") + rect(-26, -130, 52, 134, "#f3d9a4", 0, "none", 0) + yol("M70-34v-44m-14 14l14-14 14 14", s="#8a4b16", sw=6)
    return g(s, x, y, o)
def sandalye(x, y, o=1): return g(golge(0, 4, 130) + rect(-96, -400, 26, 400, "#c2690f", 8) + rect(70, -400, 26, 400, "#c2690f", 8) + "".join(rect(-76, k, 152, 32, "#f59e0b", 8) for k in (-384, -326, -268)) + rect(-116, -196, 232, 34, "#fbbf24", 12) + rect(-108, -162, 28, 166, "#d97706", 8) + rect(80, -162, 28, 166, "#d97706", 8), x, y, o)
def lamba(x, y, o=1): return g(rect(-7, -150, 14, 140, "#b45309", 4) + el(0, -6, 46, 14, "#b45309") + yol("M-36-220h72l30 84h-132z", "#fde047"), x, y, o)
def tablo(x, y, w=150, h=120, ic=""): return rect(x, y, w, h, "#fff", 6, "#b45309", 12) + g(ic, x+w/2, y+h/2)
def dolap(x, y, o=1): return g(golge(0, 4, 170) + rect(-150, -430, 300, 430, "#c2843f", 12) + rect(-136, -416, 132, 400, "#e0a35c", 8) + rect(4, -416, 132, 400, "#e0a35c", 8) + el(-22, -210, 9, 9, "#fde047") + el(22, -210, 9, 9, "#fde047"), x, y, o)
def saat(x, y, s, d, r=80, cer="#ef4444"):
    a = (s % 12 + d/60)*30; b = d*6
    n = "".join(f'<text x="{x+math.sin(math.radians(i*30))*r*.74:.0f}" y="{y-math.cos(math.radians(i*30))*r*.74+r*.1:.0f}" text-anchor="middle" font-family="Baloo" font-weight="700" font-size="{r*.28:.0f}" fill="#1f1633">{i}</text>' for i in range(1, 13))
    u = lambda aci, uz, w, c: yol(f"M{x} {y}L{x+math.sin(math.radians(aci))*uz:.1f} {y-math.cos(math.radians(aci))*uz:.1f}", s=c, sw=w)
    return el(x, y, r, r, "#fff", cer, r*.13) + el(x, y, r*1.07, r*1.07, "none", K, 4) + n + u(a, r*.38, r*.09, "#1f1633") + u(b, r*.56, r*.065, "#7c3aed") + el(x, y, r*.07, r*.07, "#ef4444", "none", 0)
def topu(x, y, r=46): return el(x, y, r, r, "#fff") + yol(f"M{x} {y-r*.42}l{r*.4} {r*.29}-{r*.15} {r*.47}h-{r*.5}l-{r*.15}-{r*.47}z", "#1f1633", K, 2) + "".join(yol(f"M{x+math.sin(math.radians(a))*r*.42:.0f} {y-math.cos(math.radians(a))*r*.42:.0f}L{x+math.sin(math.radians(a))*r*.92:.0f} {y-math.cos(math.radians(a))*r*.92:.0f}", s=K, sw=4) for a in range(0, 360, 72))
def palamut(o=1): return g(el(0, 12, 26, 34, "#b45309") + yol("M-34-6a34 30 0 0 1 68 0q-34 14-68 0z", "#78350f") + yol("M0-34q2-14 12-16", s="#78350f", sw=8) + yol("M-10 6q-4 14 2 24", s="#fbbf24", sw=5, ek='opacity=".7"'), 0, 0, o)
def zzz(x, y): return "".join(f'<text x="{x+i*42}" y="{y-i*46}" font-family="Baloo" font-weight="800" font-size="{44+i*18}" fill="#fff" stroke="#6366f1" stroke-width="8" paint-order="stroke">{"Z" if i else "z"}</text>' for i in range(3))
def kapaligoz(x, y, b, f="#a87445"):
    """h-bear yüzüne kapalı göz (kar() ile aynı x,y,b)."""
    ax, ay_ = x - .5*b, y - .862*b; s = ""
    for ex in (.405, .595): s += el(ax+ex*b, ay_+.41*b, .068*b, .072*b, f, "none", 0) + yol(f"M{ax+(ex-.05)*b:.0f} {ay_+.42*b:.0f}q{.05*b:.0f} {.045*b:.0f} {.1*b:.0f} 0", s="#221133", sw=.016*b)
    return s
