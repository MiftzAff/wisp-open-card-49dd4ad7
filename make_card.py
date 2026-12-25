"""Render entry.png: the Wisp Open golf card.

Byte counts are read from the shipped programs in programs/, so the card
only ever claims holes and bytes that are actually in this repository
(and checked by test_programs.py).
"""
import math
import pathlib
import random

from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = pathlib.Path(__file__).parent
W = H = 1024
HOLES = [
    ("01", "FizzBuzz", "hole01_fizzbuzz.py"),
    ("02", "Fibonacci", "hole02_fibonacci.py"),
    ("03", "Primes < 100", "hole03_primes.py"),
    ("04", "Factorials", "hole04_factorials.py"),
    ("05", "Collatz Steps", "hole05_collatz.py"),
    ("06", "Palindromes", "hole06_palindromes.py"),
    ("07", "Caesar Shift", "hole07_caesar.py"),
    ("08", "Run-Length", "hole08_runlength.py"),
    ("09", "Vowel Count", "hole09_vowels.py"),
    ("10", "Triangular", "hole10_triangular.py"),
]

SERIF = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
SANS_R = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"

CREAM = (252, 246, 227)
INK = (24, 48, 43)
GOLD = (232, 176, 75)
TEAL = (18, 84, 76)


def font(path, size):
    return ImageFont.truetype(path, size)


def centered(draw, cx, y, text, fnt, fill, tracking=0):
    if tracking:
        widths = [draw.textlength(c, font=fnt) for c in text]
        total = sum(widths) + tracking * (len(text) - 1)
        x = cx - total / 2
        for c, w in zip(text, widths):
            draw.text((x, y), c, font=fnt, fill=fill)
            x += w + tracking
        return
    w = draw.textlength(text, font=fnt)
    draw.text((cx - w / 2, y), text, font=fnt, fill=fill)


