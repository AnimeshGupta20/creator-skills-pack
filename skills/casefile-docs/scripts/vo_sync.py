"""Sentence start times from a script + ffmpeg silence detection (fallback when faster-whisper is unavailable).
Works for HINDI (Devanagari, sentences end with । ? !) and English.
Usage: python3 vo_sync.py vo.mp3 script.txt  -> prints JSON list of sentence start times + the silences.
"""
import re, subprocess, json, sys

vo, script = sys.argv[1], sys.argv[2]
text = open(script, encoding="utf-8").read()
S = [s.strip() for s in re.split(r"(?<=[।?!.])\s+|\n+", text) if s.strip()]

D = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", vo],
                         capture_output=True, text=True).stdout.strip())
o = subprocess.run(["ffmpeg", "-i", vo, "-af", "silencedetect=n=-35dB:d=0.2", "-f", "null", "-"],
                   capture_output=True, text=True).stderr
st = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", o)]
en = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", o)]
sil = list(zip(st, en))
speech, t = [], 0.0
for a, b in sil:
    speech.append((t, a)); t = b
speech.append((t, D))
tot = sum(b - a for a, b in speech)

DEV_V = r"[अ-औा-ौॠ-ॣ]"   # Devanagari vowels + vowel signs


def syl(w):
    n_dev = len(re.findall(r"[ऀ-ॿ]", w))
    if n_dev:  # Devanagari: every consonant carries a vowel unless killed by virama
        cons = len(re.findall(r"[क-हक़-य़]", w))
        vir = len(re.findall("्", w))
        ind_v = len(re.findall(r"[अ-औ]", w))
        return max(1, cons - vir + ind_v)
    n = max(1, len(re.findall(r"[aeiouy]+", w.lower())))
    return n + (3 if re.search(r"\d", w) else 0)


Wt = [sum(syl(w) for w in s.split()) for s in S]
T = sum(Wt)


def m(frac):
    x = frac * tot
    for a, b in speech:
        if x <= b - a:
            return a + x
        x -= b - a
    return D


c, starts = 0, []
for w in Wt:
    t = m(c / T)
    near = min(en + [0.0], key=lambda e: abs(e - t))
    starts.append(round(near if abs(near - t) < 1.2 else t, 2))
    c += w
print(json.dumps([{"start": s, "text": x} for s, x in zip(starts, S)], ensure_ascii=False, indent=1))
print(json.dumps({"duration": D, "silences": sil}))
