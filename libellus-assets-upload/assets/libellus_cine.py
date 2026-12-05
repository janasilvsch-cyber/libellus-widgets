#!/usr/bin/env python3
"""
libellus_cine.py — the Libellus cinematic renderer (v1, 2026-12-05).

Turns public-domain stills (paintings, engravings, 1909 tarot) and screen recordings into
vertical 1080x1920 TikToks with a consistent film look:
  slow sub-pixel camera moves (push / pull / pan), warm candle grade or "gilt" inverted-engraving
  grade, vignette, film grain, candle flicker, soft glow, cross-dissolves or beat cuts,
  Cormorant Garamond typography with fades, a quiet LIBELLUS label, and a loopable ending.

Usage:   python3 libellus_cine.py spec.json out.mp4
Needs:   python3 + numpy + Pillow, ffmpeg on PATH. Fonts and images from the asset pack
         (https://raw.githubusercontent.com/janasilvsch-cyber/libellus-widgets/main/assets/...).

SPEC (JSON):
{
  "fps": 30,
  "grade": "candle" | "gilt" | "parchment" | "none",   # default for all shots
  "grain": 0.06, "vignette": 0.55, "flicker": 0.03, "glow": [x,y] | null,
  "shots": [
    {"src": "assets/img/W01.jpg", "dur": 2.5,
     "move": "push" | "pull" | "pan_l" | "pan_r" | "pan_u" | "pan_d" | "still",
     "focus": [0.5, 0.45],          # point of interest (0..1 of the image) the camera holds/drifts to
     "zoom": [1.0, 1.12],            # start/end zoom (1 = image just covers the frame)
     "fit": "fill" | "frame",        # fill = cover crop; frame = image floats over its own blurred, darkened copy
     "grade": "...",                 # optional per-shot override
     "trans": "cut" | "fade" | "dip",  "tdur": 0.5,   # transition INTO this shot
     "video": false, "vstart": 0, "vspeed": 1.0, "vcrop": [x,y,w,h]   # for screen recordings (src = .mov/.mp4)
    }, ...
  ],
  "texts": [
    {"t0": 0.0, "t1": 3.0, "text": "the only habit\\nI refuse to break", "style": "hook" | "sub" | "list" | "end" | "small",
     "y": 0.36, "fade": 0.35}
  ],
  "dim": 0.0,             # darken the picture (0..0.7) when a lot of text sits over a busy image
  "label": true,          # small "L I B E L L U S" mark
  "loop": true            # last 0.5 s dissolves toward the first frame
}
Safe zone: text stays between y = 0.12 and y = 0.78 and x within 90..930 px (TikTok UI on the right/bottom).
"""
import json, math, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1080, 1920
HERE = os.path.dirname(os.path.abspath(__file__))

def font_path(name):
    for base in [os.path.join(HERE, "fonts"), os.path.join(HERE, "assets", "fonts"), "fonts", "assets/fonts"]:
        p = os.path.join(base, name)
        if os.path.exists(p):
            return p
    return "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"

F_ITAL = font_path("CormorantGaramond-MediumItalic.ttf")
F_MED = font_path("CormorantGaramond-Medium.ttf")
F_SEMI = font_path("CormorantGaramond-SemiBold.ttf")

INK = np.array([20, 16, 12], np.float32)        # #14100C
AMBER = np.array([200, 150, 62], np.float32)     # #C8963E
CREAM = np.array([239, 230, 210], np.float32)    # #EFE6D2
PARCH = np.array([239, 230, 210], np.float32)
SEPIA_INK = np.array([43, 33, 24], np.float32)   # #2B2118

