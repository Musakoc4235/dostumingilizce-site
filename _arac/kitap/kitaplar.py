# 6 özgün hikâye kitabı (30 Ara 2026). Metin, sahne, kelime, soru. Hepsi bize ait; uygulamadaki
# Premium hikâyeler burada YOK (bilerek). Sahne fonksiyonları çağrılınca SVG döner.
from cizim import *
from cizim import _id

def S(en, tr, ciz): return dict(en=en, tr=tr, ciz=ciz)
Q = lambda soru, dogru, *yanlis: dict(s=soru, d=dogru, y=list(yanlis))

# ---------- 1. Palamudum Nerede? ----------
def b1_oda(*u): return oda("#d9f0ff", "#e0a96d", kagit="#c7e7fb", hali="#fbbf24") + "".join(u)
B1 = [
 S("This is Nutty. Nutty is a squirrel.", "Bu Nutty. Nutty bir sincap.",
   lambda: orman(t=3) + golge(600, 712, 200) + kar("s-mutlu", 600, 715, 620)),
 S("\"Oh no! Where is my acorn?\"", "\"Eyvah! Palamudum nerede?\"",
   lambda: orman(t=5, cic=False) + mantar(960, 700, 1.1) + kar("s-kork", 480, 720, 600) + dusunce(palamut(1.7), 850, 210, 270, 200, -170, 150)),
 S("Is it in the box? No! A cat is in the box.", "Kutunun içinde mi? Hayır! Kutunun içinde bir kedi var.",
   lambda: b1_oda(pencere(130, 120), kutu(820, 700, 1.35, on=False), kar("h-cat", 820, 640, 470), kutu(820, 700, 1.35, arka=False), kar("s-saskin", 0, 0, 1) if 0 else "", kar("s-sag", 340, 725, 540))),
 S("Is it under the bed? No! A mouse is under the bed.", "Yatağın altında mı? Hayır! Yatağın altında bir fare var.",
   lambda: b1_oda(tablo(160, 130, ic=palamut(1.0)), yatak(430, 690, 1.08, "#f472b6", ayak=110, alt=kar("h-mouse", 350, 112, 190)), kar("s-asagi", 220, 735, 520))),
 S("Is it behind the tree? No! A cow is behind the tree.", "Ağacın arkasında mı? Hayır! Ağacın arkasında bir inek var.",
   lambda: orman(t=8) + kar("h-cow", 900, 725, 440) + agac(790, 735, 1.62) + kar("s-supheli", 330, 730, 540)),
 S("Is it on the chair? No! A frog is on the chair.", "Sandalyenin üstünde mi? Hayır! Sandalyenin üstünde bir kurbağa var.",
   lambda: b1_oda(pencere(120, 110), sandalye(850, 725, 1.25), kar("h-frog", 850, 492, 380), kar("s-dusun", 400, 730, 560))),
 S("Nutty is sad. \"Where is my acorn?\"", "Nutty üzgün. \"Palamudum nerede?\"",
   lambda: orman(t=12) + kar("h-cow", 1030, 660, 330) + kar("h-cat", 850, 690, 320) + kar("h-frog", 185, 705, 300) + kar("h-mouse", 990, 760, 210) + kar("s-uzgun", 530, 735, 600)),
 S("\"Look, Nutty! It is in your hand!\"", "\"Bak Nutty! Elinde!\"",
   lambda: orman(t=15) + kar("h-cow", 1010, 660, 380) + kar("h-cat", 215, 700, 370) + kar("h-frog", 985, 755, 280) + kar("h-mouse", 120, 765, 210) +
     kar("s-kork", 600, 740, 660) + "".join(yol(f"M{580+math.cos(a)*105:.0f} {628+math.sin(a)*78:.0f}L{580+math.cos(a)*142:.0f} {628+math.sin(a)*108:.0f}", s="#fde047", sw=12) for a in (2.7, 3.14, 3.6, .5, .0, -.45)) + ses("Ha ha!", 260, 330, 74, "#7c3aed") + ses("Hee hee!", 960, 270, 70, "#ec4899", 8)),
]

# ---------- 2. Şşt! Ayı Uyuyor ----------
def ayiyatak(x=640, y=700, o=1.0):
    # yan yatan yerine: yastığa yaslanmış, yorganın altında uyuyan ayı
    return yatak(x, y, o, "#22c55e", ic=kar("h-bear", 140, -112, 330) + kapaligoz(140, -112, 330), x0=44)
def b2(h, sesi, hx=250, hb=430, renk="#f59e0b", t=1, sx=0):
    return lambda: orman(True, t) + ayiyatak(560, 690, .86) + zzz(770, 400) + kar(h, hx, 735, hb) + ses(sesi, hx+20, 735-hb*.98, 74 if len(sesi) < 9 else 56, renk) + kar("s-kork", 1040, 755, 430, ters=True) + balon("Shh!", 1000, 290, 190, 104, 30, 120, 54, "#7c3aed")
B2 = [
 S("Bear is sleeping. Good night, Bear!", "Ayı uyuyor. İyi geceler Ayı!",
   lambda: orman(True, 2) + ayiyatak(300, 710, 1.05) + zzz(580, 330) + mantar(1090, 720, 1.1)),
 S("Here comes Duck. \"Quack, quack!\" \"Shh!\" says Nutty.", "Ördek geliyor. \"Vak, vak!\" \"Şşt!\" diyor Nutty.", b2("h-duck", "Quack!", t=3)),
 S("Here comes Frog. \"Ribbit, ribbit!\" \"Shh!\" says Nutty.", "Kurbağa geliyor. \"Vırak, vırak!\" \"Şşt!\" diyor Nutty.", b2("h-frog", "Ribbit!", renk="#22c55e", t=4)),
 S("Here comes Cow. \"Moo, moo!\" \"Shh!\" says Nutty.", "İnek geliyor. \"Möö, möö!\" \"Şşt!\" diyor Nutty.", b2("h-cow", "Moo!", hb=480, renk="#ec4899", t=5)),
 S("Here comes Rooster. \"Cock-a-doodle-doo!\" \"Shh!\" says Nutty.", "Horoz geliyor. \"Ü-ürü-üü!\" \"Şşt!\" diyor Nutty.", b2("h-rooster", "Cock-a-doodle-doo!", hx=330, hb=430, renk="#ef4444", t=6)),
 S("Now it is quiet. Nutty is happy.", "Şimdi her yer sessiz. Nutty mutlu.",
   lambda: orman(True, 7) + ayiyatak(400, 640, .82) + zzz(600, 350) + kar("h-cow", 120, 700, 330) + kar("h-duck", 290, 755, 290) + kar("h-frog", 950, 765, 270) + kar("h-rooster", 1100, 730, 290) + kar("s-ukala", 690, 775, 420)),
 S("Here comes Ladybug. Ladybug is very quiet. \"Shhhhh!\" says Nutty.", "Uğur böceği geliyor. Uğur böceği çok sessiz. \"Şşşşşt!\" diyor Nutty.",
   lambda: orman(True, 8) + ayiyatak(660, 650, .78) + kar("h-ladybug", 110, 755, 190) + kar("s-kizgin", 380, 765, 560) + ses("SHHHHH!", 500, 190, 150, "#ef4444", -5)),
 S("Oh no! Bear is awake! \"Nutty, you are loud!\" says Bear.", "Eyvah! Ayı uyandı! \"Nutty, sen çok gürültücüsün!\" diyor Ayı.",
   lambda: orman(True, 9) + yatak(560, 690, .9, "#22c55e", ic=kar("h-bear", 150, -92, 420), x0=44) + balon("Nutty, you|are loud!", 960, 250, 370, 170, -150, 120, 56) + kar("s-olu", 300, 750, 540) + kar("h-ladybug", 90, 765, 140)),
]

# ---------- 3. Nutty'nin Kar Günü ----------
def karli(t=1, kar_=True):
    r = random.Random(t); s = gok("#93c5fd", "#e0f2fe") + bulut(240, 120, 1.1) + bulut(860, 90, 1.3)
    s += "".join(cam(x, 560, o, karli=True) for x, o in ((90, .9), (250, .65), (1000, .75), (1130, 1))) + tepe(560, "#f1f5f9", 50) + tepe(630, "#ffffff", 20)
    return s + ("".join(el(r.randint(0, 1200), r.randint(0, 780), b, b, "#fff", "none", 0, 'opacity=".9"') for b in [4, 5, 6, 8]*22) if kar_ else "")
