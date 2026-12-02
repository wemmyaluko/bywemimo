# Motion-graphics pass: artboard intro, website mockup, reel orbit, folder fan-out, e-book reveal.
# Reads comp1.mp4 (graded video + wall words + person) and mask.mkv; writes comp2.mp4 (no captions yet).
import numpy as np, subprocess, math, json
from PIL import Image, ImageDraw, ImageFont, ImageFilter

FF = "bin/ffmpeg"; W, H = 1080, 1920; FPS = 30
ESP = (42, 32, 27); CREAM = (244, 238, 230); TERRA = (180, 83, 42); INK = (42, 32, 27); GOLD = (228, 200, 144)
SUP = "/System/Library/Fonts/Supplemental/"
def bodoni(sz, bold=True): return ImageFont.truetype(SUP + "Bodoni 72.ttc", sz, index=2 if bold else 0)
def bodoni_it(sz): return ImageFont.truetype(SUP + "Bodoni 72.ttc", sz, index=1)
def mono(sz): return ImageFont.truetype(SUP + "Courier New Bold.ttf", sz)

def ease_out(x): x = min(max(x, 0), 1); return 1 - (1 - x) ** 3
def ease_io(x): x = min(max(x, 0), 1); return 4 * x ** 3 if x < .5 else 1 - (-2 * x + 2) ** 3 / 2
def rounded(im, r):
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, im.size[0] - 1, im.size[1] - 1], r, fill=255)
    out = im.convert("RGBA"); out.putalpha(m); return out
