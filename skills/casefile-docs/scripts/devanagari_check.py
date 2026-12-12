"""Hindi (Devanagari) on-screen text helper.
python3 devanagari_check.py check   -> prints DEVANAGARI_OK (font found + complex shaping works) or LATIN_ONLY (+ why)
In an engine:  import devanagari_check; f = devanagari_check.font(60); draw.text(xy, "रूपकुंड", font=f, fill=...)
Without libraqm, Pillow draws Devanagari matras in the wrong place - so we only allow Hindi text when RAQM is available.
"""
import glob, os, sys
from PIL import ImageFont, features

CANDIDATES = [
    "/usr/share/fonts/truetype/noto/NotoSansDevanagari-Bold.ttf",
    "/usr/share/fonts/truetype/noto/NotoSansDevanagari-Regular.ttf",
    "/usr/share/fonts/opentype/noto/NotoSansDevanagari-Bold.otf",
    "/usr/share/fonts/truetype/lohit-devanagari/Lohit-Devanagari.ttf",
    "/usr/share/fonts/truetype/fonts-deva-extra/kalimati.ttf",
    "/usr/share/fonts/truetype/Gargi/Gargi.ttf",
    "C:/Windows/Fonts/Nirmala.ttf", "C:/Windows/Fonts/NirmalaB.ttf",
]


def find_font():
    for p in CANDIDATES:
        if os.path.exists(p):
            return p
    for p in glob.glob("/usr/share/fonts/**/*", recursive=True):
        n = os.path.basename(p).lower()
        if n.endswith((".ttf", ".otf")) and ("devanagari" in n or "lohit" in n or "mukta" in n or "hind" in n):
            return p
    return None


def raqm_ok():
    try:
        return bool(features.check("raqm"))
    except Exception:
        return False


def font(size):
    p = find_font()
    if not p:
        raise RuntimeError("no Devanagari font - keep on-screen text in English")
    kw = {"layout_engine": ImageFont.Layout.RAQM} if raqm_ok() else {}
    return ImageFont.truetype(p, int(size), **kw)


if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "check":
    p, r = find_font(), raqm_ok()
    if p and r:
        print("DEVANAGARI_OK", p)
    else:
        print("LATIN_ONLY", "font=" + str(p), "raqm=" + str(r), "-> keep on-screen text in English capitals")
