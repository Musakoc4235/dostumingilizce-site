"""1-100 İngilizce sayı sesleri (River, uygulamadaki sesle aynı) -> yazilar/ses/sayi/N.mp3
Çalıştır: py _arac/sayi_sesleri.py [no no ...]   (anahtar: ELEVENLABS_API_KEY ortam değişkeni)
Var olan dosya atlanır; her kayıt Scribe ile dinletilip doğrulanır."""
import json, os, re, sys, time, urllib.request, urllib.error, uuid
from concurrent.futures import ThreadPoolExecutor

KOK = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "yazilar", "ses", "sayi")
SES = "SAz9YHcvj6GT2YYXdXww"
B = ("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen "
     "fifteen sixteen seventeen eighteen nineteen").split()
O = "x x twenty thirty forty fifty sixty seventy eighty ninety".split()


def ad(n):
    if n == 100: return "one hundred"
    if n < 20: return B[n]
    return O[n // 10] + ("-" + B[n % 10] if n % 10 else "")


def istek(url, veri, tur):
    for d in range(5):
        try:
            r = urllib.request.Request(url, data=veri, headers={
                "xi-api-key": os.environ["ELEVENLABS_API_KEY"], "Content-Type": tur})
            with urllib.request.urlopen(r, timeout=60) as c:
                return c.read()
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503) and d < 4:
                time.sleep(2 + 3 * d); continue
            raise RuntimeError(f"{e.code} {e.read()[:150]!r}")


def dinle(ses):
    s = uuid.uuid4().hex
    p = b"".join(f'--{s}\r\nContent-Disposition: form-data; name="{a}"\r\n\r\n{d}\r\n'.encode()
                 for a, d in (("model_id", "scribe_v1"), ("language_code", "en"), ("tag_audio_events", "false")))
    p += f'--{s}\r\nContent-Disposition: form-data; name="file"; filename="a.mp3"\r\nContent-Type: audio/mpeg\r\n\r\n'.encode()
    p += ses + f"\r\n--{s}--\r\n".encode()
    return json.loads(istek("https://api.elevenlabs.io/v1/speech-to-text", p,
                            f"multipart/form-data; boundary={s}")).get("text", "")


def ayni(n, duyulan):
    d = re.sub(r"[^a-z0-9 ]", "", duyulan.lower().replace("-", " ")).strip()
    return d in (str(n), ad(n).replace("-", " "), "a hundred" if n == 100 else "")


def yap(n):
    yol = os.path.join(KOK, f"{n}.mp3")
    if os.path.exists(yol): return n, "var"
    duy = ""
    for metin in (ad(n).capitalize() + ".", ad(n), ad(n).capitalize() + "!"):
        g = {"text": metin, "model_id": "eleven_multilingual_v2",
             "voice_settings": {"stability": 0.7, "similarity_boost": 0.8, "style": 0.0, "speed": 0.95}}
        ses = istek(f"https://api.elevenlabs.io/v1/text-to-speech/{SES}?output_format=mp3_44100_64",
                    json.dumps(g).encode(), "application/json")
        duy = dinle(ses)
        if ayni(n, duy):
            with open(yol, "wb") as f: f.write(ses)
            return n, "tamam"
    return n, "HATA duyulan: " + duy


if __name__ == "__main__":
    os.makedirs(KOK, exist_ok=True)
    nolar = [int(x) for x in sys.argv[1:]] or range(1, 101)
    with ThreadPoolExecutor(4) as h:
        s = list(h.map(yap, nolar))
    print("tamam", sum(x[1] in ("tamam", "var") for x in s), [x for x in s if x[1].startswith("HATA")])
