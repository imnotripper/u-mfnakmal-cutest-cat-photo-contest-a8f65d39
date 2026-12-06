"""Cutest Cat Photo Contest — code-drawn illustration.

An orange tabby kitten with big green eyes peeks over a sage-green
blanket in a warm sunbeam: a plain, tender snapshot moment, drawn
entirely with PIL primitives. Deterministic (no randomness, no
network, no external files). Writes /output/entry.png (or the path in
ENTRY_OUTPUT) at 1024x1024, well under the 1 MiB gate, and self-checks
the PNG before exiting.

Design (approved mockup, 23:15 WIB 6 Dec): big round head, pink
inner ears, forehead tufts, glossy green eyes, cream muzzle, pink
nose, whiskers, two paws draped over the blanket edge, a small yarn
ball on the blanket, warm radial sunbeam + soft vignette.
"""

import os
import sys

from PIL import Image, ImageDraw, ImageFilter

W = 1024
SS = 2  # supersample factor for smooth edges
S = W * SS

# Palette (all flat, warm, snapshot-like).
CREAM_BG = (246, 231, 206)
SUNBEAM = (252, 243, 223)
ORANGE = (233, 168, 62)
ORANGE_DARK = (209, 143, 38)
ORANGE_DEEP = (190, 124, 28)
CREAM_MUZZLE = (251, 227, 184)
PINK_EAR = (242, 160, 168)
PINK_NOSE = (232, 122, 122)
GREEN_IRIS = (78, 154, 81)
GREEN_DARK = (47, 122, 51)
PUPIL = (26, 26, 26)
WHISKER = (138, 106, 69)
BLANKET = (143, 174, 139)
BLANKET_FOLD = (124, 156, 120)
BLANKET_DEEP = (113, 143, 109)
YARN = (217, 95, 75)
YARN_DARK = (183, 74, 56)
VIGNETTE = (120, 90, 60)


def _rr(draw, box, radius, **kw):
    draw.rounded_rectangle(box, radius=radius, **kw)


def _ellipse(draw, cx, cy, rx, ry, **kw):
    draw.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], **kw)


def _poly(draw, pts, **kw):
    draw.polygon(pts, **kw)


def _arc(draw, box, start, end, **kw):
    draw.arc(box, start, end, **kw)


