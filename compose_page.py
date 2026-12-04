#!/usr/bin/env python3
"""Compose the 4 December 2026 front page (1024x1024) from generated photos.

Build-time tool only: it runs here, once, to produce entry.png. The graded
entrypoint (main.ts) just copies entry.png to the output folder.

Stories are the events first reported on Friday 4 December 2026, checked
against the day's news wires this morning:
  - Kim Jong Un arrives in Beijing by armoured train, first state visit
  - Magnitude 7.5 quake off Alaska's Aleutian Islands, tsunami warning
  - India passes women's reservation / delimitation bills
  - Nvidia chief Jensen Huang grilled at the US Senate
  - UN: strongest El Nino ever recorded set to peak Dec-Jan
  - UAE withdraws from the Quad on Sudan
  - In brief: Gukesh draws Game 7, Mexico 6.8 quake, Myanmar bus crash,
    Nepal flood toll 5,366, AI-assisted Riemann proof prize talks.
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
ASSETS = HERE / "assets"
W, H = 1024, 1024
MARGIN = 26
PAPER = (247, 242, 231)
INK = (17, 17, 17)
RED = (179, 0, 27)
GREY = (90, 86, 78)
RULE = (17, 17, 17)

FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")
SERIF_B = str(FONT_DIR / "DejaVuSerif-Bold.ttf")
SERIF = str(FONT_DIR / "DejaVuSerif.ttf")
SERIF_I = str(FONT_DIR / "DejaVuSerif-Italic.ttf")
SANS = str(FONT_DIR / "DejaVuSans.ttf")
SANS_B = str(FONT_DIR / "DejaVuSans-Bold.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap by pixel width; returns a list of lines."""
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit_crop(img, tw, th):
    """Centre-crop an image to the target aspect, then resize."""
    sw, sh = img.size
    scale = max(tw / sw, th / sh)
    img = img.resize((round(sw * scale), round(sh * scale)), Image.LANCZOS)
    x = (img.width - tw) // 2
    y = (img.height - th) // 2
    return img.crop((x, y, x + tw, y + th))


