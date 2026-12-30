"""Türkçe okuma (Batu, skeçlerdeki sincap sesi): py _arac/kitap/sesler_tr.py <geçici> [no ...] -> kitaplar/<yol>/tr-N.mp3, zaman-tr.json"""
import base64, difflib, hashlib, json, os, re, subprocess, sys
A = [int(x) for x in sys.argv[2:]] or list(range(1, 7)); sys.argv = sys.argv[:2]
BU = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, BU)
exec(compile(open(os.path.join(BU, "sesler.py"), encoding="utf-8").read().split("\nfor no in [int")[0].replace('"eng"', '"tur"').replace("__file__", "BU + '/sesler.py'"), "sesler", "exec"))
SES = "DMdobxyLFDGdvukf5Z6e"; INCE, HIZ = 1.19, 1.0
SAYI = {"7": "yedi", "8": "sekiz", "9": "dokuz", "10": "on", "7.30": "yedi buçuk", "07.30": "yedi buçuk", "7:30": "yedi buçuk", "07:30": "yedi buçuk"}
def sade(t):
    t = re.sub(r"[\[(].*?[\])]", "", t); t = re.sub(r"\b\d+(?:[.:]\d\d)?\b", lambda m: SAYI.get(m[0], m[0]), t).replace("I", "ı").replace("İ", "i").lower()
    return re.sub(r"[^a-zçğıöşü]", "", re.sub(r"n[au]t+[iy]", "nati", t))
def uret(metin):
    soz = metin.replace("Nutty", "Nati"); h = os.path.join(IS, "tr" + hashlib.sha1(soz.encode()).hexdigest()[:14])
    if not os.path.exists(h + ".json"):
        en = None
        for n in range(4):
            c = istek(f"https://api.elevenlabs.io/v1/text-to-speech/{SES}/with-timestamps?output_format=mp3_44100_128", json.dumps({"text": soz, "model_id": "eleven_v3", "language_code": "tr", "voice_settings": {"stability": .5}}).encode(), "application/json")
            b = base64.b64decode(c["audio_base64"]); duy = dinle(b); p = difflib.SequenceMatcher(None, sade(soz), sade(duy)).ratio()
            if en is None or p > en[0]: en = (p, b, duy, c["alignment"])
            if p > .96: break
        open(h + ".mp3", "wb").write(en[1]); json.dump(dict(p=en[0], duy=en[2], al=en[3], metin=soz), open(h + ".json", "w", encoding="utf-8"), ensure_ascii=False)
    return h, json.load(open(h + ".json", encoding="utf-8"))
def yap(a):
    metin, cikti = a; h, j = uret(metin); al = j["al"]; kel, k, bas, son = [], "", 0, 0
    for c, x, y in zip(al["characters"], al["character_start_times_seconds"], al["character_end_times_seconds"]):
        if c.isspace():
            if k: kel.append([bas, son]); k = ""
        else:
            if not k: bas = x
            k += c; son = y
    if k: kel.append([bas, son])
    assert len(kel) == len(metin.split()), metin
    b0 = max(0, kel[0][0] - .06); b1 = kel[-1][1] + .25
    subprocess.run([FF, "-v", "error", "-y", "-ss", f"{b0:.3f}", "-to", f"{b1:.3f}", "-i", h + ".mp3", "-af", f"aresample=44100,asetrate={int(44100*INCE)},aresample=44100,atempo={HIZ/INCE:.5f},loudnorm=I=-17:TP=-2:LRA=9,aresample=44100", "-ac", "1", "-b:a", "64k", cikti], check=True)
    return [[round((x-b0)/HIZ, 2), round((y-b0)/HIZ, 2)] for x, y in kel], j["p"], metin, j["duy"]
for no in A:
    k = kitaplar.KITAPLAR[no-1]; d = os.path.join(KOK, "kitaplar", k["yol"])
    with ThreadPoolExecutor(3) as h: r = list(h.map(yap, [(s["tr"], os.path.join(d, f"tr-{i+1}.mp3")) for i, s in enumerate(k["s"])]))
    json.dump([x[0] for x in r], open(os.path.join(d, "zaman-tr.json"), "w"))
    print(no, len(r), "ort %.3f" % (sum(x[1] for x in r)/len(r)), *[f"\n   {x[1]:.2f} [{x[2]}] duyulan: {x[3]}" for x in r if x[1] < .97], flush=True)
