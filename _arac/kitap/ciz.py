"""Sahneleri çizer: py _arac/kitap/ciz.py <karakter klasörü> <geçici klasör> [no ...]  -> kitaplar/<yol>/N.webp (1200x800)"""
import os, subprocess, sys, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cizim, kitaplar
KOK = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
cizim.KAR = "file:///" + os.path.abspath(sys.argv[1]).replace("\\", "/"); IS = os.path.abspath(sys.argv[2])
FF = glob.glob(r"C:\Users\asus\Araclar\ffmpeg_acik\*\bin\ffmpeg.exe")[0]
CH = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
os.makedirs(IS, exist_ok=True)
FONT = 'file:///' + os.path.dirname(os.path.abspath(__file__)).replace('\\', '/') + '/Baloo2.ttf'   # OFL lisanslı
for no in [int(x) for x in sys.argv[3:]] or range(1, 7):
    k = kitaplar.KITAPLAR[no-1]; n = len(k["s"]); d = os.path.join(KOK, "kitaplar", k["yol"]); os.makedirs(d, exist_ok=True)
    h = '<meta charset="utf-8"><style>@font-face{font-family:Baloo2;font-weight:400 900;src:url("' + FONT + '")}body{margin:0}svg{display:block}</style>' + \
        "".join(f'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="800" viewBox="0 0 1200 800">{s["ciz"]()}</svg>' for s in k["s"]).replace('font-family="Baloo"', 'font-family="Baloo2"')
    f = os.path.join(IS, f"k{no}.html"); open(f, "w", encoding="utf-8").write(h); png = f[:-4] + "png"
    subprocess.run([CH, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files", f"--user-data-dir={IS}\\cr{no}", "--virtual-time-budget=9000", f"--window-size=1200,{800*n}", f"--screenshot={png}", "file:///" + f.replace("\\", "/")], capture_output=True, timeout=100)
    subprocess.run([FF, "-v", "error", "-y", "-i", png, "-vf", f"untile=1x{n}", "-c:v", "libwebp", "-quality", "86", "-start_number", "1", "-f", "image2", os.path.join(d, "%d.webp")], check=True)
    subprocess.run([FF, "-v", "error", "-y", "-i", png, "-vf", f"untile=1x{n},scale=780:-1,tile=2x{(n+1)//2}:padding=8", "-frames:v", "1", os.path.join(IS, f"onizle{no}.png")], check=True)
    print(no, k["yol"], n, sum(os.path.getsize(os.path.join(d, f"{i}.webp")) for i in range(1, n+1))//1024, "KB", flush=True)