def kisoda(*u, gece=False): return oda("#ffe4e6", "#c98d5a", gece, "#fecdd3", "#60a5fa") + "".join(u)
def bot(x, y, o=1, f="#22c55e"): return g(yol("M-30-86h52v48q40 4 44 38h-96z", f) + rect(-36, -100, 64, 22, "#fff", 10) + rect(-34, -8, 106, 14, "#14532d", 6), x, y, o)
def botlar(x, y, b):   # sincabın ayaklarına
    o = b/420*.55; return bot(x-.095*b, y+.012*b, (-o, o)) + bot(x+.035*b, y+.012*b, o)
def eldiven(x, y, o=1, a=0, f="#3b82f6"): return g(yol("M-26 0v-50q-2-34 26-34t28 34v4q20-16 28 0q4 14-28 34v12z", f) + rect(-32, -6, 60, 24, "#fff", 10), x, y, o, a)
def buzdolabi(x, y, o=1, acik=False, ic=""):
    if not acik: return g(golge(0, 4, 150) + rect(-120, -430, 240, 430, "#e2e8f0", 22) + yol("M-120-290h240", sw=5) + rect(-96, -390, 14, 70, "#94a3b8", 7) + rect(-96, -250, 14, 100, "#94a3b8", 7), x, y, o)
    return g(golge(0, 4, 190) + rect(-130, -450, 260, 450, "#e2e8f0", 22) + rect(-108, -428, 216, 406, "#dbeafe", 12) + "".join(rect(-108, k, 216, 10, "#93c5fd", 0, "none", 0) for k in (-320, -210, -110)) +
        yol("M130-450l110 40v420l-110-10z", "#cbd5e1") + yol("M150-420l74 28v130l-74-14z", "#eff6ff", sw=3) + rect(-86, -390, 36, 70, "#fff", 6, sw=4) + yol("M-86-390l18-22 18 22", "#60a5fa", sw=4) + el(60, -346, 26, 26, "#ef4444", sw=4) + el(12, -344, 24, 24, "#22c55e", sw=4) + yol("M-90-110l60-44 60 44z", "#fde047", sw=4) + ic, x, y, o)
def kapi(x, y, o=1, acik=None):
    if acik: i = _id(); return g(f'<clipPath id="{i}"><rect x="-130" y="-470" width="260" height="470"/></clipPath><g clip-path="url(#{i})"><g transform="translate(-352 -470) scale(.588)">{acik}</g></g>' + rect(-140, -480, 280, 484, "none", 8, "#b45309", 24) + yol("M140-470l120 40v450l-120-20z", "#d97706") + el(236, -190, 10, 10, "#fde047"), x, y, o)
B3 = [
 S("Nutty looks out of the window. Everything is white! \"It's snowing!\" he says.", "Nutty pencereden bakar. Her yer bembeyaz! \"Kar yağıyor!\" der.",
   lambda: kisoda(pencere(480, 90, 400, 330, karli(4), "#60a5fa"), kar("s-kutla", 400, 740, 600), lamba(1060, 700, 1.3))),
 S("\"I want to make a snowman!\" says Nutty. \"But first, I need warm clothes.\"", "\"Kardan adam yapmak istiyorum!\" der Nutty. \"Ama önce sıcak giysiler lazım.\"",
   lambda: kisoda(dolap(1010, 690, 1.05), kar("s-yukari", 380, 740, 580), dusunce(g(el(0, 48, 46, 40, "#fff") + el(0, -18, 33, 30, "#fff") + el(-10, -24, 4, 5, K, "none", 0) + el(10, -24, 4, 5, K, "none", 0) + yol("M0-16l26 6-26 4z", "#fb923c", sw=3) + rect(-24, -74, 48, 28, "#1f1633", 4) + rect(-36, -50, 72, 8, "#1f1633", 4) + yol("M-46 34l-30-20M46 34l30-20", sw=6), 0, 0, 1), 700, 190, 300, 220, -190, 130))),
 S("He puts on his red hat. Is he ready? No, not yet!", "Kırmızı beresini takar. Hazır mı? Hayır, daha değil!",
   lambda: kisoda(tablo(140, 130, ic=palamut(1)), rect(790, 200, 260, 430, "#e0f2fe", 130, "#b45309", 20), '<clipPath id="ayna"><rect x="800" y="210" width="240" height="410" rx="120"/></clipPath><g clip-path="url(#ayna)" opacity=".85">' + kar("s-bere", 915, 640, 440, ters=True) + "</g>" + yol("M850 300l60-52", s="#fff", sw=12, ek='opacity=".8"'), kar("s-bere", 470, 740, 640))),
 S("He puts on his long scarf and his green boots. Is he ready? No, not yet!", "Uzun atkısını takar, yeşil botlarını giyer. Hazır mı? Hayır, daha değil!",
   lambda: kisoda(pencere(130, 110, 230, 210, karli(5), "#60a5fa"), dolap(1010, 690, 1.0), kar("s-kis2", 560, 735, 640), botlar(560, 735, 640))),
 S("Where are his gloves? They aren't under the bed. They aren't in the wardrobe.", "Eldivenleri nerede? Yatağın altında değil. Dolapta da değil.",
   lambda: kisoda(dolap(1060, 650, .95), yatak(70, 640, .78, "#60a5fa"), kar("s-kis-saskin", 740, 760, 560), botlar(740, 760, 560), ses("?", 560, 260, 130, "#7c3aed", -14), ses("?", 905, 210, 110, "#ec4899", 12))),
 S("They are in the fridge! \"Brrr! They are very cold!\" says Nutty.", "Buzdolabındalar! \"Brrr! Çok soğuklar!\" der Nutty.",
   lambda: oda("#dcfce7", "#cbd5e1", kagit="#bbf7d0", hali="") + rect(0, 380, 330, 170, "#fff", 8) + rect(-10, 356, 350, 30, "#94a3b8", 8) + buzdolabi(790, 720, 1.25, True, eldiven(-50, -230, .8, -8) + eldiven(34, -230, .8, 8)) + kar("s-kis-saskin", 420, 750, 560) + botlar(420, 750, 560) + ses("Brrr!", 330, 190, 110, "#3b82f6")),
 S("Now Nutty is ready. He opens the door. \"Hello, snow!\"", "Nutty artık hazır. Kapıyı açar. \"Merhaba kar!\"",
   lambda: kisoda(kapi(820, 690, 1.15, gok("#fef9c3", "#fefce8")), kar("s-kis-kutla", 430, 745, 620), botlar(430, 745, 620), eldiven(430-.235*620, 745-.36*620, .95, -48), eldiven(430+.235*620, 745-.36*620, (-.95, .95), 48), balon("Hello, snow!", 380, 110, 420, 110, 20, 100, 60))),
 S("But there is no snow! The sun is shining and the grass is green.", "Ama kar yok! Güneş parlıyor, çimenler yemyeşil.",
   lambda: orman(t=21) + kar("s-kis-saskin", 560, 745, 640) + botlar(560, 745, 640) + eldiven(560-.26*640, 745-.345*640, .95, -55) + eldiven(560+.26*640, 745-.345*640, (-.95, .95), 55) + kar("h-butterfly", 860, 380, 170, a=15) + yol("M960 735q40-22 96-10t70 22q-80 22-166-12z", "#bae6fd", "#7dd3fc", 5)),
 S("Rabbit laughs. \"Nutty, it's sunny now! Take off your hat and play football with me!\"", "Tavşan güler. \"Nutty, artık hava güneşli! Bereni çıkar da benimle futbol oyna!\"",
   lambda: orman(t=23) + kar("h-rabbit", 850, 735, 500) + topu(700, 715, 52) + kar("s-kis-uzgun", 330, 745, 580) + botlar(330, 745, 580) + ses("Ha ha!", 930, 235, 76, "#ec4899", 8)),
 S("That night, Nutty goes to bed in his hat, scarf and boots. \"Tomorrow, I'm ready!\"", "O gece Nutty beresi, atkısı ve botlarıyla yatağa girer. \"Yarın hazırım!\"",
   lambda: kisoda(pencere(840, 110, 270, 240, gok("#1e1b4b", "#4338ca") + yildizlar() + ay(600, 300, 110), "#60a5fa"), g(bot(0, 0, 1.1), 905, 462, 1, -90), g(bot(0, 0, 1.1), 945, 470, 1, -90), yatak(180, 690, 1.15, "#3b82f6", ic=kar("s-kis-uyku", 130, -106, 340), x0=44), zzz(500, 260), gece=True)),
]