# ---------------------------------------------------------------- grading
def grade(img, mode):
    a = np.asarray(img.convert("RGB"), np.float32) / 255.0
    if mode == "none":
        return img.convert("RGB")
    lum = a @ np.array([0.299, 0.587, 0.114], np.float32)
    if mode == "candle":
        # monochrome sources (engravings, mezzotints) are toned warm first: ink -> umber -> cream
        sat = float(np.mean(a.max(-1) - a.min(-1)))
        if sat < 0.10:
            l0 = np.clip(lum, 0, 1)[..., None]
            umber = np.array([0.42, 0.29, 0.16], np.float32)
            a = np.where(l0 < 0.5, (INK / 255.0) * (1 - l0 * 2) + umber * (l0 * 2),
                         umber * (2 - l0 * 2) + (CREAM / 255.0) * (l0 * 2 - 1))
        # warm, low-key: gentle S-curve, crushed but not clipped blacks, amber shadows, cream highlights
        x = np.clip(a, 0, 1)
        x = x ** 1.12                                     # deepen
        x = 0.5 + (x - 0.5) * 1.12                        # contrast
        x = np.clip(x, 0, 1)
        l = x @ np.array([0.299, 0.587, 0.114], np.float32)
        sat = 0.78
        x = l[..., None] + (x - l[..., None]) * sat       # slight desaturation
        sh = (1 - l)[..., None] ** 2
        hi = l[..., None] ** 2
        x = x + sh * (np.array([0.040, 0.018, -0.010])) + hi * (np.array([0.020, 0.010, -0.025]))
        x = x * 0.96 + (INK / 255.0) * 0.04 * (1 - l[..., None])  # lift blacks toward warm ink
        out = np.clip(x, 0, 1)
    elif mode == "gilt":
        # engraving inverted: lines glow amber/cream on near-black
        v = 1.0 - lum
        v = np.clip((v - 0.10) / 0.80, 0, 1) ** 1.25
        col = (INK / 255.0) * (1 - v[..., None]) + (AMBER / 255.0) * np.clip(v * 1.6, 0, 1)[..., None] * (1 - v[..., None] * 0.5) \
              + (CREAM / 255.0) * (v[..., None] ** 2) * 0.55
        out = np.clip(col, 0, 1)
    elif mode == "parchment":
        # engraving or painting printed on warm paper in sepia ink
        v = np.clip((lum - 0.08) / 0.85, 0, 1) ** 0.95
        out = (SEPIA_INK / 255.0) * (1 - v[..., None]) + (PARCH / 255.0) * v[..., None]
    else:
        out = a
    return Image.fromarray((np.clip(out, 0, 1) * 255).astype(np.uint8))

# ---------------------------------------------------------------- framing / camera
def cover_box(iw, ih, zoom, fx, fy):
    """Crop box (float) in image coordinates covering a 9:16 frame at a given zoom, centred near focus."""
    ar = W / H
    if iw / ih > ar:
        bh = ih / zoom; bw = bh * ar
    else:
        bw = iw / zoom; bh = bw / ar
    cx = min(max(fx * iw, bw / 2), iw - bw / 2)
    cy = min(max(fy * ih, bh / 2), ih - bh / 2)
    return (cx - bw / 2, cy - bh / 2, cx + bw / 2, cy + bh / 2)

def ease(t):
    return 0.5 - 0.5 * math.cos(math.pi * min(max(t, 0), 1))

