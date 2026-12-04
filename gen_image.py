#!/usr/bin/env python3
"""Draw the 3 December 2026 world-news front page (1024x1024 PNG).
Original work drawn with PIL. Deterministic: no timestamps, no randomness.
Run: python3 gen_image.py  -> writes entry.png next to this script (repo dir)."""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
M = 34                      # margin
CW = W - 2 * M              # 956 content width
INK = (18, 18, 18)
RED = (178, 34, 34)
GREY = (90, 90, 90)
LIGHT = (240, 240, 238)
RULE = (18, 18, 18)

FD = "/usr/share/fonts/truetype/dejavu/"

def font(name, size):
    return ImageFont.truetype(FD + name, size)

SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SERIF_I = lambda s: ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoSerif-Italic.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)

img = Image.new("RGB", (W, H), (255, 253, 248))
d = ImageDraw.Draw(img)

def wrap(text, f, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def para(text, f, x, y, max_w, leading, color=INK):
    """Draw wrapped paragraph, return y after last line."""
    for ln in wrap(text, f, max_w):
        d.text((x, y), ln, font=f, fill=color)
        y += leading
    return y

def headline(text, f, x, y, max_w, leading):
    return para(text, f, x, y, max_w, leading)

def rule(y, w=4, color=RULE):
    d.rectangle([M, y, W - M, y + w - 1], fill=color)
    return y + w

def kicker(text, x, y, size=20):
    d.text((x, y), text, font=SANS_B(size), fill=RED)
    return y + size + 6

y = 12
# --- top dateline bar ---
d.text((M, y), "THURSDAY, 3 DECEMBER 2026", font=SANS_B(20), fill=INK)
r = "ONE DAY  •  THE WHOLE WORLD"
d.text((W - M - d.textlength(r, font=SANS_B(20)), y), r, font=SANS_B(20), fill=INK)
y += 30
y = rule(y, 2)
y += 6
# --- masthead ---
mast = "THE WORLD"
mw = d.textlength(mast, font=SERIF_B(76))
d.text(((W - mw) / 2, y), mast, font=SERIF_B(76), fill=INK)
y += 88
strap = "The front page of Thursday, 3 December 2026  —  12 stories from six continents"
sw = d.textlength(strap, font=SERIF_I(19))
d.text(((W - sw) / 2, y), strap, font=SERIF_I(19), fill=GREY)
y += 24
y = rule(y, 5)
y += 12

# --- LEAD STORY: INDIA (full width, with drawn parliament panel on right) ---
lead_x, lead_w = M, 640
y0 = y
y = kicker("INDIA  •  PARLIAMENT", lead_x, y, 21)
y = headline("India expands Parliament to 850 seats", SERIF_B(38), lead_x, y, lead_w, 44)
y = para("The upper house approves bills on Thursday to raise the Lok Sabha "
         "from 543 seats and reserve one-third of seats for women.", SANS(20), lead_x, y, lead_w, 26)
y = para("Lower house: 363 votes to 166 on Tuesday. The map must reflect a population near 1.4 billion.",
         SANS(17), lead_x, y + 4, lead_w, 23, color=GREY)
lead_bottom = y
# drawn parliament panel (right)
px, py, pw, ph = M + 668, y0, CW - 668, lead_bottom - y0
d.rectangle([px, py, px + pw, py + ph], outline=INK, width=2)
# dome + columns (abstract drawing, not a photo)
cx = px + pw // 2
d.pieslice([cx - 62, py + 22, cx + 62, py + 118], 180, 360, fill=RED)
d.rectangle([cx - 62, py + 68, cx + 62, py + 76], fill=INK)
for i in range(5):
    colx = px + 18 + i * 52
    d.rectangle([colx, py + 84, colx + 16, py + ph - 46], fill=INK)
d.rectangle([px + 12, py + ph - 46, px + pw - 12, py + ph - 38], fill=INK)
cap = "Lok Sabha, New Delhi: 543 seats now, 850 planned. Drawing."
cap_y = para(cap, SANS(14), px + 12, py + ph - 36, pw - 24, 16, color=GREY)
print("DEBUG after lead:", max(lead_bottom, py + ph))
y = max(lead_bottom, py + ph) + 6
y = rule(y, 2)
y += 10

# --- two-column stories: KYIV / CLIMATE ---
def story(x, w, kick, head, lead, head_size=24, lead_size=16):
    yy = kicker(kick, x, y, 19)
    yy = headline(head, SERIF_B(head_size), x, yy, w, head_size + 5)
    yy = para(lead, SANS(lead_size), x, yy, w, lead_size + 4)
    return yy

col_w = (CW - 24) // 2
y1 = story(M, col_w, "UKRAINE  •  KYIV",
           "Russian missile hits Kyiv shopping centre",
           "At least four are killed and 26 wounded in a morning strike on a mall in Obolon. (AP)")
y2 = story(M + col_w + 24, col_w, "CLIMATE  •  COPERNICUS",
           "November: the first month past 2°C of warming",
           "The world averaged 2.05°C above pre-industrial levels, Copernicus reports; the super El Niño will persist.")
print("DEBUG after 2col:", max(y1,y2))
y = max(y1, y2) + 6
y = rule(y, 1)
y += 10

# --- 2x2 grid: BUFFETT / KIM / MAURITANIA / NEPAL ---
def grid_story(x, w, kick, head, lead):
    yy = kicker(kick, x, y, 17)
    yy = headline(head, SERIF_B(23), x, yy, w, 28)
    yy = para(lead, SANS(15), x, yy, w, 20)
    return yy

y1 = grid_story(M, col_w, "UNITED STATES  •  OBITUARY",
                "Warren Buffett dies at 96",
                "Berkshire Hathaway says the Oracle of Omaha has died. Greg Abel is chief executive.")
y2 = grid_story(M + col_w + 24, col_w, "CHINA  •  NORTH KOREA",
                "Kim wraps up first state visit to Beijing",
                "Kim and Xi agree a 'new consensus' on deeper cooperation, calling ties 'most special'.")
y = max(y1, y2) + 8
y1 = grid_story(M, col_w, "MAURITANIA  •  MIGRATION",
                "224 dead as migrant boat capsizes",
                "A boat from Senegal sinks off Nouadhibou on 1 December; 395 aboard, 171 survived, officials say.")
y2 = grid_story(M + col_w + 24, col_w, "NEPAL  •  DISASTER",
                "Nepal declares 3,915 flood missing dead",
                "The missing from August's floods — 3,292 Nepalis, 623 foreigners — are declared deceased.")
print("DEBUG after grid:", max(y1,y2))
y = max(y1, y2) + 6
y = rule(y, 2)
y += 8

# --- ALSO TODAY strip ---
d.rectangle([M, y, W - M, y + 30], fill=INK)
d.text((M + 12, y + 4), "ALSO TODAY  —  3 DECEMBER 2026", font=SANS_B(20), fill=(255, 253, 248))
y += 34
also = [
    ("IRAN", "A tanker explodes after hitting a sea mine in the Strait of Hormuz."),
    ("SAUDI ARABIA", "Houthi missile debris injures four in Riyadh; Syria's navy chief is killed."),
    ("HAITI", "Haitian and Salvadoran forces retake sites in Carrefour from gangs."),
    ("DENMARK–FRANCE", "Paris and Copenhagen sign a nuclear-deterrence declaration."),
    ("ETHIOPIA", "Parliament votes to turn the country presidential; Abiy to lead in 2027."),
]
for tag, txt in also:
    d.text((M, y), tag + "  —  ", font=SANS_B(17), fill=RED)
    tw = d.textlength(tag + "  —  ", font=SANS_B(18))
    y = para(txt, SANS(17), M + tw, y, CW - tw, 21)
    y += 1
y += 4
y = rule(y, 1)
y += 6
foot = "Sources: Reuters, AP, BBC, Copernicus, WMO — 3 Dec 2026. Drawings only."
y = para(foot, SANS(14), M, y, CW, 18, color=GREY)

print("DEBUG y after footer:", y)
assert y <= H - 8, f"overflow: content ends at y={y}"
img.save("entry.png", optimize=True)
print(f"saved entry.png, content ends y={y}")