def draw_scene():
    img = Image.new("RGB", (S, S), CREAM_BG)
    d = ImageDraw.Draw(img, "RGBA")

    # Warm sunbeam: soft light disc behind the kitten (gentle, no hard rim).
    glow = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    _ellipse(gd, 512 * SS, 470 * SS, 430 * SS, 420 * SS, fill=SUNBEAM + (150,))
    glow = glow.filter(ImageFilter.GaussianBlur(120 * SS))
    img.paste(Image.alpha_composite(img.convert("RGBA"), glow).convert("RGB"), (0, 0))
    d = ImageDraw.Draw(img, "RGBA")

    # ---- Ears (behind the head) ----
    # Left ear: outer triangle + pink inner triangle.
    _poly(d, [(335 * SS, 350 * SS), (415 * SS, 168 * SS), (525 * SS, 345 * SS)],
          fill=ORANGE)
    _poly(d, [(378 * SS, 330 * SS), (420 * SS, 218 * SS), (487 * SS, 328 * SS)],
          fill=PINK_EAR)
    # Right ear, mirrored.
    _poly(d, [(689 * SS, 350 * SS), (609 * SS, 168 * SS), (499 * SS, 345 * SS)],
          fill=ORANGE)
    _poly(d, [(646 * SS, 330 * SS), (604 * SS, 218 * SS), (537 * SS, 328 * SS)],
          fill=PINK_EAR)
    # Ear shading: a soft darker edge along the outer side of each ear,
    # kept inside the triangle so nothing pokes out above the head.
    _arc(d, [352 * SS, 210 * SS, 470 * SS, 350 * SS], 300, 20,
         fill=ORANGE_DARK + (255,), width=6 * SS)
    _arc(d, [554 * SS, 210 * SS, 672 * SS, 350 * SS], 160, 240,
         fill=ORANGE_DARK + (255,), width=6 * SS)

    # ---- Head ----
    _ellipse(d, 512 * SS, 500 * SS, 265 * SS, 275 * SS, fill=ORANGE)
    # Warm light: soft highlight upper-left of the head.
    hi = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    hd = ImageDraw.Draw(hi)
    _ellipse(hd, 430 * SS, 380 * SS, 150 * SS, 120 * SS,
             fill=(255, 225, 160, 70))
    hi = hi.filter(ImageFilter.GaussianBlur(40 * SS))
    img.paste(Image.alpha_composite(img.convert("RGBA"), hi).convert("RGB"), (0, 0))
    d = ImageDraw.Draw(img, "RGBA")
    # Soft shading lower-right of the head.
    sh = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    sd = ImageDraw.Draw(sh)
    _ellipse(sd, 640 * SS, 640 * SS, 170 * SS, 130 * SS,
             fill=(190, 124, 28, 55))
    sh = sh.filter(ImageFilter.GaussianBlur(45 * SS))
    img.paste(Image.alpha_composite(img.convert("RGBA"), sh).convert("RGB"), (0, 0))
    d = ImageDraw.Draw(img, "RGBA")

    # Forehead fur tufts: three small arcs on the crown.
    for cx in (430, 512, 594):
        _arc(d, [(cx - 26) * SS, 238 * SS, (cx + 26) * SS, 300 * SS],
             200, 340, fill=ORANGE_DEEP + (255,), width=7 * SS)
    # Fur-edge strokes along the cheeks.
    for (x0, y0, x1, y1) in [(262, 520, 292, 545), (258, 560, 290, 580),
                             (762, 520, 732, 545), (766, 560, 734, 580)]:
        d.line([(x0 * SS, y0 * SS), (x1 * SS, y1 * SS)],
               fill=ORANGE_DARK + (255,), width=5 * SS)

    # ---- Eyes: big, glossy, green ----
    for cx in (415, 609):
        _ellipse(d, cx * SS, 470 * SS, 54 * SS, 60 * SS, fill=(255, 255, 255, 255))
        _ellipse(d, cx * SS, 472 * SS, 40 * SS, 44 * SS, fill=GREEN_IRIS)
        _ellipse(d, cx * SS, 472 * SS, 40 * SS, 44 * SS, outline=GREEN_DARK + (255,),
                 width=4 * SS)
        _ellipse(d, cx * SS, 472 * SS, 18 * SS, 20 * SS, fill=PUPIL)
        # Glossy highlights: one large, one tiny.
        _ellipse(d, (cx - 14) * SS, (472 - 16) * SS, 10 * SS, 10 * SS,
                 fill=(255, 255, 255, 255))
        _ellipse(d, (cx + 12) * SS, (472 + 14) * SS, 4 * SS, 4 * SS,
                 fill=(255, 255, 255, 220))

    # ---- Muzzle, nose, mouth ----
    _ellipse(d, 512 * SS, 592 * SS, 108 * SS, 72 * SS, fill=CREAM_MUZZLE)
    _poly(d, [(486 * SS, 566 * SS), (538 * SS, 566 * SS), (512 * SS, 596 * SS)],
          fill=PINK_NOSE)
    # The little "w" mouth under the nose.
    _arc(d, [(512 - 34) * SS, 596 * SS, 512 * SS, 634 * SS], 0, 180,
         fill=WHISKER + (255,), width=5 * SS)
    _arc(d, [512 * SS, 596 * SS, (512 + 34) * SS, 634 * SS], 0, 180,
         fill=WHISKER + (255,), width=5 * SS)

    # ---- Whiskers ----
    for (x0, y0, x1, y1) in [(398, 556, 272, 534), (396, 578, 268, 576),
                             (398, 600, 276, 618)]:
        d.line([(x0 * SS, y0 * SS), (x1 * SS, y1 * SS)],
               fill=WHISKER + (255,), width=4 * SS)
    for (x0, y0, x1, y1) in [(626, 556, 752, 534), (628, 578, 756, 576),
                             (626, 600, 748, 618)]:
        d.line([(x0 * SS, y0 * SS), (x1 * SS, y1 * SS)],
               fill=WHISKER + (255,), width=4 * SS)

    # ---- Blanket (sage) across the bottom, in front of the chin ----
    _rr(d, [60 * SS, 790 * SS, 964 * SS, 1000 * SS], radius=30 * SS, fill=BLANKET)
    # Fold: a slightly darker strip along the top edge of the blanket.
    _rr(d, [60 * SS, 790 * SS, 964 * SS, 832 * SS], radius=22 * SS, fill=BLANKET_FOLD)
    # Stitch dashes along the fold.
    for x in range(90, 950, 46):
        d.line([(x * SS, 852 * SS), ((x + 22) * SS, 852 * SS)],
               fill=BLANKET_DEEP + (255,), width=3 * SS)

    # ---- Yarn ball on the blanket, right side ----
    # Wrap lines are chords across the ball (offset arcs), so the
    # winding reads instead of blending into the rim.
    _ellipse(d, 862 * SS, 888 * SS, 56 * SS, 56 * SS, fill=YARN)
    _arc(d, [(862 - 46) * SS, (888 - 54) * SS, (862 + 46) * SS, (888 + 30) * SS],
         200, 340, fill=YARN_DARK + (255,), width=6 * SS)
    _arc(d, [(862 - 70) * SS, (888 - 46) * SS, (862 + 30) * SS, (888 + 46) * SS],
         300, 60, fill=YARN_DARK + (255,), width=6 * SS)
    _arc(d, [(862 - 40) * SS, (888 - 20) * SS, (862 + 60) * SS, (888 + 70) * SS],
         90, 200, fill=YARN_DARK + (255,), width=6 * SS)
    # A loose thread unspooling from the ball toward the paws.
    d.line([(812 * SS, 906 * SS), (770 * SS, 928 * SS), (720 * SS, 922 * SS),
            (690 * SS, 936 * SS)],
           fill=YARN_DARK + (255,), width=5 * SS, joint="curve")

    # ---- Paws draped over the blanket edge ----
    for cx in (420, 604):
        _ellipse(d, cx * SS, 800 * SS, 78 * SS, 44 * SS, fill=ORANGE)
        # Paw shading underneath.
        _arc(d, [(cx - 78) * SS, (800 - 44) * SS, (cx + 78) * SS, (800 + 44) * SS],
             0, 180, fill=ORANGE_DARK + (255,), width=5 * SS)
        # Toe lines.
        for tx in (cx - 34, cx, cx + 34):
            d.line([(tx * SS, 806 * SS), (tx * SS, 828 * SS)],
                   fill=ORANGE_DARK + (255,), width=4 * SS)

    # ---- Soft vignette: a whisper of edge warmth, never a muddy ring ----
    vg = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    vd = ImageDraw.Draw(vg)
    _ellipse(vd, 512 * SS, 512 * SS, 780 * SS, 780 * SS,
             outline=VIGNETTE + (26,), width=150 * SS)
    vg = vg.filter(ImageFilter.GaussianBlur(80 * SS))
    img.paste(Image.alpha_composite(img.convert("RGBA"), vg).convert("RGB"), (0, 0))

    return img.resize((W, W), Image.LANCZOS)


def self_check(path):
    """Gate: whole PNG, <= 1 MiB, <= 1024x1024, visibly non-blank."""
    size = os.path.getsize(path)
    assert size <= 1_048_576, f"entry.png too big: {size} bytes"
    with Image.open(path) as im:
        assert im.format == "PNG", f"not PNG: {im.format}"
        assert im.size[0] <= 1024 and im.size[1] <= 1024, f"too large: {im.size}"
        extrema = im.convert("L").getextrema()
        assert extrema[1] - extrema[0] > 40, f"image looks blank: {extrema}"
    print(f"self-check OK: {path} ({size} bytes, {W}x{W})")


def main():
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.png")
    img = draw_scene()
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    img.save(out, format="PNG", optimize=True)
    self_check(out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