def shadow_of(card, blur=18, op=140, off=(0, 16)):
    a = card.split()[3]; pad = blur * 3
    sh = Image.new("RGBA", (card.width + pad * 2, card.height + pad * 2), (0, 0, 0, 0))
    blk = Image.new("RGBA", card.size, (0, 0, 0, op)); blk.putalpha(a.point(lambda v: v * op // 255))
    sh.alpha_composite(blk, (pad + off[0], pad + off[1])); return sh.filter(ImageFilter.GaussianBlur(blur)), pad
def paste_card(canvas, card, cx, cy, scale=1.0, angle=0.0, alpha=1.0, shadow=True):
    if scale <= 0.01 or alpha <= 0.01: return
    c = card.resize((max(1, int(card.width * scale)), max(1, int(card.height * scale))), Image.LANCZOS)
    if shadow:
        sh, pad = shadow_of(c)
        if angle: sh = sh.rotate(angle, Image.BICUBIC, expand=True)
        if alpha < 1: sh.putalpha(sh.split()[3].point(lambda v: int(v * alpha)))
        canvas.alpha_composite(sh, (int(cx - sh.width / 2), int(cy - sh.height / 2 + 6)))
    if angle: c = c.rotate(angle, Image.BICUBIC, expand=True)
    if alpha < 1: c.putalpha(c.split()[3].point(lambda v: int(v * alpha)))
    canvas.alpha_composite(c, (int(cx - c.width / 2), int(cy - c.height / 2)))
def text_c(d, xy, s, font, fill):
    w = d.textlength(s, font=font); d.text((xy[0] - w / 2, xy[1]), s, font=font, fill=fill)

def espresso_bg():
    bg = Image.new("RGBA", (W, H), ESP + (255,)); d = ImageDraw.Draw(bg)
    for y in range(0, H, 48):
        for x in range(0, W, 48): d.ellipse([x - 1.5, y - 1.5, x + 1.5, y + 1.5], fill=(70, 56, 48, 255))
    g = Image.new("L", (W, H), 0); ImageDraw.Draw(g).ellipse([-300, -200, 900, 1000], fill=90)
    g = g.filter(ImageFilter.GaussianBlur(220)); warm = Image.new("RGBA", (W, H), (120, 70, 40, 255)); warm.putalpha(g)
    bg.alpha_composite(warm); return bg
BG = espresso_bg()

# ---------- assets ----------
cover = Image.open("fx/book-no-code-cover.jpg").convert("RGB")
mock = Image.open("fx/book-no-code-mockup.jpg").convert("RGB")
site_index = Image.open("fx/site_index.png").convert("RGB"); site_books = Image.open("fx/site_books.png").convert("RGB")
site_about = Image.open("fx/site_about.png").convert("RGB")
portrait = Image.open("../205fde83-d1e5-405e-813a-26d372da61df.png").convert("RGB")
grad = Image.open("../425311fc-de84-4782-8ece-7709a6fde4d7.png").convert("RGB")

def browser(shot, width=880):
    sh = shot.resize((width, int(shot.height * width / shot.width)), Image.LANCZOS)
    bar = 46; card = Image.new("RGB", (width, sh.height + bar), (250, 247, 242)); d = ImageDraw.Draw(card)
    d.rectangle([0, 0, width, bar], fill=(236, 230, 221))
    for i, c in enumerate([(232, 106, 94), (240, 190, 80), (110, 190, 110)]): d.ellipse([18 + i * 24, 16, 32 + i * 24, 30], fill=c)
    d.rounded_rectangle([width / 2 - 170, 10, width / 2 + 170, 36], 13, fill=(250, 247, 242))
    text_c(d, (width / 2, 13), "bywemimo.com", mono(19), (90, 80, 72))
    card.paste(sh, (0, bar)); return rounded(card, 18)
BROWSER = browser(site_index)

def reel_card(img, w=190, h=338, focus=(0.5, 0.35)):
    iw, ih = img.size; r = w / h
    cw, ch = (iw, int(iw / r)) if iw / ih < r else (int(ih * r), ih)
    l = int(min(max(focus[0] * iw - cw / 2, 0), iw - cw)); t = int(min(max(focus[1] * ih - ch / 2, 0), ih - ch))
    c = img.crop((l, t, l + cw, t + ch)).resize((w - 12, h - 12), Image.LANCZOS)
    card = Image.new("RGB", (w, h), CREAM); card.paste(c, (6, 6)); return rounded(card, 16)
ORBIT = [reel_card(cover, focus=(0.5, 0.4)), reel_card(site_index, focus=(0.62, 0.5)), reel_card(portrait, focus=(0.4, 0.3)),
         reel_card(site_books, focus=(0.8, 0.5)), reel_card(grad, focus=(0.5, 0.3)), reel_card(site_about, focus=(0.3, 0.4))]

def paper(label, num):
    c = Image.new("RGB", (300, 380), (250, 246, 239)); d = ImageDraw.Draw(c)
    d.text((26, 24), num, font=mono(30), fill=TERRA); d.line([26, 70, 120, 70], fill=TERRA, width=3)
    words = label.split(" "); lines = [label] if len(words) == 1 else [" ".join(words[:-1]), words[-1]]
    for i, ln in enumerate(lines): d.text((26, 250 + i * 54 - (len(lines) - 1) * 54), ln, font=bodoni(48), fill=INK)
    for k in range(3): d.line([26, 320 + k * 0, 26 + 0, 320], fill=INK)
    return rounded(c, 14)
PAPERS = [paper("Websites & Apps", "01"), paper("Sections", "02"), paper("My Prompts", "03"), paper("Copy & Paste", "04")]

def folder_back():
    f = Image.new("RGBA", (560, 420), (0, 0, 0, 0)); d = ImageDraw.Draw(f)
    d.rounded_rectangle([0, 0, 220, 80], 18, fill=(150, 66, 32)); d.rounded_rectangle([0, 40, 560, 420], 24, fill=(150, 66, 32)); return f
def folder_front():
    f = Image.new("RGBA", (580, 300), (0, 0, 0, 0)); d = ImageDraw.Draw(f)
    d.rounded_rectangle([0, 0, 580, 300], 24, fill=TERRA)
    text_c(d, (290, 110), "the e-book", bodoni_it(64), CREAM); return f
FB, FFR = folder_back(), folder_front()

# ---------- timeline (output seconds) ----------
ART = (0.0, 1.75)          # artboard intro, zoom 0.85 -> 1.6
WEB = (5.0, 7.55)          # website cutaway
ORB = (21.6, 24.35)        # reel orbit around her
FOL = (31.75, 34.95)       # folder fan-out cutaway
BOOK = (42.82, 44.3)       # e-book reveal cutaway

def scene_web(t):
    p = t - WEB[0]; im = BG.copy(); d = ImageDraw.Draw(im)
    a = ease_out(p / 0.35); title_a = ease_out((p - 0.1) / 0.4)
    tl = Image.new("RGBA", (W, 200), (0, 0, 0, 0)); td = ImageDraw.Draw(tl)
    text_c(td, (540, 0), "bywemimo.com", bodoni(120), GOLD + (255,)); tl.putalpha(tl.split()[3].point(lambda v: int(v * title_a)))
    im.alpha_composite(tl, (0, int(470 + 30 * (1 - title_a))))
    text_c(d, (540, 640), "my portfolio · built with claude code", mono(30), CREAM)
    s = (0.94 + 0.06 * a) * (1 + 0.03 * p / 2.5)
    paste_card(im, BROWSER, 510, 1020 + 120 * (1 - a), s, 0, a)
    return im
def scene_fol(t):
    p = t - FOL[0]; im = BG.copy(); d = ImageDraw.Draw(im)
    ta = ease_out(p / 0.4); tl = Image.new("RGBA", (W, 160), (0, 0, 0, 0))
    text_c(ImageDraw.Draw(tl), (540, 0), "Inside the e-book", bodoni(104), GOLD + (255,)); tl.putalpha(tl.split()[3].point(lambda v: int(v * ta)))
    im.alpha_composite(tl, (0, 300))
    fy = 1160 + 80 * (1 - ease_out(p / 0.35))
    im.alpha_composite(FB, (540 - 280, int(fy - 210)))
    angles = [-18, -6, 6, 18]; xs = [-345, -118, 118, 345]
    for i, pc in enumerate(PAPERS):
        q = ease_out((p - 0.45 - 0.18 * i) / 0.5)
        if q <= 0: continue
        paste_card(im, pc, 510 + xs[i] * q * 0.95, fy - 60 - 470 * q + abs(xs[i]) * 0.25 * q, 0.66 + 0.08 * q, -angles[i] * q, min(1, q * 2))
    im.alpha_composite(FFR, (540 - 290, int(fy - 20)))
    return im
def scene_book(t):
    p = t - BOOK[0]; im = BG.copy(); d = ImageDraw.Draw(im)
    a = ease_out(p / 0.4)
    m = rounded(mock.resize((900, 675), Image.LANCZOS), 22)
    paste_card(im, m, 510, 900 + 100 * (1 - a), 0.92 + 0.08 * a, 0, a)
    ta = ease_out((p - 0.2) / 0.4); tl = Image.new("RGBA", (W, 200), (0, 0, 0, 0))
    text_c(ImageDraw.Draw(tl), (540, 0), "Link in Bio", bodoni(118), GOLD + (255,)); tl.putalpha(tl.split()[3].point(lambda v: int(v * ta)))
    im.alpha_composite(tl, (0, 330))
    return im
def orbit_layers(t):
    p = t - ORB[0]; dur = ORB[1] - ORB[0]
    fade = min(ease_out(p / 0.35), ease_out((dur - p) / 0.35))
    back = Image.new("RGBA", (W, H), (0, 0, 0, 0)); front = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    items = []
    for i, c in enumerate(ORBIT):
        th = 2 * math.pi * i / len(ORBIT) + 2 * math.pi * p / 3.4
        depth = math.cos(th); x = 510 + 400 * math.sin(th); y = 1235 + 60 * depth
        items.append((depth, c, x, y))
    for depth, c, x, y in sorted(items, key=lambda k: k[0]):
        s = 0.72 + 0.32 * (depth + 1) / 2
        paste_card(front if depth >= 0 else back, c, x, y, s, -6 * math.sin(math.atan2(depth, 1)), fade * (0.75 + 0.25 * (depth + 1) / 2))
    return back, front

def artboard(frame, t):
    z = 0.6 + 0.4 * ease_io((t - 0.85) / 0.75)
    if z >= 0.999: return frame
    can = BG.copy(); d = ImageDraw.Draw(can); fade = 1 - ease_io((t - 0.85) / 0.6)
    fw, fh = int(W * z), int(H * z); cx, cy = 540, 960 + int(40 * (1 - (z - 0.6) / 0.4))
    x0, y0 = cx - fw // 2, cy - fh // 2
    if fade > 0.01:
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov); A = int(255 * fade)
        od.text((x0, y0 - 44), "Reel — 1080 × 1920", font=mono(26), fill=CREAM + (A,))
        od.text((x0 + fw - 150, y0 - 44), "No Code", font=bodoni_it(30), fill=GOLD + (A,))
    can.paste(frame.resize((fw, fh), Image.LANCZOS), (x0, y0))
    if fade > 0.01:
        A = int(255 * fade); od2 = ImageDraw.Draw(can)
        od2.rectangle([x0 - 3, y0 - 3, x0 + fw + 2, y0 + fh + 2], outline=TERRA + (A,), width=3)
        for hx, hy in [(x0, y0), (x0 + fw, y0), (x0, y0 + fh), (x0 + fw, y0 + fh)]:
            od2.rectangle([hx - 9, hy - 9, hx + 9, hy + 9], fill=CREAM + (A,), outline=TERRA + (A,), width=3)
        # cursor
        px, py = x0 + fw + 6, y0 + fh + 6
        od2.polygon([(px, py), (px, py + 46), (px + 13, py + 34), (px + 32, py + 34)], fill=CREAM + (A,), outline=INK + (A,))
        can.alpha_composite(ov)
        cv = rounded(cover.resize((200, 284), Image.LANCZOS), 10)
        paste_card(can, cv, x0 + fw - 10, y0 + fh - 170, 1.0, -8, fade)
    return can


# ---------- extra effects (v6) ----------
BUTTER = (246, 238, 156)
def clar(sz): return ImageFont.truetype(SUP + "SuperClarendon.ttc", sz, index=7)
def script(sz): return ImageFont.truetype(SUP + "SignPainter.ttc", sz, index=1)
def menlo(sz): return ImageFont.truetype("/System/Library/Fonts/Menlo.ttc", sz, index=1)
def ease_back(x):
    x = min(max(x, 0), 1); c1 = 1.70158; c3 = c1 + 1; return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2
def text_img(s, font, fill, shadow=True):
    d0 = ImageDraw.Draw(Image.new("RGBA", (1, 1))); l, t, r, b = d0.textbbox((0, 0), s, font=font)
    pad = 24; im = Image.new("RGBA", (r - l + pad * 2, b - t + pad * 2), (0, 0, 0, 0))
    if shadow:
        sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).text((pad - l + 3, pad - t + 6), s, font=font, fill=(0, 0, 0, 110))
        im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(7)))
    ImageDraw.Draw(im).text((pad - l, pad - t), s, font=font, fill=fill); return im