# ---------- 4. Kaplumbağanın Otobüsü ----------
def yolsahne(t=1, ev=True, kay=0):
    s = gok() + gunes(1080, 110, 52) + bulut(200, 110) + bulut(700, 80, .8) + tepe(440, "#86efac", 60, kay) + tepe(480, "#4ade80", 30, -kay)
    r = random.Random(t)
    for x in range(60-kay % 90, 1250, 230): s += agac(x, 520, r.uniform(.5, .66)) if r.random() < .6 else cam(x, 520, .7)
    return s + rect(0, 520, 1200, 24, "#e2e8f0", 0, K, 4) + rect(0, 542, 1200, 262, "#64748b", 0, "none", 0) + "".join(rect(x, 660, 90, 14, "#fff", 4, "none", 0) for x in range(-40+kay % 80, 1200, 170))
def tekerlek(x, y, r=52): return el(x, y, r, r, "#334155") + el(x, y, r*.5, r*.5, "#cbd5e1") + el(x, y, 7, 7, K, "none", 0)
def otobus(x, y, o=1, sofor=True, yolcu="s-normal", yb=300):
    d, f = grad("#fde047", "#f59e0b")
    s = d + golge(0, 60, 420, 26) + rect(-380, -330, 760, 340, f, 44) + rect(-380, -90, 760, 26, "#ef4444", 0, K, 4)
    ic = _id(); s += f'<clipPath id="{ic}"><rect x="-340" y="-290" width="440" height="160" rx="18"/><rect x="130" y="-290" width="220" height="160" rx="18"/></clipPath>' + rect(-340, -290, 440, 160, "#dff3ff", 18) + rect(130, -290, 220, 160, "#dff3ff", 18)
    s += f'<g clip-path="url(#{ic})">' + (kar("h-turtle", 235, -72, 260) if sofor else "") + (kar(yolcu, -130, -50, yb) if yolcu else "") + '</g>' + rect(-340, -290, 440, 160, "none", 18) + rect(130, -290, 220, 160, "none", 18) + yol("M-190-290v0", sw=5)
    s += rect(-150, -56, 300, 46, "#fff", 10, K, 4) + f'<text x="0" y="-20" text-anchor="middle" font-family="Baloo" font-weight="800" font-size="36" fill="#1f1633">SCHOOL BUS</text>' + el(362, -40, 16, 20, "#fef9c3") + tekerlek(-230, 14) + tekerlek(230, 14)
    return g(s, x, y, o)
def bisiklet(x, y, o=1): return g(tekerlek(-90, -44, 44) + tekerlek(90, -44, 44) + yol("M-90-44l50-80h90l40 80M-40-124l50 80h-100M50-124l-8-34h30M-40-124l-6-22h-24h48", s="#ef4444", sw=11), x, y, o)
def okul(x, y, o=1): return g(rect(-330, -260, 660, 260, "#fca5a5", 6) + yol("M-360-256L-300-350H300L360-256z", "#dc2626") + rect(-90, -340, 180, 340, "#fecaca", 4) + yol("M-116-336L0-430 116-336z", "#b91c1c") + rect(-60, -130, 120, 130, "#92400e", 6) + yol("M0-130V0") + el(-12, -62, 6, 6, "#fde047", "none", 0) + el(12, -62, 6, 6, "#fde047", "none", 0) +
    "".join(rect(a, -200, 84, 90, "#dff3ff", 8) + yol(f"M{a+42}-200v90M{a}-155h84", sw=4) for a in (-300, -196, 112, 216)) + saat(0, -250, 10, 0, 46) + rect(-84, -192, 168, 40, "#fff", 6, sw=4) + '<text x="0" y="-160" text-anchor="middle" font-family="Baloo" font-weight="800" font-size="34" fill="#1f1633">SCHOOL</text>', x, y, o)
