#!/usr/bin/env python3
"""Render a dark, numbers-led poster summing up 5 December 2026 world news."""
from PIL import Image, ImageDraw, ImageFont
import os

W = H = 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"

BG = (4, 8, 20)
PANEL = (10, 20, 42)
LINE = (28, 74, 140)
CYAN = (0, 214, 255)
BLUE = (64, 140, 255)
WHITE = (245, 248, 255)
MUTED = (168, 188, 220)
AMBER = (255, 190, 60)
RED = (255, 84, 96)

def font(path, size):
    return ImageFont.truetype(path, size)

def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines

def text_block(draw, x, y, text, fnt, fill, max_w, leading=6):
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + leading
    return y

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

# Electric grid accents
for x in range(0, W, 64):
    d.line([(x, 0), (x, H)], fill=(8, 18, 38), width=1)
for y in range(0, H, 64):
    d.line([(0, y), (W, y)], fill=(8, 18, 38), width=1)
d.rectangle([0, 0, W, 10], fill=CYAN)

# Header
d.text((48, 34), "5 DECEMBER 2026", font=font(BOLD, 54), fill=WHITE)
d.text((50, 98), "THE DAY IN NUMBERS", font=font(MONO, 34), fill=CYAN)
d.text((650, 48), "SATURDAY", font=font(BOLD, 30), fill=AMBER)
d.text((650, 88), "WORLD NEWS", font=font(BOLD, 30), fill=MUTED)
d.line([(48, 148), (976, 148)], fill=LINE, width=3)

rows = [
    ("26", RED, "FUJIAN, CHINA",
     "killed in a truck fire inside an expressway tunnel; smoke trapped vehicles."),
    ("12", AMBER, "UKRAINE",
     "killed in Russian attacks on Kyiv and the Kaniv dam. 25 cruise missiles + 123 drones launched; most intercepted, officials said."),
    ("64", CYAN, "PAPUA + KENDARI, INDONESIA",
     "dead in unrest, police said — 86 injured and 11,111 displaced."),
]

y = 164
for number, colour, place, desc in rows:
    d.rounded_rectangle([48, y, 976, y + 158], radius=18, fill=PANEL, outline=LINE, width=2)
    d.rectangle([48, y, 60, y + 158], fill=colour)
    d.text((84, y + 20), number, font=font(BOLD, 110), fill=colour)
    d.text((300, y + 20), place, font=font(BOLD, 31), fill=WHITE)
    text_block(d, 302, y + 62, desc, font(REG, 26), MUTED, 642, leading=4)
    y += 172

# Bottom panels
panels = [
    ("SPACE", CYAN, "Tianwen-2 sampled tiny asteroid Kamo'oalewa — China's first. Return due late 2027."),
    ("F1 · ABU DHABI", AMBER, "Isack Hadjar took his first pole: 1:23.956. Antonelli 2nd, Russell 3rd."),
    ("MIDDLE EAST", RED, "Houthi missile toward Riyadh intercepted; third straight night, no damage reported."),
]
x = 48
for title, colour, body in panels:
    d.rounded_rectangle([x, 692, x + 296, 948], radius=16, fill=PANEL, outline=LINE, width=2)
    d.rectangle([x, 692, x + 296, 700], fill=colour)
    text_block(d, x + 20, 716, title, font(BOLD, 24), colour, 256, leading=4)
    text_block(d, x + 20, 764, body, font(REG, 25), WHITE, 256, leading=6)
    x += 316

d.text((48, 966), "Sources: Reuters · CNSA/Xinhua · Chinese state media · Polri via Indonesian media",
       font=font(REG, 19), fill=MUTED)

img.save(OUT, optimize=True)
print(OUT, os.path.getsize(OUT))
