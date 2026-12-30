"""Kapak (900x1200 webp), paylaşım görseli (1200x630 jpg) ve A4 yatay PDF: py _arac/kitap/kapak_pdf.py <geçici> [no ...]
Önce ciz.py çalışmış olmalı."""
import glob, html, os, random, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kitaplar
BU = os.path.dirname(os.path.abspath(__file__)); KOK = os.path.dirname(os.path.dirname(BU)); IS = os.path.abspath(sys.argv[1]); os.makedirs(IS, exist_ok=True)
FF = glob.glob(r"C:\Users\asus\Araclar\ffmpeg_acik\*\bin\ffmpeg.exe")[0]; CH = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
u = lambda p: "file:///" + os.path.abspath(p).replace("\\", "/"); e = html.escape
FONT = f'<meta charset="utf-8"><style>@font-face{{font-family:B;font-weight:400 900;src:url("{u(os.path.join(BU, "Baloo2.ttf"))}")}}*{{box-sizing:border-box;margin:0;padding:0}}body{{font-family:B;-webkit-print-color-adjust:exact}}'
def chrome(no, *a): subprocess.run([CH, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files", f"--user-data-dir={IS}\\cp{no}", "--virtual-time-budget=6000", *a], capture_output=True, timeout=90)
for no in [int(x) for x in sys.argv[2:]] or range(1, 7):
    k = kitaplar.KITAPLAR[no-1]; d = os.path.join(KOK, "kitaplar", k["yol"]); a, b = k["renk"]; sv = kitaplar.SEVIYE[k["seviye"]]; n = len(k["s"]); ikon = u(os.path.join(KOK, "img", "ikon.png"))
    J = []
    for i in range(1, n+1):
        J.append(os.path.join(IS, f"p{no}-{i}.jpg")); subprocess.run([FF, "-v", "error", "-y", "-i", os.path.join(d, f"{i}.webp"), "-q:v", "3", J[-1]], check=True)
    res = u(J[k["kapak"]-1]); boy = 118 if len(k["en"]) < 20 else 104
    ort = f'''.k{{position:relative;width:900px;height:1200px;overflow:hidden;background:radial-gradient(circle at 50% 22%,{a},{b});color:#fff;text-align:center}}
.k .us{{height:392px;display:flex;align-items:center;justify-content:center;padding:26px 60px 0}}.k h1{{font-size:{boy}px;line-height:.98;font-weight:800;text-shadow:0 7px 0 rgba(0,0,0,.28);letter-spacing:-1px}}
.k .r{{width:900px;height:600px;background:url("{res}") center/cover;border-top:12px solid #fff;border-bottom:12px solid #fff}}.k .al{{height:208px;display:flex;flex-direction:column;justify-content:center;align-items:center}}
.k h2{{font-size:46px;line-height:1.1;font-weight:700;color:#fde68a}}.k .m{{display:flex;align-items:center;gap:12px;font-size:28px;font-weight:600;margin-top:12px}}.k .m img{{width:44px;border-radius:11px}}
.k .rz{{position:absolute;right:34px;top:356px;background:#fde047;color:#3b1a00;font-weight:800;font-size:32px;border-radius:99px;padding:6px 28px;transform:rotate(4deg);box-shadow:0 6px 0 rgba(0,0,0,.25)}}'''
    kap = f'<div class="k"><div class="us"><h1>{e(k["en"])}</h1></div><div class="r"></div><div class="al"><h2>{e(k["tr"])}</h2><div class="m"><img src="{ikon}">Dostum İngilizce</div></div><div class="rz">{sv[0]}</div></div>'
    f = os.path.join(IS, f"kapak{no}.html"); open(f, "w", encoding="utf-8").write(FONT + ort + f'''.p{{position:relative;width:1200px;height:630px;background:linear-gradient(140deg,{a},{b});color:#fff;overflow:hidden}}.p .kk{{position:absolute;left:60px;top:45px;width:405px;height:540px;border-radius:16px;overflow:hidden;box-shadow:0 20px 50px rgba(0,0,0,.45)}}.p .kk .k{{transform:scale(.45);transform-origin:0 0}}.p .y{{position:absolute;left:520px;right:50px;top:0;height:630px;display:flex;flex-direction:column;justify-content:center;gap:16px}}.p b{{font-size:66px;line-height:1.04}}.p i{{font-style:normal;font-size:36px;font-weight:600;line-height:1.25;color:#fde68a}}</style>{kap}<div class="p"><div class="kk">{kap}</div><div class="y"><b>{e(k["en"])}</b><i>Resimli ve sesli İngilizce hikâye kitabı · Ücretsiz</i><i style="color:#fff;font-size:31px">dostumingilizce.com</i></div></div>''')
    png = f[:-4] + "png"; chrome(no, "--window-size=1200,1830", f"--screenshot={png}", u(f))
    subprocess.run([FF, "-v", "error", "-y", "-i", png, "-filter_complex", "[0]split[a][b];[a]crop=900:1200:0:0[k];[b]crop=1200:630:0:1200[p]", "-map", "[k]", "-c:v", "libwebp", "-quality", "86", os.path.join(d, "kapak.webp"), "-map", "[p]", "-frames:v", "1", "-q:v", "3", os.path.join(d, "paylas.jpg")], check=True)
    r = random.Random(no); harf = "ABC"; sor = cev = ""
    for i, s in enumerate(k["soru"]):
        o = [s["d"]] + s["y"]; r.shuffle(o); cev += f"{i+1}{harf[o.index(s['d'])]}  "
        sor += f'<div class="so"><b>{i+1}. {e(s["s"])}</b><div>' + "".join(f"<span>◯ {harf[j]}) {e(x)}</span>" for j, x in enumerate(o)) + "</div></div>"
    boyut = (12.5, 9.4, 7.7)[k["seviye"]]
    say = "".join(f'<section class="s"><img src="{u(J[i])}"><div class="m2"><p style="font-size:{boyut if len(s["en"]) < 150 else boyut-1.1}mm">{e(s["en"])}</p></div><em>{i+1}</em></section>' for i, s in enumerate(k["s"]))
    pdf = f'''{FONT}@page{{size:297mm 210mm;margin:0}}section{{position:relative;width:297mm;height:209.8mm;overflow:hidden;break-after:page;background:#fffdf6}}section:last-child{{break-after:auto}}
.kp{{background:linear-gradient(140deg,{a},{b});color:#fff}}.kp .rr{{position:absolute;left:14mm;top:32mm;width:158mm;border:2.4mm solid #fff;border-radius:6mm;overflow:hidden}}.kp .rr img{{display:block;width:100%}}.kp .yy{{position:absolute;left:184mm;right:12mm;top:0;height:100%;display:flex;flex-direction:column;justify-content:center;gap:5mm}}.kp h1{{font-size:19mm;line-height:1}}.kp h2{{font-size:9mm;line-height:1.15;color:#fde68a}}.kp div p{{font-size:5.4mm}}
.s img{{position:absolute;left:31.5mm;top:0;width:234mm;height:156mm;border-radius:0 0 7mm 7mm}}.s .m2{{position:absolute;left:18mm;right:18mm;top:157mm;height:46mm;display:flex;align-items:center;justify-content:center;text-align:center}}.s .m2 p{{font-weight:700;line-height:1.22;color:#1f1633}}.s em{{position:absolute;right:9mm;bottom:6mm;font-style:normal;font-weight:800;font-size:5mm;color:#7c3aed}}
.z{{padding:13mm 17mm;display:flex;gap:14mm}}.z h3{{font-size:9mm;color:#6d28d9;line-height:1.1;margin-bottom:4mm}}.z .sol{{width:86mm}}.z .sag{{flex:1}}.z table{{border-collapse:collapse;width:100%;font-size:6mm}}.z td{{border-bottom:.4mm solid #e7e2f3;padding:2.1mm 0}}.z td:first-child{{font-weight:800}}.so{{margin-bottom:6mm;font-size:5.9mm}}.so b{{font-weight:800}}.so div{{display:flex;flex-direction:column;font-size:5.4mm;line-height:1.45}}.al2{{position:absolute;left:17mm;right:17mm;bottom:9mm;display:flex;justify-content:space-between;font-size:4.2mm;color:#5d5672}}</style>
<section class="kp"><div class="rr"><img src="{res}"></div><div class="yy"><h1>{e(k["en"])}</h1><h2>{e(k["tr"])}</h2><p>{sv[0]} · {sv[1]}</p><p>dostumingilizce.com/kitaplar</p></div></section>{say}
<section class="z"><div class="sol"><h3>Words / Kelimeler</h3><table>{"".join(f"<tr><td>{e(x)}</td><td>{e(y)}</td></tr>" for x, y in k["kel"])}</table></div><div class="sag"><h3>Questions / Sorular</h3>{sor}</div><div class="al2"><span>Sesli hâli: dostumingilizce.com/kitaplar/{k["yol"]}</span><span>Answers: {cev}</span></div></section>'''
    f = os.path.join(IS, f"pdf{no}.html"); open(f, "w", encoding="utf-8").write(f'<title>{e(k["en"])} - {e(k["tr"])}</title>' + pdf)
    p = os.path.join(d, k["yol"] + ".pdf"); chrome(no, "--no-pdf-header-footer", f"--print-to-pdf={p}", u(f))
    print(no, "pdf", os.path.getsize(p)//1024, "KB, sayfa", open(p, "rb").read().count(b"/Type /Page\n"), "kapak", os.path.getsize(os.path.join(d, "kapak.webp"))//1024, flush=True)