class StillShot:
    def __init__(self, spec, default_grade):
        src = spec["src"]
        img = Image.open(src).convert("RGB")
        g = spec.get("grade", default_grade)
        self.img = grade(img, g)
        self.fit = spec.get("fit", "fill")
        self.move = spec.get("move", "push")
        self.focus = spec.get("focus", [0.5, 0.45])
        z = spec.get("zoom")
        if z is None:
            z = {"push": [1.0, 1.14], "pull": [1.16, 1.0], "still": [1.04, 1.06]}.get(self.move, [1.12, 1.12])
        self.z0, self.z1 = z
        self.dur = spec["dur"]
        if self.fit == "frame":
            # blurred, darkened copy of the image as the backdrop; the artwork floats at ~88% width
            bg = self.img.copy()
            bw, bh = bg.size
            box = cover_box(bw, bh, 1.0, 0.5, 0.5)
            bg = bg.transform((W // 4, H // 4), Image.EXTENT, box, Image.BILINEAR).filter(ImageFilter.GaussianBlur(14))
            bg = bg.resize((W, H), Image.BICUBIC)
            bga = np.asarray(bg, np.float32) * 0.12 + INK * 0.88   # mostly warm ink, a breath of the artwork's colour
            self.bg = bga
            iw, ih = self.img.size
            self.fw = int(W * 0.86)
            self.fh = int(self.fw * ih / iw)
            if self.fh > H * 0.58:
                self.fh = int(H * 0.58); self.fw = int(self.fh * iw / ih)
            self.art = self.img
            self.fy = spec.get("frame_y", 0.58)
        self.prev = None

    def frame(self, t):
        u = ease(t / max(self.dur, 1e-6))
        if self.fit == "frame":
            z = self.z0 + (self.z1 - self.z0) * u
            fw, fh = self.fw * z, self.fh * z
            art = self.art.resize((max(2, int(round(fw))), max(2, int(round(fh)))), Image.BICUBIC)
            out = self.bg.copy()
            x0 = int(round((W - art.size[0]) / 2)); y0 = int(round(H * self.fy - art.size[1] / 2))
            a = np.asarray(art, np.float32)
            xs, ys = max(0, x0), max(0, y0)
            xe, ye = min(W, x0 + a.shape[1]), min(H, y0 + a.shape[0])
            out[ys:ye, xs:xe] = a[ys - y0:ye - y0, xs - x0:xe - x0]
            # soft shadow edge
            return out
        iw, ih = self.img.size
        fx, fy = self.focus
        m = self.move
        if m in ("pan_l", "pan_r", "pan_u", "pan_d"):
            z = self.z0
            span = 0.18
            dx = {"pan_l": span, "pan_r": -span}.get(m, 0) * (0.5 - u)
            dy = {"pan_u": span, "pan_d": -span}.get(m, 0) * (0.5 - u)
            box = cover_box(iw, ih, z + (self.z1 - self.z0) * u, fx - dx, fy - dy)
        else:
            z = self.z0 + (self.z1 - self.z0) * u
            box = cover_box(iw, ih, z, fx, fy)
        fr = self.img.transform((W, H), Image.EXTENT, box, Image.BICUBIC)
        return np.asarray(fr, np.float32)

class VideoShot:
    """A screen recording: cropped, scaled to width, centred over a dark ground, optional speed."""
    def __init__(self, spec, tmpdir, fps):
        self.dur = spec["dur"]; self.fps = fps
        speed = spec.get("vspeed", 1.0); start = spec.get("vstart", 0)
        crop = spec.get("vcrop")
        out = os.path.join(tmpdir, "v%06d.png")
        vf = []
        if crop:
            vf.append("crop=%d:%d:%d:%d" % (crop[2], crop[3], crop[0], crop[1]))
        vf += ["fps=60", "trim=start=%f:duration=%f" % (start, self.dur * speed + 0.5),
               "setpts=(PTS-STARTPTS)/%f" % speed, "fps=%d" % fps, "scale=%d:-2" % int(W * spec.get("vwidth", 0.92))]
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", spec["src"], "-vf", ",".join(vf), "-frames:v",
                        str(int(self.dur * fps) + 2), out], check=True)
        self.frames = sorted(os.path.join(tmpdir, f) for f in os.listdir(tmpdir) if f.startswith("v"))
        self.ground = np.zeros((H, W, 3), np.float32) + INK
        self.y = spec.get("vy", 0.5)

    def frame(self, t):
        i = min(int(t * self.fps), len(self.frames) - 1)
        a = np.asarray(Image.open(self.frames[i]).convert("RGB"), np.float32)
        out = self.ground.copy()
        h, w = a.shape[:2]
        x0 = (W - w) // 2; y0 = int(H * self.y - h / 2)
        y0 = max(0, min(H - h, y0))
        out[y0:y0 + h, x0:x0 + w] = a
        return out

# ---------------------------------------------------------------- finishing passes
def make_vignette(strength):
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    nx = (xx - W / 2) / (W / 2); ny = (yy - H / 2) / (H / 2)
    r = np.sqrt(nx ** 2 * 1.0 + ny ** 2 * 0.72)
    v = 1 - strength * np.clip((r - 0.35) / 0.95, 0, 1) ** 1.6
    return v[..., None]