def okulbahce(t=1): return gok() + gunes(1090, 110, 52) + bulut(170, 110) + tepe(500, "#4ade80", 30) + okul(690, 560, 1.12) + rect(0, 556, 1200, 250, "#e7d7bd", 0, "none", 0) + yol("M0 556H1200", sw=5) + cali(70, 575, .9) + cali(1150, 575, .8)
def takvim(x, y, o=1): return g(rect(-120, -130, 240, 240, "#fff", 14) + rect(-120, -130, 240, 66, "#ef4444", 14) + rect(-118, -84, 236, 20, "#ef4444", 0, "none", 0) + '<text y="-80" text-anchor="middle" font-family="Baloo" font-weight="800" font-size="42" fill="#fff">SATURDAY</text>' + yol("M-70-150v34M70-150v34", sw=10) + '<text y="72" text-anchor="middle" font-family="Baloo" font-weight="800" font-size="130" fill="#1f1633">16</text>', x, y, o)
def dondurma(x, y, o=1, f="#f9a8d4"): return g(yol("M-26-40h52l-26 90z", "#f3c27a") + el(0, -58, 34, 32, f) + el(0, -98, 25, 23, "#fef3c7") + el(6, -124, 9, 9, "#ef4444"), x, y, o)
def saatli(ic, s, d): return ic + g(saat(0, 0, s, d, 92), 130, 130)
B4 = [
 S("It is seven o'clock. Nutty gets up and eats his breakfast.", "Saat yedi. Nutty kalkar ve kahvaltısını yapar.",
   lambda: oda("#fef3c7", "#d99a5b", kagit="#fde68a", hali="#86efac") + pencere(850, 100, 240, 210, perde="#22c55e") + saat(330, 190, 7, 0, 96) + kar("s-mutlu", 560, 700, 560) + golge(600, 770, 420) + rect(230, 600, 740, 40, "#fbbf24", 14) + rect(270, 640, 36, 140, "#d97706", 8) + rect(894, 640, 36, 140, "#d97706", 8) + el(620, 594, 92, 18, "#fff") + el(596, 580, 26, 14, "#b45309") + el(644, 580, 26, 14, "#b45309") + el(620, 568, 26, 14, "#b45309") + rect(780, 520, 60, 80, "#fff", 8) + rect(784, 546, 52, 50, "#fef9c3", 6, "none", 0) + rect(370, 540, 70, 60, "#60a5fa", 10) + yol("M370 556h-22v28h22", sw=8)),
 S("At half past seven, he waits for the school bus. Here it comes!", "Saat yedi buçukta okul servisini bekler. İşte geliyor!",
   lambda: saatli(yolsahne(2), 7, 30) + otobus(860, 610, .78, True, None) + rect(236, 330, 14, 400, "#64748b", 4) + rect(172, 270, 142, 96, "#3b82f6", 12) + '<text x="243" y="336" text-anchor="middle" font-family="Baloo" font-weight="800" font-size="52" fill="#fff">BUS</text>' + kar("s-sag", 400, 765, 470)),
 S("But today there is a new driver. It's Turtle! \"Good morning! Sit down, please,\" says Turtle.", "Ama bugün yeni bir şoför var. Kaplumbağa! \"Günaydın! Lütfen otur,\" der Kaplumbağa.",
   lambda: rect(0, 0, 1200, 800, "#fde68a", 0, "none", 0) + rect(40, 60, 700, 330, "#bae6fd", 24) + tepe(330, "none") + yol("M42 330q180-70 350-20t346-20v76q0 22-24 22h-648q-24 0-24-24z", "#4ade80", sw=4) + gunes(640, 130, 34, False) + rect(800, 60, 360, 330, "#bae6fd", 24) + yol("M802 320q180-60 356 0v46q0 22-24 22h-308q-24 0-24-24z", "#4ade80", sw=4) + rect(0, 640, 1200, 170, "#94a3b8", 0, K, 5) + rect(60, 420, 270, 300, "#7c3aed", 34) + kar("h-turtle", 330, 730, 560) + yol("M600 730l-44-150", sw=16, s="#475569") + el(548, 560, 84, 32, "none", "#334155", 18, 'transform="rotate(-28 548 560)"') + kar("s-saskin", 900, 750, 540) + balon("Good morning!", 480, 150, 420, 104, -90, 130, 54)),
 S("The bus is very, very slow. It is eight o'clock. Rabbit goes past on his bike.", "Otobüs çok, çok yavaş. Saat sekiz. Tavşan bisikletiyle yanlarından geçer.",
   lambda: saatli(yolsahne(4, kay=30), 8, 0) + otobus(440, 590, .82) + bisiklet(960, 752, 1.25) + kar("h-rabbit", 950, 655, 330) + "".join(yol(f"M{x} {y}h-70", s="#fff", sw=8, ek='opacity=".9"') for x, y in ((800, 560), (770, 620), (800, 690)))),
 S("It is nine o'clock. A snail goes past! \"Hello, Nutty! Goodbye, Nutty!\" says Snail.", "Saat dokuz. Bir salyangoz yanlarından geçer! \"Merhaba Nutty! Hoşça kal Nutty!\" der Salyangoz.",
   lambda: saatli(yolsahne(5, kay=50), 9, 0) + otobus(480, 590, .82, yolcu="s-saskin") + kar("h-snail", 990, 765, 300, ters=True) + balon("Goodbye,|Nutty!", 985, 360, 290, 160, 60, 150, 54)),
 S("\"Can we go faster, please?\" asks Nutty. \"Yes, of course,\" says Turtle. But the bus goes slower!", "\"Daha hızlı gidebilir miyiz lütfen?\" diye sorar Nutty. \"Tabii ki,\" der Kaplumbağa. Ama otobüs daha da yavaşlar!",
   lambda: yolsahne(6, kay=70) + otobus(600, 610, 1.08, yolcu="s-kizgin", yb=310) + balon("Faster, please!", 390, 105, 450, 104, 60, 150, 56) + balon("Of course!", 960, 130, 320, 104, -90, 140, 54) + kar("h-butterfly", 1110, 420, 130)),
 S("\"We're late for school!\" says Nutty. \"Look at the flowers,\" says Turtle. \"Look at the blue sky. It's beautiful!\"", "\"Okula geç kaldık!\" der Nutty. \"Çiçeklere bak,\" der Kaplumbağa. \"Mavi gökyüzüne bak. Çok güzel!\"",
   lambda: gok() + gunes(1060, 120) + bulut(260, 110, 1.2) + bulut(720, 150, .8) + cimen(t=33) + "".join(cicek(60+i*58+(i % 3)*9, 640+(i*37 % 60), ["#f472b6", "#c084fc", "#fb923c", "#fff", "#ef4444"][i % 5], 1.25) for i in range(20)) + otobus(610, 610, .95, yolcu="s-uzgun") + "".join(cicek(40+i*76, 770+(i*29 % 24), ["#ef4444", "#fff", "#f472b6", "#fb923c", "#c084fc"][i % 5], 1.5) for i in range(16)) + kar("h-bee", 180, 420, 120) + kar("h-butterfly", 1080, 430, 130)),
 S("It is ten o'clock. At last, they are at school! Nutty runs to the door.", "Saat on. Sonunda okuldalar! Nutty kapıya koşar.",
   lambda: okulbahce() + kar("s-kutla", 560, 735, 420, a=8) + "".join(yol(f"M{x} {y}h-80", s="#fff", sw=9) for x, y in ((420, 600), (390, 650), (420, 700))) + otobus(130, 700, .55, yolcu=None)),
 S("The door is closed. There are no children. There are no teachers. \"Where is everyone?\"", "Kapı kapalı. Hiç çocuk yok. Hiç öğretmen yok. \"Herkes nerede?\"",
   lambda: okulbahce() + kar("s-saskin", 420, 750, 560) + ses("?", 180, 350, 130, "#7c3aed", -14) + ses("?", 90, 520, 100, "#ec4899", 12) + g(yol("M-20 0q30-30 60 0t60 0", s="#a8845a", sw=5), 900, 690)),
 S("Turtle looks at his calendar and smiles. \"Nutty, it's Saturday! There is no school today. Let's have an ice cream!\"", "Kaplumbağa takvimine bakar ve gülümser. \"Nutty, bugün cumartesi! Bugün okul yok. Hadi dondurma yiyelim!\"",
   lambda: okulbahce() + kar("h-turtle", 820, 745, 560) + takvim(1060, 330, 1.0) + kar("s-olu", 340, 750, 560) + dondurma(650, 640, 1.25) + dondurma(560, 620, 1.05, "#a7f3d0")),
]

# ---------- 5. Gece Yarısı Hırsızı ----------
def mutfak(gece=False, *u):
    s = oda("#ecfccb", "#e2e8f0", gece, "#d9f99d", "")
    c = ("#fff", "#94a3b8", "#86efac") if not gece else ("#5b5a9e", "#3f3d78", "#4a7a78")
    s += "".join(rect(x, 400, 190, 160, c[2], 8) + el(x+(166 if i % 2 == 0 else 24), 470, 8, 8, "#fde047") for i, x in enumerate((640, 830, 1020))) + rect(620, 372, 620, 34, c[1], 8) + pencere(90, 90, 230, 200, None if not gece else gok("#1e1b4b", "#4338ca") + yildizlar() + ay(600, 280, 110), "#fb923c") + rect(660, 110, 230, 150, c[2], 10) + rect(910, 110, 230, 150, c[2], 10) + yol("M775 110v150M1025 110v150")
    return s + "".join(u)
def kavanoz(x, y, o=1, dolu=5, kapak=True, etiket="COOKIES"):
    p = [(-40, -30), (0, -26), (40, -32), (-22, -66), (22, -68), (-44, -98), (0, -104), (44, -100)]
    return g(golge(0, 4, 90) + rect(-80, -170, 160, 172, "#e0f2fe", 34, K, 5, 'fill-opacity=".85"') + "".join(kurabiye(a, b, .62) for a, b in p[:dolu]) + rect(-62, -92, 124, 46, "#fff", 8, K, 4) + f'<text x="0" y="-58" text-anchor="middle" font-family="Baloo" font-weight="800" font-size="{25}" fill="#1f1633">{etiket}</text>' + yol("M-56-150q-8 40-4 90", s="#fff", sw=9, ek='opacity=".9"') + (rect(-66, -198, 132, 32, "#ef4444", 12) + el(0, -206, 16, 13, "#ef4444") if kapak else ""), x, y, o)