def tag_img(s, font, bg=TERRA, fg=(255, 255, 255), padx=26, pady=14):
    d0 = ImageDraw.Draw(Image.new("RGBA", (1, 1))); l, t, r, b = d0.textbbox((0, 0), s, font=font)
    im = Image.new("RGBA", (r - l + padx * 2, b - t + pady * 2), bg + (255,)); ImageDraw.Draw(im).text((padx - l, pady - t), s, font=font, fill=fg); return im
def place(canvas, im, cx, cy, scale=1.0, angle=0.0, alpha=1.0):
    if scale <= 0.02 or alpha <= 0.01: return
    c = im.resize((max(1, int(im.width * scale)), max(1, int(im.height * scale))), Image.LANCZOS)
    if angle: c = c.rotate(angle, Image.BICUBIC, expand=True)
    if alpha < 1: c.putalpha(c.split()[3].point(lambda v: int(v * alpha)))
    canvas.alpha_composite(c, (int(cx - c.width / 2), int(cy - c.height / 2)))

T_MY = text_img("my", clar(135), BUTTER + (255,)); T_EB = text_img("e-book", clar(135), BUTTER + (255,))
T_SC = text_img("with Claude Code", script(92), (255, 255, 255, 255)); T_TAG = tag_img("No Code, No Stress", mono(30))
def film_frame(inner):
    fw, fh = 236, 280; f = Image.new("RGBA", (fw, fh), (18, 16, 15, 255)); d = ImageDraw.Draw(f)
    f.paste(inner.resize((fw - 56, fh - 34), Image.LANCZOS), (28, 17))
    for y in range(10, fh - 10, 22):
        d.rectangle([8, y, 18, y + 12], fill=(235, 230, 220, 255)); d.rectangle([fw - 18, y, fw - 8, y + 12], fill=(235, 230, 220, 255))
    d.text((fw - 17, 4), "24", font=mono(11), fill=(235, 230, 220, 255)); return f
