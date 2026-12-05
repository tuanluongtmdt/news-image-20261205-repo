#!/usr/bin/env python3
"""Draw 'THE WORLD IN ONE PAGE' — a newspaper front page summarising
5 December 2026 world news. Stdlib + PIL only. Output: entry.png 1024x1024."""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

PAPER = (247, 243, 234)   # off-white newsprint
INK = (18, 18, 18)        # near-black
RULE = (120, 110, 95)     # thin rule grey-brown
MUTED = (90, 84, 72)

def font(bold=False, serif=False, size=28):
    candidates = []
    if serif:
        candidates += [
            "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf" if bold else
            "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
        ]
    else:
        candidates += [
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else
            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        ]
    for path in candidates:
        try:
            return ImageFont.truetype(path, size)
        except Exception:
            continue
    return ImageFont.load_default(size=size)

def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines that fit max_w."""
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines

def draw_wrapped(draw, x, y, text, fnt, max_w, fill=INK, leading=6):
    lines = wrap(draw, text, fnt, max_w)
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + leading
    return y

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

M = 36  # outer margin

# ---- Masthead ----
d.rectangle([0, 0, W, 118], fill=(24, 24, 24))
d.text((W // 2, 26), "THE WORLD IN ONE PAGE",
       font=font(bold=True, serif=True, size=58), fill=(247, 243, 234), anchor="ma")
d.text((W // 2, 92), "SATURDAY  ·  5 DECEMBER 2026",
       font=font(bold=True, size=22), fill=(212, 175, 105), anchor="ma")
d.line([M, 134, W - M, 134], fill=RULE, width=2)
d.text((W // 2, 142), "FIVE STORIES THAT DEFINED THE DAY  —  IN ONE IMAGE",
       font=font(size=18), fill=MUTED, anchor="ma")
d.line([M, 172, W - M, 172], fill=RULE, width=2)

# ---- Panels ----
# (label, accent colour, headline, summary, source)
STORIES = [
    ("LEBANON", (150, 40, 32),
     "Grenade attack injures soldiers amid Hezbollah protests",
     "Lebanese soldiers are wounded in a grenade attack amid Hezbollah protests.",
     "Al Jazeera"),
    ("BITCOIN", (176, 118, 16),
     "Bitcoin falls below $50,000",
     "Mounting encryption-security concerns drive the cryptocurrency under the $50,000 mark.",
     "Wall Street Journal"),
    ("BOLTON JAILED", (32, 64, 120),
     "Bolton sentenced to six months in prison",
     "Former Trump adviser John Bolton is jailed for mishandling classified material.",
     "BBC"),
    ("FORT HOOD", (90, 40, 90),
     "Court lets Fort Hood execution proceed",
     "The US Supreme Court will not stop the execution of the Fort Hood attacker, set for 5 December.",
     "BBC"),
    ("KIM HEADS HOME", (32, 96, 56),
     "Kim ends first state visit to China",
     "North Korea's leader concludes talks with Xi Jinping and heads home after his first state visit.",
     "Reported 5 Dec"),
]

def panel(x, y, w, h, label, accent, headline, summary, source):
    d.rectangle([x, y, x + w, y + h], outline=RULE, width=2)
    d.rectangle([x, y, x + w, y + 34], fill=accent)
    d.text((x + 12, y + 6), label, font=font(bold=True, size=19), fill=(255, 255, 255))
    d.text((x + w - 12, y + 8), source.upper(), font=font(size=13),
           fill=(255, 255, 255), anchor="ra")
    y2 = draw_wrapped(d, x + 14, y + 46, headline, font(bold=True, serif=True, size=27),
                      w - 28, leading=4)
    draw_wrapped(d, x + 14, y2 + 4, summary, font(size=19), w - 28, fill=(52, 48, 40), leading=4)

COL_W = (W - 2 * M - 16) // 2
ROW_H = 196
panel(M, 188, COL_W, ROW_H, *STORIES[0])
panel(M + COL_W + 16, 188, COL_W, ROW_H, *STORIES[1])
panel(M, 188 + ROW_H + 16, COL_W, ROW_H, *STORIES[2])
panel(M + COL_W + 16, 188 + ROW_H + 16, COL_W, ROW_H, *STORIES[3])
panel(M, 188 + 2 * (ROW_H + 16), W - 2 * M, 148, *STORIES[4])

# ---- Small strip ----
sy = 188 + 2 * (ROW_H + 16) + 148 + 16
d.line([M, sy, W - M, sy], fill=RULE, width=2)
draw_wrapped(d, M, sy + 12,
             "ALSO: World Chess Championship, Game 9 — Gukesh vs Sindarov ends in a draw; "
             "Sindarov holds the lead.  ·  WMO warns a supersized El Niño will persist into 2027.",
             font(size=18), W - 2 * M, fill=MUTED, leading=4)
d.line([M, H - 34, W - M, H - 34], fill=RULE, width=1)
d.text((W // 2, H - 28), "All stories as reported on 5 December 2026  ·  Sources named in each panel",
       font=font(size=14), fill=MUTED, anchor="ma")

img.save(OUT, format="PNG", optimize=True)
print("saved", OUT, img.size, os.path.getsize(OUT), "bytes")