def kurabiye(x, y, o=1): return g(el(0, 0, 34, 30, "#d99a4e", K, 4) + "".join(el(a, b, 5, 5, "#5b2e0e", "none", 0) for a, b in ((-12, -8), (10, -12), (2, 6), (-14, 10), (18, 6))), x, y, o)
def kirinti(x, y, n=14, t=1, w=200): r = random.Random(t); return "".join(el(x+r.randint(-w, w), y+r.randint(-20, 20), r.randint(4, 9), r.randint(3, 6), "#b9772f", K, 2) for _ in range(n))
def buyutec(x, y, o=1, a=0): return g(yol("M34 34l70 70", s="#92400e", sw=24) + yol("M34 34l70 70", s="#d97706", sw=14) + el(0, 0, 52, 52, "#dff3ff", K, 12, 'fill-opacity=".55"') + el(0, 0, 50, 50, "none", "#fbbf24", 6) + yol("M-26-10q6-20 24-22", s="#fff", sw=8), x, y, o, a)
def ayak(x, y, o=1, a=0, f="#fff"): return g(el(0, 0, 20, 27, f, "#cbd5e1", 3) + "".join(el(i*13, -34+abs(i)*5, 8, 10, f, "#cbd5e1", 3) for i in (-1, 0, 1)), x, y, o, a)
def koltuk(x, y, o=1, f="#8b5cf6"): return g(golge(0, 6, 280) + rect(-230, -250, 460, 190, f, 44) + rect(-270, -170, 90, 172, f, 34) + rect(180, -170, 90, 172, f, 34) + rect(-190, -110, 380, 84, "#a78bfa", 22) + rect(-190, -32, 380, 34, f, 8), x, y, o)
def tupluk(x, y, o=1): return g(yol("M-60 0q-16-90 20-110h80q36 20 20 110z", "#fff") + yol("M-44-110q44 26 88 0", sw=5) + '<text x="0" y="-32" text-anchor="middle" font-family="Baloo" font-weight="800" font-size="34" fill="#1f1633">FLOUR</text>', x, y, o)
def unlu(x, y, a=330, b=54): return el(x, y, a, b, "#ffffff", "none", 0, 'opacity=".95"') + el(x-a*.7, y+b*.4, a*.35, b*.5, "#fff", "none", 0) + el(x+a*.72, y-b*.2, a*.36, b*.55, "#fff", "none", 0)
def notk(x, y, w, h, t, a=-4, b=40): sat = t.split("|"); return g(rect(-w/2, -h/2, w, h, "#fef9c3", 6) + rect(-34, -h/2-16, 68, 30, "#fda4af", 3, "none", 0, 'opacity=".85"') + "".join(f'<text x="0" y="{-(len(sat)-1)*b*.6+i*b*1.2+b*.34:.0f}" text-anchor="middle" font-family="Baloo" font-weight="700" font-size="{b}" fill="#1f1633">{q}</text>' for i, q in enumerate(sat)), x, y, 1, a)
B5 = [
 S("On Monday morning, Nutty opened the cookie jar. It was empty! \"Who ate my cookies?\" he shouted.", "Pazartesi sabahı Nutty kurabiye kavanozunu açtı. Bomboştu! \"Kurabiyelerimi kim yedi?\" diye bağırdı.",
   lambda: mutfak(False, kavanoz(870, 376, 1.25, 0, False), g(rect(-66, -16, 132, 32, "#ef4444", 12), 1060, 352, 1, 12), kar("s-kizgin", 440, 745, 640))),
 S("There were crumbs on the floor, but there was nobody in the kitchen. \"There is a thief in my house!\" said Nutty.", "Yerde kırıntılar vardı ama mutfakta kimse yoktu. \"Evimde bir hırsız var!\" dedi Nutty.",
   lambda: mutfak(False, kirinti(720, 690, 26, 2, 330), kavanoz(1080, 376, .9, 0, False), kar("s-kork", 330, 740, 600), ses("!", 520, 250, 130, "#ef4444", 10))),
 S("Nutty put on his detective hat. First, he asked Cat. \"I was asleep on the sofa,\" said Cat. \"And I don't like cookies!\"", "Nutty dedektif şapkasını taktı. Önce Kedi'ye sordu. \"Kanepede uyuyordum,\" dedi Kedi. \"Hem ben kurabiye sevmem!\"",
   lambda: oda("#fae8ff", "#c98d5a", kagit="#f5d0fe", hali="#fbbf24") + tablo(160, 110, 170, 130, kar("h-mouse", 0, 46, 110)) + lamba(1120, 540, 1.3) + koltuk(800, 690, 1.15) + kar("h-cat", 810, 640, 440) + kar("s-dedektif", 330, 745, 580) + buyutec(492, 560, 1.1)),
 S("Then he asked Mouse. \"I was at a party,\" said Mouse. \"I danced all night!\"", "Sonra Fare'ye sordu. \"Bir partideydim,\" dedi Fare. \"Bütün gece dans ettim!\"",
   lambda: oda("#dbeafe", "#c98d5a", kagit="#bfdbfe", hali="#f472b6") + "".join(yol(f"M{x} {70+(i % 2)*16}l26 46 26-46z", c) for i, (x, c) in enumerate(zip(range(40, 1160, 86), ["#ef4444", "#fbbf24", "#22c55e", "#3b82f6", "#ec4899"]*3))) + yol("M20 66Q600 110 1180 66", sw=5) + kar("h-mouse", 830, 735, 480, a=-10) + ses("♪", 640, 330, 110, "#ec4899", -10) + ses("♫", 1040, 300, 130, "#7c3aed", 12) + kar("s-dedektif", 330, 745, 580) + buyutec(492, 560, 1.1)),
 S("Nutty had a plan. He bought new cookies and put flour on the kitchen floor. \"The thief will leave footprints,\" he said.", "Nutty'nin bir planı vardı. Yeni kurabiyeler aldı ve mutfağın yerine un serpti. \"Hırsız ayak izi bırakacak,\" dedi.",
   lambda: mutfak(False, kavanoz(900, 376, 1.1, 8), unlu(770, 700, 330, 56), kar("s-dedektif2", 330, 745, 580), tupluk(545, 690, 1.05))),
 S("At midnight, there was a strange noise. Crunch! Crunch! Crunch! Cat and Mouse woke up, but Nutty didn't come.", "Gece yarısı tuhaf bir ses duyuldu. Kıtır! Kıtır! Kıtır! Kedi ve Fare uyandı ama Nutty gelmedi.",
   lambda: mutfak(True, saat(470, 180, 12, 0, 80), unlu(800, 700, 330, 56) + rect(0, 0, 1200, 800, "#1e1b4b", 0, "none", 0, 'opacity=".25"'), g(kar("s-uyur-gezer", 0, 0, 470, ek='style="filter:brightness(0)" opacity=".72"'), 840, 640), ses("CRUNCH!", 860, 160, 104, "#f59e0b", -6), ses("CRUNCH!", 1010, 300, 66, "#f59e0b", 8), kar("h-cat", 250, 750, 440), kar("h-mouse", 440, 770, 270))),
 S("In the morning, the jar was empty again. But this time, there were footprints in the flour!", "Sabah kavanoz yine boştu. Ama bu sefer unda ayak izleri vardı!",
   lambda: mutfak(False, kavanoz(940, 376, 1.1, 0, False), unlu(760, 690, 380, 70), "".join(ayak(560+i*62, 690+(24 if i % 2 else -18), .8, 80, "#a8a29e") for i in range(8)), kar("s-dedektif", 280, 745, 580), buyutec(455, 590, 1.35))),
 S("Nutty followed the footprints. They went out of the kitchen, up the stairs and into a bedroom. It was his bedroom!", "Nutty ayak izlerini takip etti. İzler mutfaktan çıkıyor, merdivenden yukarı gidiyor ve bir yatak odasına giriyordu. Bu onun yatak odasıydı!",
   lambda: oda("#fef3c7", "#c98d5a", kagit="#fde68a", hali="") + "".join(rect(430+i*96, 690-i*62, 800, 70, "#d99a5b" if i % 2 else "#e6ad6e", 4) for i in range(6)) + rect(940, 60, 200, 326, "#8b5cf6", 10) + '<rect x="966" y="110" width="148" height="56" rx="8" fill="#fff" stroke="#4a2410" stroke-width="4"/><text x="1040" y="150" text-anchor="middle" font-family="Baloo" font-weight="800" font-size="40" fill="#1f1633">NUTTY</text>' + el(1112, 240, 9, 9, "#fde047") + "".join(ayak(482+i*96, 676-i*62, .72, 70) for i in range(6)) + ayak(300, 760, .75, 80) + ayak(370, 735, .75, 70) + kar("s-kovboy", 220, 720, 540)),
 S("\"Look at your feet!\" said Mouse. They were white with flour. \"I was the thief!\" said Nutty. \"I walked in my sleep!\"", "\"Ayaklarına bak!\" dedi Fare. Ayakları undan bembeyazdı. \"Hırsız benmişim!\" dedi Nutty. \"Uykumda yürümüşüm!\"",
   lambda: oda("#ede9fe", "#c98d5a", kagit="#ddd6fe", hali="#60a5fa") + yatak(560, 610, .84, "#a78bfa") + kirinti(860, 455, 12, 5, 120) + kar("s-saskin", 460, 740, 620) + el(460-.075*620, 740-.012*620, 46, 21, "#fff", "#cbd5e1", 4) + el(460+.035*620, 740-.012*620, 46, 21, "#fff", "#cbd5e1", 4) + kar("h-mouse", 830, 765, 300) + kar("h-cat", 1040, 765, 400)),
 S("That night, Nutty wrote a note: \"Dear Nutty, please go back to bed.\" In the morning, the cookies were still there. But there was a new note: \"OK. But where is the milk?\"", "O gece Nutty bir not yazdı: \"Sevgili Nutty, lütfen yatağına dön.\" Sabah kurabiyeler hâlâ yerindeydi. Ama yeni bir not vardı: \"Tamam. Peki süt nerede?\"",
   lambda: mutfak(False, kavanoz(1090, 376, 1.0, 8), notk(560, 170, 330, 190, "Dear Nutty,|please go|back to bed.", -4, 44), notk(865, 215, 270, 150, "OK. But where|is the milk?", 5, 38), kar("s-olu", 330, 750, 600), kar("h-cat", 720, 765, 380), kar("h-mouse", 930, 770, 260))),
]