HOOK = (0.0, 4.36)
def hook_overlay(t, fr):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    out = min(1, max(0, (HOOK[1] - t) / 0.28))
    inner = fr.crop((305, 560, 775, 1200))
    a = ease_out((t - 0.15) / 0.35); place(ov, film_frame(inner), 372, 372 - 60 * (1 - a), 1.0, 7 - 4 * a, a * out)
    s1 = ease_back((t - 0.05) / 0.32); place(ov, T_MY, 172, 410, 0.6 + 0.4 * s1, 0, min(1, s1 * 1.5) * out)
    s2 = ease_back((t - 0.22) / 0.32); place(ov, T_EB, 700, 410, 0.6 + 0.4 * s2, 0, min(1, s2 * 1.5) * out)
    w = ease_io((t - 0.55) / 0.5)
    if w > 0:
        sc = T_SC.copy(); m = Image.new("L", sc.size, 0); ImageDraw.Draw(m).rectangle([0, 0, int(sc.width * w), sc.height], fill=255)
        sc.putalpha(Image.composite(sc.split()[3], Image.new("L", sc.size, 0), m)); place(ov, sc, 735, 515, 1, -3, out)
    s3 = ease_back((t - 0.95) / 0.3); place(ov, T_TAG, 250, 528, 0.5 + 0.5 * s3, -2, min(1, s3 * 1.5) * out)
    return ov