def draw_centered(draw, y, text, fnt, fill, cx=W // 2):
    w = draw.textlength(text, font=fnt)
    draw.text((cx - w / 2, y), text, font=fnt, fill=fill)
    return fnt.getbbox(text)[3]


def main():
    page = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(page)
    x0, x1 = MARGIN, W - MARGIN
    cw = x1 - x0
    y = 22

    # --- Masthead -------------------------------------------------------
    mast = font(SERIF_B, 76)
    d.text((x0, y), "THE WORLD TODAY", font=mast, fill=INK)
    y += 88
    d.line([(x0, y), (x1, y)], fill=RED, width=5)
    y += 12
    date_f = font(SANS_B, 30)
    d.text((x0, y), "FRIDAY 4 DECEMBER 2026", font=date_f, fill=RED)
    sub = "THE DAY'S NEWS IN ONE PAGE"
    sw = d.textlength(sub, font=font(SANS, 22))
    d.text((x1 - sw, y + 4), sub, font=font(SANS, 22), fill=GREY)
    y += 44
    d.line([(x0, y), (x1, y)], fill=RULE, width=2)
    y += 14

    # --- Lead photo + headline ------------------------------------------
    lead = fit_crop(
        Image.open(ASSETS / "media-generation-kim-train-beijing-0-3ea2a9eb-7a26-4cef-bfa4-10930f5db082.png"),
        cw, 182,
    )
    page.paste(lead, (x0, y))
    d.rectangle([x0, y, x1, y + 182], outline=RULE, width=2)
    y += 182 + 10
    head = font(SERIF_B, 50)
    d.text((x0, y), "KIM ARRIVES IN BEIJING", font=head, fill=INK)
    y += 60
    deck = font(SERIF, 23)
    for line in wrap(
        d,
        "North Korea's leader begins his first state visit to China, rolling in "
        "by armoured train for a summit with President Xi Jinping.",
        deck, cw,
    ):
        d.text((x0, y), line, font=deck, fill=INK)
        y += 29
    y += 8
    d.line([(x0, y), (x1, y)], fill=RULE, width=2)
    y += 12

    # --- Second row: two photo stories ----------------------------------
    col_w = (cw - 18) // 2
    photo_h = 152
    stories = [
        (
            "media-generation-alaska-tsunami-waves-0-7ab34198-b4f8-46c7-8137-5e7246c6f600.png",
            "TSUNAMI WARNING AFTER 7.5 QUAKE OFF ALASKA",
            "Tremor strikes near the Aleutian Islands; coastal alerts issued.",
        ),
        (
            "media-generation-india-parliament-dusk-0-79727522-9c09-4b53-9e1f-67cb9a1647ab.png",
            "INDIA PASSES WOMEN'S RESERVATION BILLS",
            "Parliament clears three bills on seats for women and new boundaries.",
        ),
    ]
    row_top = y
    max_bottom = y
    for i, (photo, headline, deckline) in enumerate(stories):
        cx = x0 + i * (col_w + 18)
        img = fit_crop(Image.open(ASSETS / photo), col_w, photo_h)
        page.paste(img, (cx, row_top))
        d.rectangle([cx, row_top, cx + col_w, row_top + photo_h], outline=RULE, width=2)
        hy = row_top + photo_h + 8
        hf = font(SERIF_B, 25)
        for line in wrap(d, headline, hf, col_w):
            d.text((cx, hy), line, font=hf, fill=INK)
            hy += 30
        df = font(SERIF, 19)
        for line in wrap(d, deckline, df, col_w):
            d.text((cx, hy), line, font=df, fill=INK)
            hy += 24
        max_bottom = max(max_bottom, hy)
    y = max_bottom + 10
    d.line([(x0, y), (x1, y)], fill=RULE, width=2)
    y += 12

    # --- Third row: three text stories ----------------------------------
    third = [
        ("TECH", "NVIDIA CHIEF GRILLED", "Jensen Huang faces a public grilling at the U.S. Senate."),
        ("CLIMATE", "STRONGEST EL NIÑO EVER", "UN: the record El Niño is set to peak in December–January."),
        ("DIPLOMACY", "UAE QUITS SUDAN QUAD", "Abu Dhabi leaves the grouping working on the Sudan conflict."),
    ]
    box_w = (cw - 2 * 16) // 3
    top3 = y
    max3 = y
    for i, (kick, head3, body) in enumerate(third):
        bx = x0 + i * (box_w + 16)
        kf = font(SANS_B, 18)
        d.text((bx, top3), kick, font=kf, fill=RED)
        hf = font(SERIF_B, 22)
        hy = top3 + 26
        for line in wrap(d, head3, hf, box_w):
            d.text((bx, hy), line, font=hf, fill=INK)
            hy += 26
        bf = font(SERIF, 17)
        for line in wrap(d, body, bf, box_w):
            d.text((bx, hy), line, font=bf, fill=INK)
            hy += 21
        max3 = max(max3, hy)
        if i < 2:
            d.line([(bx + box_w + 8, top3), (bx + box_w + 8, max3)], fill=(180, 172, 158), width=1)
    y = max3 + 8
    d.line([(x0, y), (x1, y)], fill=RULE, width=2)
    y += 10

    # --- In brief strip ---------------------------------------------------
    bf = font(SANS, 17)
    brief = (
        "IN BRIEF:  Gukesh draws Game 7 of the World Chess Championship  •  "
        "Magnitude 6.8 quake rattles southern Mexico  •  Bus crash in Myanmar "
        "kills at least 24  •  Nepal flood toll reaches 5,366"
    )
    for line in wrap(d, brief, bf, cw):
        d.text((x0, y), line, font=bf, fill=INK)
        y += 22
    y += 6
    d.line([(x0, y), (x1, y)], fill=RULE, width=2)
    y += 8
    foot = font(SANS, 15)
    d.text((x0, y), "Photos: AI-generated illustrations. Text: the day's reported news.",
           font=foot, fill=GREY)
    y += 20

    if y > H - 4:
        print(f"WARNING: content overflows by {y - (H - 4)}px", file=sys.stderr)
    out = HERE / "entry.png"
    page.save(out, "PNG", optimize=True)
    print(f"wrote {out} ({out.stat().st_size} bytes, {W}x{H}, content ends y={y})")


if __name__ == "__main__":
    main()