# ---------- 6. Martı Simidimi Çaldı! ----------
def simit(x, y, o=1, yarim=False):
    s = el(0, 0, 44, 40, "none", K, 34) + el(0, 0, 44, 40, "none", "#c9782b", 25) + el(0, 0, 44, 40, "none", "#e09a48", 10, 'opacity=".8" stroke-dasharray="26 9"') + "".join(el(math.cos(i*.7)*45, math.sin(i*.7)*41, 3.4, 2.4, "#fff3d6", "none", 0) for i in range(9)) + "".join(el(math.cos(i*.7+.3)*37, math.sin(i*.7+.3)*33, 3, 2.2, "#fff3d6", "none", 0) for i in range(9))
    if yarim: i = _id(); s = f'<clipPath id="{i}"><rect x="-80" y="-80" width="84" height="160"/></clipPath><g clip-path="url(#{i})">{s}</g>' + el(2, -40, 8, 15, "#fde7bd", K, 4) + el(2, 40, 8, 15, "#fde7bd", K, 4)
    return g(s, x, y, o)
def galata(x, y, o=1): return g(rect(-70, -400, 140, 400, "#e7d3b1", 4) + "".join(yol(f"M-70 {k}h140", sw=2, ek='opacity=".3"') for k in range(-360, 0, 40)) + "".join(rect(a, k, 20, 38, "#7c5a36", 10, K, 3) for k in (-300, -200, -100) for a in (-44, 24)) + rect(-86, -450, 172, 56, "#d9bf94", 6) + "".join(rect(a, -440, 20, 40, "#7c5a36", 10, K, 3) for a in (-66, -28, 10, 48)) + rect(-96, -462, 192, 16, "#c9ab7b", 4) + yol("M-76-462L0-640 76-462z", "#64748b") + yol("M0-640v-30", sw=6) + el(0, -674, 7, 7, "#fbbf24", K, 3) + rect(-26, -64, 52, 64, "#7c5a36", 24), x, y, o)
def cami(x, y, o=1, f="#cbb9d9"): return g("".join(rect(a, -210, 14, 210, f, 2, "none", 0) + yol(f"M{a-2}-208l9-50 9 50z", f, "none", 0) + rect(a-5, -150, 24, 8, f, 2, "none", 0) for a in (-150, 136)) + rect(-110, -70, 220, 70, f, 0, "none", 0) + yol("M-80-68a80 78 0 0 1 160 0z", f, "none", 0) + yol("M-122-44a40 38 0 0 1 60-24zM122-44a40 38 0 0 0-60-24z", f, "none", 0) + rect(-3, -172, 6, 28, f, 0, "none", 0), x, y, o)
def evler(y, t=1, x0=0, x1=1200, k=1):
    r = random.Random(t); s = ""; x = x0
    while x < x1:
        w, h = r.randint(64, 104)*k, r.randint(90, 180)*k; c = r.choice(["#fca5a5", "#fdba74", "#fde68a", "#fbcfe8", "#a5f3fc", "#fed7aa", "#ddd6fe"])
        s += rect(x, y-h, w, h+20, c, 2, K, 3) + yol(f"M{x-5} {y-h}l{w/2+5}-{26*k} {w/2+5} {26*k}z", "#dc6b4a", sw=3) + "".join(rect(x+w*a-7*k, y-h+b*k, 15*k, 20*k, "#fff7d6", 2, K, 2) for a in (.3, .7) for b in range(16, int(h/k)-16, 38)); x += w
    return s
def deniz(y=470, a="#38bdf8", b="#0284c7", t=1):
    d, f = grad(a, b); r = random.Random(t)
    return d + rect(0, y, 1200, 800-y, f, 0, "none", 0) + "".join(yol(f"M{r.randint(0, 1150)} {k+r.randint(-9, 9)}q16-14 32 0t32 0", s="#fff", sw=5, ek='opacity=".5"') for k in range(y+24, 800, 26) for _ in range(4))
def istanbul(aksam=False, t=1, kule=870):
    s = gok("#fb7185", "#fde68a") + el(600, 440, 90, 90, "#fef3c7", "none", 0) + el(600, 440, 150, 150, "#fef3c7", "none", 0, 'opacity=".35"') if aksam else gok() + gunes(1080, 110, 52) + bulut(180, 120) + bulut(620, 80, .8)
    f = "#a26a8c" if aksam else "#c4b5d9"
    return s + tepe(420, "#c98aa0" if aksam else "#bbe3b8", 60) + cami(230, 420, 1.1, f) + cami(480, 425, .8, f) + (galata(kule, 450, .5) if kule else "") + evler(470, t, 0 if not kule else 640, 1200, .62)
def marti(x, y, b=300, simitli=False, a=0, ters=False):
    """Uçan martı: açık kanatlar + gövde."""
    o = b/300
    s = yol("M-40-10q-70-120-210-110q30 26 34 44q-28-4-44 4q34 18 48 40q90 60 172 52z", "#f8fafc") + yol("M-250-120q30 26 34 44q-28-4-44 4l-22-30z", "#374151", sw=4)
    s += yol("M40-10q70-120 210-110q-30 26-34 44q28-4 44 4q-34 18-48 40q-90 60-172 52z", "#e5e7eb") + yol("M250-120q-30 26-34 44q28-4 44 4l22-30z", "#374151", sw=4)
    i = _id(); s += f'<clipPath id="{i}"><rect x="-170" y="-220" width="340" height="300"/></clipPath><g clip-path="url(#{i})">' + kar("h-marti", 0, 120, 320, ucan=True) + "</g>"
    return g(s + (simit(0, 44, .95) if simitli else ""), x, y, (-o if ters else o, o), a)
def simitci(x, y, o=1):
    return g(golge(0, 40, 230) + rect(-170, -190, 340, 190, "#ef4444", 10) + rect(-180, -300, 360, 116, "#dff3ff", 8, K, 5, 'fill-opacity=".8"') + "".join(simit(-120+i*60, -222-(j*46), .55) for j in range(2) for i in range(5)) + rect(-196, -330, 392, 34, "#fbbf24", 8) + '<text x="0" y="-78" text-anchor="middle" font-family="Baloo" font-weight="800" font-size="92" fill="#fff">SİMİT</text>' + tekerlek(-104, 6, 44) + tekerlek(104, 6, 44), x, y, o)
def vapur(): # güverte
    return rect(0, 560, 1200, 250, "#d9a066", 0, K, 5) + "".join(yol(f"M0 {k}H1200", sw=2, ek='opacity=".3"') for k in (610, 670, 735)) + rect(-10, 452, 1220, 20, "#fff", 8) + "".join(rect(x, 466, 14, 100, "#fff", 2) for x in range(30, 1200, 110)) + g(el(0, 0, 58, 58, "none", K, 34) + el(0, 0, 58, 58, "none", "#fff", 25) + el(0, 0, 58, 58, "none", "#ef4444", 25, 'stroke-dasharray="45 46"'), 1080, 545)
def yuva(x, y, o=1, on=True):
    r = random.Random(4); return g(yol("M-190-60q190 60 380 0q-10 100-190 100t-190-100z", "#a16207") + "".join(yol(d, s="#5b3a0e", sw=6) for d in ("M-170-34q170 50 340-4", "M-150-4q150 44 300-6", "M-210-66l60 24", "M200-72l-60 26", "M-120 24l-40 20", "M130 20l44 16")) + "".join(yol(f"M{a} {b}l{c} {e}", s=["#5b3a0e", "#ca8a04", "#7c5310"][i % 3], sw=5) for i, (a, b, c, e) in enumerate((r.randint(-160, 110), r.randint(-26, 26), r.randint(30, 60), r.randint(-22, 22)) for _ in range(34))), x, y, o)