CODE_TAG = tag_img("can't code (yet)", mono(40)); CODE = (15.55, 19.45)
def code_overlay(t):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); p = t - CODE[0]
    s = ease_back(p / 0.3); out = min(1, (CODE[1] - t) / 0.25)
    wig = 2.5 * math.sin(p * 6) * math.exp(-p * 1.2)
    place(ov, CODE_TAG, 780, 1200, 0.5 + 0.5 * s, 7 + wig, min(1, s * 1.5) * out)
    if t > 18.35:  # "learning" update
        q = ease_back((t - 18.35) / 0.3); place(ov, tag_img("learning ✓" if False else "still learning", mono(34), bg=(246, 238, 156), fg=INK), 760, 1280, 0.5 + 0.5 * q, -4, min(1, q * 1.5) * out)
    return ov

def keycap(s):
    k = Image.new("RGBA", (170, 160), (0, 0, 0, 0)); d = ImageDraw.Draw(k)
    d.rounded_rectangle([0, 10, 169, 159], 26, fill=(196, 188, 176, 255)); d.rounded_rectangle([0, 0, 169, 146], 26, fill=(250, 247, 242, 255))
    w = d.textlength(s, font=menlo(58)); d.text((85 - w / 2, 38), s, font=menlo(58), fill=INK); return k
KEYS = (34.98, 36.6); KC, KV = keycap("⌘C"), keycap("⌘V")
def keys_overlay(t):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); out = min(1, (KEYS[1] - t) / 0.25)
    for k, t0, x in [(KC, 35.0, 220), (KV, 35.95, 420)]:
        p = t - t0
        if p < 0: continue
        s = ease_back(p / 0.28); press = 1 - 0.08 * math.exp(-((p - 0.12) / 0.05) ** 2)
        place(ov, k, x, 1210, (0.5 + 0.5 * s) * press, -4 if x < 300 else 4, min(1, s * 1.5) * out)
    return ov

SWATCH = (38.0, 39.68); SW_COLS = [(244, 238, 230), (246, 238, 156), (232, 180, 160), (180, 83, 42), (42, 32, 27)]
def swatch_overlay(t):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov); out = min(1, (SWATCH[1] - t) / 0.25)
    for i, c in enumerate(SW_COLS):
        s = ease_back((t - 38.08 - 0.09 * i) / 0.3)
        if s <= 0: continue
        r = 46 * (0.4 + 0.6 * s); cx, cy = 210 + i * 125, 1225
        A = int(255 * min(1, s * 1.5) * out)
        d.ellipse([cx - r - 5, cy - r - 5, cx + r + 5, cy + r + 5], fill=(255, 255, 255, A)); d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=c + (A,))
    return ov

CTA = (39.8, 41.95); BTN = tag_img("get the e-book  →", mono(40), padx=40, pady=22)
def cursor_img():
    c = Image.new("RGBA", (60, 80), (0, 0, 0, 0)); ImageDraw.Draw(c).polygon([(4, 2), (4, 62), (20, 48), (32, 74), (42, 70), (30, 44), (52, 44)], fill=(255, 255, 255, 255), outline=(20, 20, 20, 255), width=3); return c
