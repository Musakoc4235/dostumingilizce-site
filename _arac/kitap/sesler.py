"""Kitap sesleri (River, eleven_v3 + kelime zamanları): py _arac/kitap/sesler.py <geçici> [no ...]
-> kitaplar/<yol>/N.mp3, k-N.mp3 (kelimeler), zaman.json. Var olan metin yeniden üretilmez. Anahtar: ELEVENLABS_API_KEY"""
import base64, difflib, glob, hashlib, json, os, re, subprocess, sys, time, urllib.request, urllib.error, uuid
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kitaplar
KOK = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); IS = os.path.join(os.path.abspath(sys.argv[1]), "tts"); os.makedirs(IS, exist_ok=True)
FF = glob.glob(r"C:\Users\asus\Araclar\ffmpeg_acik\*\bin\ffmpeg.exe")[0]; SES = "SAz9YHcvj6GT2YYXdXww"; TEMPO = (.88, .94, .98)
def istek(url, veri, tur):
    for n in range(6):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(url, data=veri, headers={"xi-api-key": os.environ["ELEVENLABS_API_KEY"], "Content-Type": tur}), timeout=90))
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503) and n < 5: time.sleep(4*(n+1)); continue
            raise RuntimeError(f"{e.code} {e.read()[:200]}")
        except (urllib.error.URLError, TimeoutError, ConnectionError):
            if n == 5: raise
            time.sleep(4*(n+1))
def dinle(b):
    s = uuid.uuid4().hex; al = lambda k, d: f'--{s}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{d}\r\n'.encode()
    return istek("https://api.elevenlabs.io/v1/speech-to-text", al("model_id", "scribe_v1") + al("language_code", "eng") + al("tag_audio_events", "false") + f'--{s}\r\nContent-Disposition: form-data; name="file"; filename="a.mp3"\r\nContent-Type: audio/mpeg\r\n\r\n'.encode() + b + f"\r\n--{s}--\r\n".encode(), f"multipart/form-data; boundary={s}")["text"]
sade = lambda t: re.sub(r"[^a-z0-9]", "", t.lower())
def uret(metin):
    h = os.path.join(IS, hashlib.sha1(metin.encode()).hexdigest()[:14])
    if not os.path.exists(h + ".json"):
        en = None
        for n in range(4):
            c = istek(f"https://api.elevenlabs.io/v1/text-to-speech/{SES}/with-timestamps?output_format=mp3_44100_128", json.dumps({"text": metin, "model_id": "eleven_v3", "language_code": "en", "voice_settings": {"stability": .5}}).encode(), "application/json")
            b = base64.b64decode(c["audio_base64"]); duy = dinle(b); p = difflib.SequenceMatcher(None, sade(metin), sade(duy)).ratio()
            if en is None or p > en[0]: en = (p, b, duy, c["alignment"])
            if p > .95: break
        open(h + ".mp3", "wb").write(en[1]); json.dump(dict(p=en[0], duy=en[2], al=en[3], metin=metin), open(h + ".json", "w", encoding="utf-8"), ensure_ascii=False)
    return h, json.load(open(h + ".json", encoding="utf-8"))
def yap(a):
    metin, cikti, tempo = a; h, j = uret(metin); al = j["al"]; kel, k, bas = [], "", 0; son = 0
    for c, x, y in zip(al["characters"], al["character_start_times_seconds"], al["character_end_times_seconds"]):
        if c.isspace():
            if k: kel.append([bas, son]); k = ""
        else:
            if not k: bas = x
            k += c; son = y
    if k: kel.append([bas, son])
    b0 = max(0, kel[0][0] - .06); b1 = kel[-1][1] + .25
    subprocess.run([FF, "-v", "error", "-y", "-ss", f"{b0:.3f}", "-to", f"{b1:.3f}", "-i", h + ".mp3", "-af", f"atempo={tempo},loudnorm=I=-17:TP=-2:LRA=9,aresample=44100", "-ac", "1", "-b:a", "64k", cikti], check=True)
    assert len(kel) == len(metin.split()), (metin, len(kel))
    return cikti, [[round((x-b0)/tempo, 2), round((y-b0)/tempo, 2)] for x, y in kel], j["p"], metin, j["duy"]
for no in [int(x) for x in sys.argv[2:]] or range(1, 7):
    k = kitaplar.KITAPLAR[no-1]; d = os.path.join(KOK, "kitaplar", k["yol"]); os.makedirs(d, exist_ok=True); t = TEMPO[k["seviye"]]
    isler = [(s["en"], os.path.join(d, f"{i+1}.mp3"), t) for i, s in enumerate(k["s"])] + [(k["en"], os.path.join(d, "ad.mp3"), t)] + [({"ferry": "A ferry."}.get(e, e[0].upper() + e[1:] + "."), os.path.join(d, f"k-{i+1}.mp3"), .92) for i, (e, _) in enumerate(k["kel"])]
    with ThreadPoolExecutor(4) as h: r = list(h.map(yap, isler))
    json.dump([x[1] for x in r[:len(k["s"])]], open(os.path.join(d, "zaman.json"), "w"))
    print(no, len(r), "ort %.3f" % (sum(x[2] for x in r)/len(r)), *[f"\n   {x[2]:.2f} [{x[3]}] duyulan: {x[4]}" for x in r if x[2] < .95], flush=True)