def tas(y=600): return rect(0, y, 1200, 800-y, "#d6c3a1", 0, K, 5) + "".join(rect(x+(45 if j % 2 else 0), y+8+j*62, 86, 56, "#e7d8bb", 8, "#a78b62", 3) for j in range(4) for x in range(-50, 1200, 92))
def balik(x, y, o=1, a=0): return g(yol("M60 0l54-36q-10 36 0 72z", "#60a5fa") + el(0, 0, 74, 38, "#93c5fd") + el(-38, -8, 9, 9, "#fff", K, 3) + el(-38, -8, 4, 4, K, "none", 0) + yol("M-10-20q14 20 0 40M16-22q14 22 0 44", sw=4) + yol("M-68 12q12 4 18-2", sw=4), x, y, o, a)
B6 = [
 S("Last Sunday, Nutty visited Istanbul with his friend Cat. It was a sunny day and the sea was blue.", "Geçen pazar Nutty, arkadaşı Kedi ile İstanbul'u gezdi. Güneşli bir gündü ve deniz masmaviydi.",
   lambda: istanbul(t=3) + deniz(470, t=2) + tas(640) + kar("s-gunes", 430, 765, 560) + kar("h-cat", 800, 768, 470) + marti(1010, 250, 130) + marti(330, 190, 90)),
 S("They bought two warm simits from a street seller. \"Mmm! They smell wonderful!\" said Nutty.", "Sokak satıcısından iki sıcak simit aldılar. \"Mmm! Çok güzel kokuyorlar!\" dedi Nutty.",
   lambda: gok() + bulut(200, 90) + bulut(900, 100, .8) + evler(560, 7, -10, 1200, 1.5) + tas(560) + simitci(880, 720, 1.15) + kar("s-mutlu", 300, 750, 560) + simit(300+.205*560, 750-.335*560, 1.05) + kar("h-cat", 590, 770, 420) + simit(590, 712, .85) + ses("Mmm!", 250, 210, 90, "#ec4899")),
 S("They took a ferry across the sea. Nutty held his simit up high. \"Look at this beautiful simit!\" he said.", "Vapura binip karşıya geçtiler. Nutty simidini havaya kaldırdı. \"Şu güzel simide bakın!\" dedi.",
   lambda: istanbul(t=5) + deniz(470, t=4) + vapur() + marti(900, 170, 150, a=-8) + kar("s-kutla", 470, 765, 620) + simit(470+.255*620, 765-.435*620, 1.25) + kar("h-cat", 850, 770, 420) + simit(850, 712, .85)),
 S("Whoosh! A big white seagull flew down, took the simit and flew away. \"Hey! That's mine!\" shouted Nutty.", "Vın! Kocaman beyaz bir martı aşağı süzüldü, simidi kaptı ve uçup gitti. \"Hey! O benim!\" diye bağırdı Nutty.",
   lambda: istanbul(t=5, kule=None) + deniz(470, t=6) + vapur() + marti(760, 230, 330, True, -10) + ses("WHOOSH!", 270, 130, 104, "#3b82f6", -8) + kar("s-saskin", 340, 765, 600) + kar("h-cat", 900, 775, 400) + simit(900, 718, .8)),
 S("When the ferry stopped, they ran after the seagull. They ran past the fishermen on the bridge.", "Vapur durunca martının peşinden koştular. Köprüdeki balıkçıların yanından koşarak geçtiler.",
   lambda: istanbul(t=8, kule=1010) + deniz(470, t=8) + "".join(yol(f"M{x} 560L{x-60} 250", s="#7c4a1e", sw=9) + yol(f"M{x-60} 250q-46 120-40 330", s="#fff", sw=3) for x in (600, 860, 1130)) + rect(0, 556, 1200, 250, "#94a3b8", 0, K, 5) + rect(-10, 530, 1220, 24, "#475569", 6) + "".join(rect(x, 550, 14, 70, "#475569", 2) for x in range(20, 1200, 90)) + rect(0, 616, 1200, 190, "#cbd5e1", 0, K, 4) + kar("h-penguin", 640, 640, 260) + kar("h-fox", 880, 640, 280) + kar("h-dog", 1120, 640, 270) + marti(330, 150, 150, True, -8) + kar("s-kizgin", 420, 780, 420, a=8) + kar("h-cat", 180, 785, 330, a=8) + "".join(yol(f"M{x} {y}h-60", s="#fff", sw=8) for x, y in ((62, 640), (56, 690), (66, 740)))),
 S("They climbed the hill to Galata Tower. \"It went up there!\" said Cat. There were a lot of stairs, and Nutty was very tired.", "Tepeyi tırmanıp Galata Kulesi'ne çıktılar. \"Yukarı gitti!\" dedi Kedi. Çok fazla merdiven vardı ve Nutty çok yoruldu.",
   lambda: gok() + bulut(170, 130) + bulut(1050, 180, .9) + evler(600, 11, -10, 420, 1.3) + evler(600, 12, 830, 1200, 1.3) + galata(620, 640, 1.0) + tas(620) + marti(780, 95, 120, True) + kar("h-cat", 870, 770, 430) + kar("s-uzgun", 340, 775, 480) + "".join(yol(f"M{x} {y}q-14 22 0 32q14-10 0-32z", "#7dd3fc", "#0284c7", 3) for x, y in ((222, 470), (462, 440), (200, 540)))),
 S("At the top, they saw a nest. The seagull was there with three hungry babies. She gave them small pieces of simit.", "En tepede bir yuva gördüler. Martı, üç aç yavrusuyla oradaydı. Onlara küçük simit parçaları verdi.",
   lambda: gok() + gunes(140, 120, 54) + bulut(420, 110) + evler(760, 13, -10, 1200, .8) + tas(690) + kar("h-marti", 860, 690, 500) + kar("h-chick", 560, 610, 210) + kar("h-chick", 690, 625, 210) + kar("h-chick", 1050, 615, 210) + simit(890, 560, .75, True) + yuva(810, 640, 1.65) + "".join(el(x, y, 13, 10, "#e09a48", K, 3) for x, y in ((560, 562), (690, 577), (1050, 567))) + kar("s-yukari", 210, 775, 420)),
 S("Nutty looked at the baby birds. He wasn't angry any more. \"They need it more than me,\" he said.", "Nutty yavru kuşlara baktı. Artık kızgın değildi. \"Onların benden daha çok ihtiyacı var,\" dedi.",
   lambda: gok() + gunes(1070, 110, 50) + bulut(300, 110) + evler(760, 14, -10, 1200, .8) + tas(690) + kar("h-chick", 770, 640, 250) + kar("h-chick", 920, 650, 250) + kar("h-chick", 1060, 640, 250) + yuva(910, 660, 1.35) + kar("s-ukala", 0, 0, 1) + kar("s-mutlu", 370, 755, 600) + "".join(yol("M0 14q-34-24-20-44t20 8q8-26 24-6t-24 42z", "#f472b6", "#be185d", 4, f'transform="translate({x} {y}) scale({o})"') for x, y, o in ((620, 300, 1.5), (720, 220, 1.1), (560, 190, .9)))),
 S("Cat gave Nutty half of her simit. They sat together and watched the sunset over the city.", "Kedi simidinin yarısını Nutty'ye verdi. Birlikte oturup şehrin üzerinde gün batımını izlediler.",
   lambda: istanbul(True, 3) + deniz(470, "#f9a8a8", "#a855a8", t=5) + tas(670) + kar("s-normal", 440, 775, 500) + simit(440, 692, .8, True) + kar("h-cat", 760, 778, 440) + g(simit(0, 0, .8, True), 760, 712, (-1, 1)) + marti(980, 200, 100) + marti(230, 160, 80)),
 S("The next day, something fell on Nutty's head. Plop! It was a fish! \"It's a thank-you present,\" said Cat. \"But I don't eat fish!\" said Nutty. \"I do!\" said Cat.", "Ertesi gün Nutty'nin kafasına bir şey düştü. Pat! Bir balıktı! \"Bu bir teşekkür hediyesi,\" dedi Kedi. \"Ama ben balık yemem!\" dedi Nutty. \"Ben yerim!\" dedi Kedi.",
   lambda: istanbul(t=9) + deniz(470, t=9) + tas(640) + marti(990, 170, 200) + kar("s-olu", 440, 765, 580) + balik(425, 765-.76*580, 1.15, -6) + ses("PLOP!", 220, 250, 100, "#3b82f6") + kar("h-cat", 810, 770, 500) + balon("I do!", 700, 330, 190, 100, 70, 100, 56)),
]