CUR = cursor_img()
def cta_overlay(t):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); p = t - CTA[0]; out = min(1, (CTA[1] - t) / 0.25)
    s = ease_back(p / 0.3); click = 0.3
    press = 1 - 0.07 * math.exp(-((p - click) / 0.06) ** 2)
    bx, by = 640, 1215
    place(ov, rounded(BTN.convert("RGB"), 36), bx, by, (0.5 + 0.5 * s) * press, 0, min(1, s * 1.5) * out)
    if p > click:
        q = (p - click) / 0.45
        if q < 1:
            d = ImageDraw.Draw(ov); r = 30 + 120 * ease_out(q); A = int(200 * (1 - q) * out)
            d.ellipse([bx + 90 - r, by - r, bx + 90 + r, by + r], outline=(255, 255, 255, A), width=5)
    m = ease_io(p / click); cx, cy = 1000 + (bx + 90 - 1000) * m, 1560 + (by - 1560) * m
    place(ov, CUR, cx + 26, cy + 36, 1.0 * press, 0, out)
    return ov

FLASHES = [5.0, 7.55, 31.75, 34.95, 42.82]
def flash(img, t):
    for ft in FLASHES:
        dt = t - ft
        if 0 <= dt < 0.13:
            a = 0.6 * (1 - dt / 0.13)
            return Image.blend(img, Image.new("RGB", img.size, (255, 250, 240)), a)
    return img

def main():
    rd = subprocess.Popen([FF, "-loglevel", "error", "-i", "comp1.mp4", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    mk = subprocess.Popen([FF, "-loglevel", "error", "-i", "mask.mkv", "-vf", "lut=y='clip((val-60)*1.35\\,0\\,255)'", "-f", "rawvideo", "-pix_fmt", "gray", "-"], stdout=subprocess.PIPE)
    wr = subprocess.Popen([FF, "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "30", "-i", "-",
                           "-c:v", "libx264", "-crf", "12", "-preset", "fast", "-pix_fmt", "yuv420p", "comp2.mp4"], stdin=subprocess.PIPE)
    i = 0
    while True:
        b = rd.stdout.read(W * H * 3); mb = mk.stdout.read(W * H)
        if len(b) < W * H * 3: break
        t = i / FPS; inside = lambda r: r[0] <= t < r[1]
        if inside(WEB): out = scene_web(t).convert("RGB")
        elif inside(FOL): out = scene_fol(t).convert("RGB")
        elif inside(BOOK): out = scene_book(t).convert("RGB")
        else:
            fr = Image.frombuffer("RGB", (W, H), b)
            if inside(ORB):
                back, front = orbit_layers(t)
                base = fr.convert("RGBA"); behind = base.copy(); behind.alpha_composite(back)
                m = Image.frombuffer("L", (W, H), mb)
                comp = Image.composite(base, behind, m); comp.alpha_composite(front); fr = comp.convert("RGB")
            extra = None
            if inside(HOOK): extra = hook_overlay(t, fr)
            elif inside(CODE): extra = code_overlay(t)
            elif inside(KEYS): extra = keys_overlay(t)
            elif inside(SWATCH): extra = swatch_overlay(t)
            elif inside(CTA): extra = cta_overlay(t)
            if extra is not None:
                c2 = fr.convert("RGBA"); c2.alpha_composite(extra); fr = c2.convert("RGB")
            if t < ART[1]: fr = artboard(fr, t).convert("RGB")
            out = fr
        out = flash(out, t)
        wr.stdin.write(out.tobytes()); i += 1
        if i % 150 == 0: print(i, flush=True)
    wr.stdin.close(); wr.wait(); print("frames", i)

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "preview":
        for name, fn, t in [("web", scene_web, 6.4), ("fol", scene_fol, 33.5), ("book", scene_book, 43.6)]:
            fn(t).convert("RGB").resize((360, 640)).save(f"fx/prev_{name}.png")
        fr = Image.open("v2/world30.png").convert("RGB"); artboard(fr, 0.3).convert("RGB").resize((360, 640)).save("fx/prev_art.png")
        back, front = orbit_layers(22.6); c = fr.convert("RGBA"); c.alpha_composite(back); c.alpha_composite(front); c.convert("RGB").resize((360, 640)).save("fx/prev_orb.png")
        prev = []
        for fn, t in [(lambda t, f: hook_overlay(t, f), 1.4), (lambda t, f: code_overlay(t), 18.8), (lambda t, f: keys_overlay(t), 36.3), (lambda t, f: swatch_overlay(t), 38.9), (lambda t, f: cta_overlay(t), 40.5)]:
            c = fr.convert("RGBA"); c.alpha_composite(fn(t, fr)); prev.append(c.convert("RGB").resize((360, 640)))
        s = Image.new("RGB", (1800, 640)); [s.paste(im, (k * 360, 0)) for k, im in enumerate(prev)]; s.save("fx/prev_sheet2.png")
    else: main()