def main():
    sizes = [(n, name, (ROOT / "programs" / fn).stat().st_size) for n, name, fn in HOLES]
    total = sum(s for _, _, s in sizes)

    img = Image.new("RGB", (W, H))
    px = img.load()
    top, mid, bot = (10, 38, 48), (14, 74, 66), (22, 102, 70)
    for y in range(H):
        t = y / H
        c = tuple(
            int((top[i] + (mid[i] - top[i]) * (t / 0.55)) if t < 0.55
                else (mid[i] + (bot[i] - mid[i]) * ((t - 0.55) / 0.45)))
            for i in range(3)
        )
        for x in range(W):
            px[x, y] = c
    draw = ImageDraw.Draw(img, "RGBA")
    rng = random.Random(49)
    for _ in range(140):  # fireflies / stars
        x, y = rng.randrange(W), rng.randrange(430)
        r = rng.choice([1, 1, 2])
        draw.ellipse([x - r, y - r, x + r, y + r], fill=(255, 240, 190, rng.randrange(60, 170)))

    # rolling fairway hills
    for base, amp, col in [(930, 46, (16, 88, 58, 255)), (980, 34, (12, 70, 46, 255))]:
        pts = [(x, base + amp * math.sin(x / 190.0 + base)) for x in range(0, W + 32, 32)]
        draw.polygon(pts + [(W, H), (0, H)], fill=col)
    # mowing stripes on the near hill
    for i in range(8):
        x0 = i * 128
        draw.polygon([(x0, H), (x0 + 64, H), (x0 + 150, 930), (x0 + 86, 930)],
                     fill=(255, 255, 255, 10 if i % 2 else 0))

    # the wisp: glowing orb + dotted trail arcing to the flag
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    for r, a in [(120, 40), (80, 60), (48, 90)]:
        gd.ellipse([852 - r, 128 - r, 852 + r, 128 + r], fill=(255, 214, 110, a))
    img.paste(Image.alpha_composite(img.convert("RGBA"), glow.filter(ImageFilter.GaussianBlur(30))).convert("RGB"), (0, 0))
    draw = ImageDraw.Draw(img, "RGBA")
    draw.ellipse([852 - 30, 128 - 30, 852 + 30, 128 + 30], fill=(255, 232, 160, 255))
    draw.ellipse([852 - 16, 128 - 20, 852 + 10, 128 + 6], fill=(255, 250, 224, 255))
    for i in range(22):  # trail: dotted arc swooping over the title to the card
        t = i / 21
        x = (1 - t) ** 2 * 818 + 2 * (1 - t) * t * 520 + t * t * 168
        y = (1 - t) ** 2 * 104 + 2 * (1 - t) * t * -36 + t * t * 96
        r = 2 + 4.5 * (1 - t)
        draw.ellipse([x - r, y - r, x + r, y + r], fill=(255, 220, 130, int(60 + 150 * (1 - t))))

    # a golf ball resting on the green, lower right
    draw.ellipse([930, 962, 990, 978], fill=(8, 44, 32, 160))
    draw.ellipse([938, 926, 982, 970], fill=(252, 250, 240, 255))
    for dx, dy in [(952, 940), (966, 936), (958, 954), (970, 950)]:
        draw.ellipse([dx, dy, dx + 6, dy + 6], fill=(205, 210, 200, 255))

    # header
    centered(draw, 470, 52, "THE WISP OPEN", font(SANS, 40), GOLD, tracking=14)
    centered(draw, 470, 108, "Miftz Aff", font(SERIF, 104), CREAM)
    centered(draw, 470, 228, "10 holes  ·  bytes are strokes", font(SANS_R, 34), (214, 236, 220))

    # scorecard panel
    draw.rounded_rectangle([56, 300, 968, 896], radius=36, fill=CREAM + (255,))
    draw.rounded_rectangle([56, 300, 968, 896], radius=36, outline=GOLD + (255,), width=5)
    for col_x in (96, 548):
        draw.text((col_x, 332), "HOLE", font=font(SANS, 26), fill=TEAL)
        w = draw.textlength("BYTES", font=font(SANS, 26))
        draw.text((col_x + 380 - w, 332), "BYTES", font=font(SANS, 26), fill=TEAL)
    draw.line([512, 340, 512, 736], fill=(210, 198, 168, 255), width=3)

    row_y, row_h = 384, 72
    for idx, (num, name, size) in enumerate(sizes):
        col, row = divmod(idx, 5)
        x = 96 + col * 452
        y = row_y + row * row_h
        if row % 2 == 0:
            draw.rounded_rectangle([x - 14, y - 6, x + 394, y + 56], radius=14,
                                   fill=(240, 232, 205, 255))
        draw.ellipse([x, y, x + 50, y + 50], fill=TEAL + (255,))
        f = font(SANS, 26)
        w = draw.textlength(num, font=f)
        draw.text((x + 25 - w / 2, y + 9), num, font=f, fill=CREAM)
        draw.text((x + 68, y + 7), name, font=font(SANS, 33), fill=INK)
        f = font(MONO, 40)
        w = draw.textlength(str(size), font=f)
        draw.text((x + 380 - w, y + 2), str(size), font=f, fill=INK)

    # total band
    draw.line([96, 756, 928, 756], fill=GOLD + (255,), width=4)
    draw.text((96, 782), "10 / 10 HOLES SOLVED", font=font(SANS, 36), fill=TEAL)
    f = font(MONO, 64)
    label = f"{total} BYTES"
    w = draw.textlength(label, font=f)
    draw.text((928 - w, 766), label, font=f, fill=INK)

    centered(draw, 512, 922, "Every byte counted from the programs shipped in this repo",
             font(SANS_R, 27), (226, 242, 228))
    centered(draw, 512, 958, "and checked by its test suite  ·  lower is better",
             font(SANS_R, 27), (226, 242, 228))

    out = ROOT / "entry.png"
    img.save(out, optimize=True)
    print(f"wrote {out.name}: {img.size[0]}x{img.size[1]}, {out.stat().st_size} bytes, total {total}")


if __name__ == "__main__":
    main()