KITAPLAR = [
 dict(yol="palamudum-nerede", en="Where Is My Acorn?", tr="Palamudum Nerede?", seviye=0, kapak=1, renk=("#8b5cf6", "#5b21b6"), s=B1,
  ozet="Nutty palamudunu her yerde arıyor: kutuda, yatağın altında, ağacın arkasında... Peki palamut gerçekten kayıp mı?",
  ogren="Yer bildiren kelimeler (in, on, under, behind) ve \"Is it...?\" sorusu",
  kel=[("squirrel", "sincap"), ("acorn", "palamut"), ("box", "kutu"), ("bed", "yatak"), ("tree", "ağaç"), ("chair", "sandalye"), ("under", "altında"), ("behind", "arkasında")],
  soru=[Q("What is Nutty?", "a squirrel", "a cat", "a mouse"), Q("Who is in the box?", "a cat", "a frog", "a cow"), Q("Where is the mouse?", "under the bed", "on the chair", "behind the tree"), Q("Where is the acorn?", "in Nutty's hand", "in the box", "on the bed")],
  konus="Kitabı okurken her sayfada çocuğunuza sorun: \"Where is the acorn?\" Dikkatli çocuk palamudu ilk sayfada bulur. Bulursa sakın söylemeyin, Nutty kendisi bulsun!"),
 dict(yol="sst-ayi-uyuyor", en="Shh! Bear Is Sleeping", tr="Şşt! Ayı Uyuyor", seviye=0, kapak=7, renk=("#4338ca", "#1e1b4b"), s=B2,
  ozet="Ayı uyuyor, herkes sessiz olmalı! Nutty gelen her hayvanı susturuyor. Ama en çok gürültüyü kim yapıyor?",
  ogren="Hayvan adları, hayvan sesleri ve \"Here comes...\" kalıbı",
  kel=[("bear", "ayı"), ("duck", "ördek"), ("frog", "kurbağa"), ("cow", "inek"), ("rooster", "horoz"), ("ladybug", "uğur böceği"), ("quiet", "sessiz"), ("loud", "gürültülü")],
  soru=[Q("Who is sleeping?", "Bear", "Duck", "Nutty"), Q("Who says \"Moo\"?", "Cow", "Frog", "Rooster"), Q("Is Ladybug loud?", "No, she is quiet.", "Yes, very loud."), Q("Who wakes Bear up?", "Nutty", "Duck", "Ladybug")],
  konus="Her hayvanın sesini çocuğunuzla birlikte çıkarın, sonra parmağınızı dudağınıza götürüp \"Shh!\" deyin. Uyku öncesi için birebir."),
 dict(yol="nuttynin-kar-gunu", en="Nutty's Snow Day", tr="Nutty'nin Kar Günü", seviye=1, kapak=7, renk=("#38bdf8", "#1d4ed8"), s=B3,
  ozet="Kar yağıyor! Nutty kardan adam yapacak ama önce giyinmesi lazım. Bere, atkı, bot, eldiven... Yetişebilecek mi?",
  ogren="Kış giysileri, hava durumu ve \"puts on / takes off\"",
  kel=[("snowman", "kardan adam"), ("hat", "bere, şapka"), ("scarf", "atkı"), ("boots", "bot"), ("gloves", "eldiven"), ("fridge", "buzdolabı"), ("sunny", "güneşli"), ("ready", "hazır")],
  soru=[Q("What does Nutty want to make?", "a snowman", "a cake", "a bed"), Q("What colour are his boots?", "green", "red", "blue"), Q("Where are the gloves?", "in the fridge", "under the bed", "in the wardrobe"), Q("Why is there no snow?", "Because it is sunny.", "Because it is raining.", "Because it is night.")],
  konus="Okuduktan sonra çocuğunuz giyinirken İngilizce söyleyin: \"Put on your hat. Put on your boots. Are you ready?\" Cevap hazır: \"No, not yet!\""),
 dict(yol="kaplumbaganin-otobusu", en="Turtle's Bus", tr="Kaplumbağanın Otobüsü", seviye=1, kapak=4, renk=("#fbbf24", "#ea580c"), s=B4,
  ozet="Okul servisinin yeni şoförü bir kaplumbağa! Bisiklet geçiyor, salyangoz geçiyor... Nutty okula yetişebilecek mi?",
  ogren="Saatler (o'clock, half past), günler ve ulaşım",
  kel=[("driver", "şoför"), ("bus", "otobüs"), ("slow", "yavaş"), ("faster", "daha hızlı"), ("late", "geç"), ("snail", "salyangoz"), ("closed", "kapalı"), ("Saturday", "cumartesi")],
  soru=[Q("What time does Nutty get up?", "at seven o'clock", "at nine o'clock", "at ten o'clock"), Q("Who is the new driver?", "Turtle", "Rabbit", "Snail"), Q("Who goes past on a bike?", "Rabbit", "Turtle", "Snail"), Q("Why is the school closed?", "Because it is Saturday.", "Because it is snowing.", "Because they are early.")],
  konus="Her sayfadaki saati birlikte okuyun: \"What time is it?\" Sonra kendi gününüzü anlatın: \"I get up at seven o'clock.\""),
 dict(yol="gece-yarisi-hirsizi", en="The Midnight Thief", tr="Gece Yarısı Hırsızı", seviye=2, kapak=7, renk=("#6366f1", "#312e81"), s=B5,
  ozet="Kurabiyeler her gece yok oluyor! Dedektif Nutty şüphelileri sorguluyor, yere un serpiyor. Ayak izleri kime gidiyor?",
  ogren="Geçmiş zaman (was, were, asked, went) ve gizem kelimeleri",
  kel=[("thief", "hırsız"), ("empty", "boş"), ("crumbs", "kırıntılar"), ("footprint", "ayak izi"), ("midnight", "gece yarısı"), ("strange", "tuhaf"), ("noise", "ses, gürültü"), ("follow", "takip etmek")],
  soru=[Q("What was in the jar before Monday?", "cookies", "milk", "flour"), Q("Where was Cat that night?", "on the sofa", "at a party", "in the kitchen"), Q("Why did Nutty put flour on the floor?", "to see footprints", "to make a cake", "to clean the kitchen"), Q("Who was the thief?", "Nutty", "Mouse", "Cat")],
  konus="6. sayfadan sonra durun ve sorun: \"Who is the thief?\" Tahminini gerekçesiyle söylemesini isteyin. Geçmiş zamanı farkına varmadan çalışmış olur."),
 dict(yol="marti-simidimi-caldi", en="A Seagull Stole My Simit!", tr="Martı Simidimi Çaldı!", seviye=2, kapak=4, renk=("#0ea5e9", "#be185d"), s=B6,
  ozet="İstanbul'da güneşli bir gün, sıcacık bir simit... ve aç bir martı! Nutty ile Kedi Galata'ya kadar martının peşinde.",
  ogren="Düzensiz geçmiş zaman (took, flew, gave, saw) ve şehir kelimeleri",
  kel=[("seagull", "martı"), ("ferry", "vapur"), ("bridge", "köprü"), ("tower", "kule"), ("stairs", "merdiven"), ("nest", "yuva"), ("half", "yarım"), ("sunset", "gün batımı")],
  soru=[Q("What did the seagull take?", "Nutty's simit", "Cat's fish", "Nutty's hat"), Q("Where was the nest?", "at the top of the tower", "on the ferry", "under the bridge"), Q("Why did the seagull need the simit?", "for her hungry babies", "for a party", "for Cat"), Q("What fell on Nutty's head?", "a fish", "a simit", "an egg")],
  konus="Kitap bitince çocuğunuza sorun: \"Was the seagull bad?\" Paylaşmak üzerine İngilizce iki cümle bile çok değerli."),
]
SEVIYE = [("Okul öncesi", "4-6 yaş", "Her sayfada kısa, tekrar eden cümleler. Okuma bilmeyen çocuk dinleyerek takip eder."),
          ("2-4. sınıf", "7-10 yaş", "Sayfa başına 2-3 kolay cümle. Yeni okumaya geçenler için."),
          ("5-6. sınıf", "10-12 yaş", "Geçmiş zamanla yazılmış, sürprizli kısa hikâyeler.")]