def make_grain(n, amt):
    rng = np.random.default_rng(7)
    out = []
    for _ in range(n):
        g = rng.normal(0, 1, (H // 2, W // 2)).astype(np.float32)
        g = np.asarray(Image.fromarray(((g * 32) + 128).clip(0, 255).astype(np.uint8)).resize((W, H), Image.BILINEAR), np.float32)
        out.append(((g - 128) / 32 * amt * 255)[..., None])
    return out

def make_glow(x, y, radius=520):
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.sqrt((xx - x * W) ** 2 + (yy - y * H) ** 2) / radius
    return (np.exp(-d ** 2 * 1.6) * 1.0)[..., None] * (AMBER / 255.0)

def flicker(t, amt):
    return 1 + amt * (0.55 * math.sin(t * 11.3) + 0.3 * math.sin(t * 23.7 + 1.3) + 0.15 * math.sin(t * 5.1 + 0.4))

# ---------------------------------------------------------------- typography
STYLES = {
    "hook":  dict(font=F_ITAL, size=96, color=(239, 230, 210), spacing=10, track=0),
    "sub":   dict(font=F_ITAL, size=68, color=(239, 230, 210), spacing=8, track=0),
    "list":  dict(font=F_MED, size=60, color=(239, 230, 210), spacing=22, track=2),
    "small": dict(font=F_SEMI, size=30, color=(200, 150, 62), spacing=6, track=10),
    "end":   dict(font=F_MED, size=120, color=(239, 230, 210), spacing=10, track=14),
}

def text_layer(text, style, ink_dark=False):
    st = dict(STYLES[style])
    if ink_dark:
        st["color"] = (43, 33, 24) if style != "small" else (107, 30, 30)
    f = ImageFont.truetype(st["font"], st["size"])
    lines = text.split("\n")
    track = st["track"]
    def line_w(s):
        if not track:
            return f.getlength(s)
        return sum(f.getlength(c) for c in s) + track * max(0, len(s) - 1)
    lh = int(st["size"] * 1.22) + st["spacing"]
    tw = int(max(line_w(l) for l in lines)) + 40
    th = lh * len(lines) + 40
    lay = Image.new("RGBA", (tw, th), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    for i, l in enumerate(lines):
        x = (tw - line_w(l)) / 2; y = 20 + i * lh
        if track:
            for c in l:
                d.text((x, y), c, font=f, fill=st["color"] + (255,)); x += f.getlength(c) + track
        else:
            d.text((x, y), l, font=f, fill=st["color"] + (255,))
    # soft shadow for legibility on any image
    sh = Image.new("RGBA", lay.size, (0, 0, 0, 0))
    sh.putalpha(lay.split()[3].filter(ImageFilter.GaussianBlur(9)).point(lambda p: int(p * (0.25 if ink_dark else 0.85))))
    base = Image.new("RGBA", lay.size, (0, 0, 0, 0))
    base.alpha_composite(sh); base.alpha_composite(lay)
    if base.size[0] > 860:   # keep inside the safe width
        r = 860 / base.size[0]
        base = base.resize((860, int(base.size[1] * r)), Image.LANCZOS)
    return base

def composite_text(frame, layer, y, alpha, rise, scrim=0.55):
    a = np.asarray(layer, np.float32)
    h, w = a.shape[:2]
    x0 = (W - w) // 2 - 20          # nudge left, away from TikTok's right-hand buttons
    y0 = int(H * y - h / 2 + rise)
    y0 = max(int(H * 0.11), min(int(H * 0.79) - h, y0))
    al = a[..., 3:4] / 255.0 * alpha
    if scrim > 0:   # soft dark pool behind the words, for legibility over busy art
        m = Image.fromarray((a[..., 3] > 8).astype(np.uint8) * 255).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(38))
        mm = np.asarray(m, np.float32)[..., None] / 255.0 * scrim * alpha
        frame[y0:y0 + h, x0:x0 + w] *= (1 - mm)
    reg = frame[y0:y0 + h, x0:x0 + w]
    frame[y0:y0 + h, x0:x0 + w] = reg * (1 - al) + a[..., :3] * al
    return frame

# ---------------------------------------------------------------- render
def render(spec, out_path):
    fps = spec.get("fps", 30)
    g0 = spec.get("grade", "candle")
    tmp = out_path + ".tmp"; os.makedirs(tmp, exist_ok=True)
    shots = []
    for i, s in enumerate(spec["shots"]):
        if s.get("video") or s["src"].lower().endswith((".mov", ".mp4", ".m4v")):
            d = os.path.join(tmp, "shot%02d" % i); os.makedirs(d, exist_ok=True)
            shots.append(VideoShot(s, d, fps))
        else:
            shots.append(StillShot(s, g0))
    # timeline with overlaps for fades
    starts = []; t = 0.0
    for i, s in enumerate(spec["shots"]):
        tr = s.get("trans", "fade" if i else "cut"); td = s.get("tdur", 0.6 if tr != "cut" else 0)
        if i and tr == "fade":
            t -= td
        starts.append(t); t += s["dur"]
    total = t
    loop = spec.get("loop", True)
    vign = make_vignette(spec.get("vignette", 0.55))
    grains = make_grain(6, spec.get("grain", 0.05)) if spec.get("grain", 0.05) > 0 else None
    glow = make_glow(*spec["glow"]) if spec.get("glow") else None
    flick = spec.get("flicker", 0.025)
    parch_text = (g0 == "parchment")
    texts = []
    for tx in spec.get("texts", []):
        texts.append((tx, text_layer(tx["text"], tx.get("style", "hook"), ink_dark=tx.get("dark", parch_text))))
    if spec.get("label", True):
        texts.append(({"t0": 0, "t1": total, "y": 0.755, "fade": 0.6}, text_layer("L I B E L L U S", "small", ink_dark=parch_text)))
    first = None
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "%dx%d" % (W, H), "-r", str(fps),
                           "-i", "-", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-shortest",
                           "-c:v", "libx264", "-preset", "veryfast", "-crf", "22", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
                           "-c:a", "aac", "-b:a", "96k", out_path], stdin=subprocess.PIPE)
    n = int(round(total * fps))
    for k in range(n):
        tt = k / fps
        frame = None
        for i, sh in enumerate(shots):
            s0 = starts[i]; s1 = s0 + spec["shots"][i]["dur"]
            if s0 <= tt < s1:
                f = sh.frame(tt - s0)
                s = spec["shots"][i]
                tr = s.get("trans", "fade" if i else "cut"); td = s.get("tdur", 0.6 if tr != "cut" else 0)
                if frame is None:
                    frame = f
                else:   # we are inside the fade-in of shot i
                    a = ease((tt - s0) / max(td, 1e-6))
                    frame = frame * (1 - a) + f * a
                if tr == "dip" and tt - s0 < td:
                    frame = frame * ease((tt - s0) / td)
        if frame is None:
            frame = np.zeros((H, W, 3), np.float32)
        if glow is not None:
            frame = frame + glow * 255 * 0.22 * flicker(tt, 0.6)
        frame = frame * flicker(tt, flick) * (1 - spec.get("dim", 0.0))
        frame = frame * vign
        for tx, lay in texts:
            t0, t1 = tx.get("t0", 0), tx.get("t1", total)
            if t0 <= tt <= t1:
                fd = tx.get("fade", 0.35)
                al = min(1, (tt - t0) / fd if fd else 1, (t1 - tt) / fd if fd and t1 < total - 0.01 else 1)
                rise = (1 - ease(min(1, (tt - t0) / 0.9))) * 14
                if tx.get("style") == "end":   # end card: dim the picture behind the wordmark
                    frame = frame * (1 - 0.45 * max(0, al))
                frame = composite_text(frame, lay, tx.get("y", 0.36), max(0, al), rise,
                                       scrim=0 if parch_text or tx.get("style") == "small" else tx.get("scrim", 0.7))
        if grains:
            frame = frame + grains[k % len(grains)]
        frame = np.clip(frame, 0, 255)
        if k == 0:
            first = frame.copy()
        if loop and tt > total - 0.5 and first is not None:
            a = ease((tt - (total - 0.5)) / 0.5) * 0.85
            frame = frame * (1 - a) + first * a
        ff.stdin.write(frame.astype(np.uint8).tobytes())
    ff.stdin.close(); ff.wait()
    subprocess.run(["rm", "-rf", tmp])
    return out_path

if __name__ == "__main__":
    spec = json.load(open(sys.argv[1]))
    out = os.path.abspath(sys.argv[2])
    os.chdir(os.path.dirname(os.path.abspath(sys.argv[1])) or ".")   # image paths in the spec are relative to it
    print(render(spec, out))
