#!/usr/bin/env python3
"""Generate entry.png: the cutest tiny robot buddy holding a cup of coffee.

Cozy indie-game art style, drawn procedurally with Pillow. No external
assets, no network. Output: square 1024x1024 PNG, well under 1 MiB.
"""
import math
import os
from PIL import Image, ImageDraw, ImageFilter

SIZE = 1024
SS = 2  # supersample factor for smooth edges
W = SIZE * SS


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def vgrad(draw, box, top, bottom):
    x0, y0, x1, y1 = box
    for y in range(y0, y1):
        t = (y - y0) / max(1, y1 - y0)
        draw.line([(x0, y), (x1, y)], fill=lerp(top, bottom, t))


def rrect(draw, box, radius, fill=None, outline=None, width=1):
    x0, y0, x1, y1 = (int(round(v)) for v in box)
    # Pillow 10.2 fails when radius is close to half the box height/width
    # with float coords; clamp it safely below half the smaller side.
    radius = max(0, min(int(radius), (x1 - x0) // 2 - 1, (y1 - y0) // 2 - 1))
    draw.rounded_rectangle([x0, y0, x1, y1], radius=radius, fill=fill,
                           outline=outline, width=width)


def ellipse(draw, box, fill=None, outline=None, width=1):
    draw.ellipse(box, fill=fill, outline=outline, width=width)


def main():
    img = Image.new("RGB", (W, W))
    d = ImageDraw.Draw(img, "RGBA")

    # ---- warm cozy background: cream -> peach vertical gradient ----
    vgrad(d, (0, 0, W, W), (255, 236, 205), (255, 205, 158))

    # soft sun glow behind the robot
    glow = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([W * 0.18, W * 0.10, W * 0.82, W * 0.74], fill=(255, 214, 130, 170))
    glow = glow.filter(ImageFilter.GaussianBlur(90 * SS))
    img.paste(glow, (0, 0), glow)
    d = ImageDraw.Draw(img, "RGBA")

    # soft background blobs (bokeh dots)
    for cx, cy, r, col in [
        (0.12, 0.20, 0.045, (255, 190, 140, 90)),
        (0.88, 0.16, 0.055, (255, 170, 120, 80)),
        (0.90, 0.55, 0.035, (255, 200, 160, 90)),
        (0.08, 0.62, 0.04, (255, 185, 130, 80)),
        (0.20, 0.08, 0.03, (255, 210, 170, 90)),
    ]:
        ellipse(d, [W * (cx - r), W * (cy - r), W * (cx + r), W * (cy + r)], fill=col)

    # little stars / sparkles in the background
    for cx, cy, r in [(0.16, 0.34, 0.012), (0.84, 0.30, 0.010), (0.78, 0.12, 0.008),
                      (0.24, 0.14, 0.009), (0.90, 0.42, 0.008)]:
        x, y = W * cx, W * cy
        d.polygon([(x, y - r * W), (x + r * W * 0.3, y - r * W * 0.3),
                   (x + r * W, y), (x + r * W * 0.3, y + r * W * 0.3),
                   (x, y + r * W), (x - r * W * 0.3, y + r * W * 0.3),
                   (x - r * W, y), (x - r * W * 0.3, y - r * W * 0.3)],
                  fill=(255, 244, 214, 220))

    # ---- floor: warm wooden table the robot sits on ----
    # The table top meets the robot's feet so the buddy stands on it
    # instead of floating above it.
    d.rectangle([0, W * 0.755, W, W], fill=(214, 150, 92))
    d.rectangle([0, W * 0.755, W, W * 0.77], fill=(235, 178, 120))
    # table plank lines
    for y in (0.885, 0.94):
        d.line([(0, W * y), (W, W * y)], fill=(190, 128, 76), width=3 * SS)

    # soft ground shadow under the robot
    shadow = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    sd = ImageDraw.Draw(shadow)
    sd.ellipse([W * 0.30, W * 0.745, W * 0.70, W * 0.79], fill=(120, 70, 40, 90))
    shadow = shadow.filter(ImageFilter.GaussianBlur(14 * SS))
    img.paste(shadow, (0, 0), shadow)
    d = ImageDraw.Draw(img, "RGBA")

    # ---- robot colours ----
    BODY = (112, 199, 186)      # mint teal body
    BODY_DARK = (84, 164, 152)  # shading
    BODY_LIGHT = (150, 220, 208)
    CREAM = (255, 244, 224)
    DARK = (52, 58, 64)
    EYE_GLOW = (255, 236, 150)
    BLUSH = (255, 140, 130)

    cx = W * 0.50  # robot centre x

    # ---- antenna ----
    d.line([(cx, W * 0.155), (cx, W * 0.235)], fill=DARK, width=7 * SS)
    # glowing antenna ball
    ellipse(d, [cx - 0.028 * W, W * 0.115, cx + 0.028 * W, W * 0.171],
            fill=(255, 190, 80), outline=(230, 150, 40), width=4 * SS)
    ellipse(d, [cx - 0.014 * W, W * 0.128, cx + 0.014 * W, W * 0.156],
            fill=(255, 240, 180))

    # ---- ears (little side knobs) ----
    for sx in (-1, 1):
        ex = cx + sx * W * 0.205
        ellipse(d, [ex - 0.028 * W, W * 0.335, ex + 0.028 * W, W * 0.395],
                fill=(255, 190, 80), outline=DARK, width=5 * SS)

    # ---- head: rounded dome ----
    head = [cx - 0.205 * W, W * 0.225, cx + 0.205 * W, W * 0.475]
    rrect(d, head, radius=int(0.09 * W), fill=BODY, outline=DARK, width=6 * SS)
    # head highlight
    ellipse(d, [cx - 0.17 * W, W * 0.245, cx - 0.05 * W, W * 0.30], fill=(255, 255, 255, 70))
    # face screen: warm cream rounded panel
    face = [cx - 0.165 * W, W * 0.275, cx + 0.165 * W, W * 0.445]
    rrect(d, face, radius=int(0.06 * W), fill=CREAM, outline=DARK, width=5 * SS)

    # ---- eyes: big happy glowing eyes ----
    for sx in (-1, 1):
        ex = cx + sx * W * 0.082
        ey = W * 0.345
        ellipse(d, [ex - 0.038 * W, ey - 0.045 * W, ex + 0.038 * W, ey + 0.045 * W],
                fill=DARK)
        ellipse(d, [ex - 0.020 * W, ey - 0.027 * W, ex + 0.020 * W, ey + 0.027 * W],
                fill=EYE_GLOW)
        ellipse(d, [ex - 0.008 * W, ey - 0.036 * W, ex + 0.012 * W, ey - 0.016 * W],
                fill=(255, 255, 255))
    # happy closed-eye arcs above the eyes (joyful squint)
    for sx in (-1, 1):
        ex = cx + sx * W * 0.082
        d.arc([ex - 0.045 * W, W * 0.285, ex + 0.045 * W, W * 0.375],
              start=200, end=340, fill=DARK, width=5 * SS)

    # ---- smile ----
    d.arc([cx - 0.055 * W, W * 0.385, cx + 0.055 * W, W * 0.455],
          start=15, end=165, fill=DARK, width=6 * SS)
    # open smile fill
    d.pieslice([cx - 0.038 * W, W * 0.395, cx + 0.038 * W, W * 0.44],
               start=0, end=180, fill=(214, 90, 90))
    # tongue
    d.pieslice([cx - 0.02 * W, W * 0.415, cx + 0.02 * W, W * 0.44],
               start=0, end=180, fill=(255, 150, 150))

    # ---- blush cheeks ----
    for sx in (-1, 1):
        ex = cx + sx * W * 0.135
        ellipse(d, [ex - 0.026 * W, W * 0.385, ex + 0.026 * W, W * 0.415],
                fill=(BLUSH[0], BLUSH[1], BLUSH[2], 200))

    # ---- body: rounded little torso ----
    body = [cx - 0.165 * W, W * 0.475, cx + 0.165 * W, W * 0.72]
    rrect(d, body, radius=int(0.075 * W), fill=BODY, outline=DARK, width=6 * SS)
    # belly panel
    belly = [cx - 0.115 * W, W * 0.52, cx + 0.115 * W, W * 0.70]
    rrect(d, belly, radius=int(0.05 * W), fill=CREAM, outline=DARK, width=4 * SS)
    # belly buttons (kept above the cup so the steam never crosses them)
    for i, col in enumerate([(255, 120, 120), (255, 190, 80), (120, 200, 140)]):
        bx = cx + (i - 1) * W * 0.055
        ellipse(d, [bx - 0.016 * W, W * 0.53, bx + 0.016 * W, W * 0.562],
                fill=col, outline=DARK, width=3 * SS)
    # little heart on the belly (above the cup rim so it stays visible)
    hx, hy, hr = cx, W * 0.60, W * 0.028
    d.polygon([(hx, hy + hr * 0.9), (hx - hr, hy - hr * 0.2), (hx - hr * 0.45, hy - hr),
               (hx, hy - hr * 0.35), (hx + hr * 0.45, hy - hr), (hx + hr, hy - hr * 0.2)],
              fill=(255, 110, 130))

    # ---- arms reaching forward to hold the cup ----
    # left arm (viewer left)
    d.line([(cx - 0.155 * W, W * 0.55), (cx - 0.098 * W, W * 0.68)],
           fill=BODY_DARK, width=16 * SS)
    d.line([(cx - 0.155 * W, W * 0.55), (cx - 0.098 * W, W * 0.68)],
           fill=BODY, width=11 * SS)
    # right arm
    d.line([(cx + 0.155 * W, W * 0.55), (cx + 0.098 * W, W * 0.68)],
           fill=BODY_DARK, width=16 * SS)
    d.line([(cx + 0.155 * W, W * 0.55), (cx + 0.098 * W, W * 0.68)],
           fill=BODY, width=11 * SS)
    # little claw hands gripping the cup sides
    for sx in (-1, 1):
        hx = cx + sx * W * 0.098
        ellipse(d, [hx - 0.024 * W, W * 0.665, hx + 0.024 * W, W * 0.70],
                fill=CREAM, outline=DARK, width=4 * SS)

    # ---- coffee cup, held out in front, centre stage ----
    # Smaller and lower than the first draft so the belly buttons and
    # heart stay visible above the rim.
    cup_cx, cup_top, cup_bot = cx, W * 0.64, W * 0.75
    cup_half_top, cup_half_bot = W * 0.095, W * 0.078
    # cup body (trapezoid)
    d.polygon([(cup_cx - cup_half_top, cup_top), (cup_cx + cup_half_top, cup_top),
               (cup_cx + cup_half_bot, cup_bot), (cup_cx - cup_half_bot, cup_bot)],
              fill=(255, 255, 255))
    d.line([(cup_cx - cup_half_top, cup_top), (cup_cx + cup_half_top, cup_top)],
           fill=DARK, width=5 * SS)
    d.line([(cup_cx - cup_half_top, cup_top), (cup_cx - cup_half_bot, cup_bot)],
           fill=DARK, width=5 * SS)
    d.line([(cup_cx + cup_half_top, cup_top), (cup_cx + cup_half_bot, cup_bot)],
           fill=DARK, width=5 * SS)
    d.line([(cup_cx - cup_half_bot, cup_bot), (cup_cx + cup_half_bot, cup_bot)],
           fill=DARK, width=5 * SS)
    # coffee surface
    ellipse(d, [cup_cx - 0.088 * W, cup_top - 0.014 * W, cup_cx + 0.088 * W, cup_top + 0.014 * W],
            fill=(120, 72, 40), outline=DARK, width=4 * SS)
    # latte heart on the coffee, kept fully inside the coffee surface
    lhx, lhy, lhr = cup_cx, cup_top + 0.001 * W, W * 0.011
    d.polygon([(lhx, lhy + lhr * 0.8), (lhx - lhr, lhy - lhr * 0.2),
               (lhx - lhr * 0.45, lhy - lhr), (lhx, lhy - lhr * 0.3),
               (lhx + lhr * 0.45, lhy - lhr), (lhx + lhr, lhy - lhr * 0.2)],
              fill=(255, 240, 210))
    # cup handle
    d.arc([cup_cx + 0.085 * W, W * 0.66, cup_cx + 0.15 * W, W * 0.72],
          start=270, end=90, fill=DARK, width=6 * SS)
    # saucer
    ellipse(d, [cup_cx - 0.105 * W, W * 0.745, cup_cx + 0.105 * W, W * 0.772],
            fill=(255, 190, 80), outline=DARK, width=4 * SS)
    # red stripe on the cup
    d.polygon([(cup_cx - 0.09 * W, W * 0.685), (cup_cx + 0.09 * W, W * 0.685),
               (cup_cx + 0.086 * W, W * 0.705), (cup_cx - 0.086 * W, W * 0.705)],
              fill=(255, 120, 110))

    # ---- steam curls rising from the cup ----
    # Short, soft wisps starting right at the rim so they read as steam
    # instead of scratches across the belly.
    for sx, phase in [(-0.04, 0.0), (0.0, 1.2), (0.04, 2.4)]:
        pts = []
        for i in range(41):
            t = i / 40.0
            x = cup_cx + W * (sx + 0.016 * math.sin(t * 5.0 + phase))
            y = W * (0.635 - t * 0.075)
            pts.append((x, y))
        d.line(pts, fill=(255, 255, 255, 160), width=4 * SS, joint="curve")

    # ---- little feet ----
    for sx in (-1, 1):
        fx = cx + sx * W * 0.085
        rrect(d, [fx - 0.05 * W, W * 0.715, fx + 0.05 * W, W * 0.755],
              radius=int(0.02 * W), fill=BODY_DARK, outline=DARK, width=4 * SS)

    # ---- coffee beans scattered on the table ----
    for bx, by, ang in [(0.16, 0.87, 30), (0.84, 0.88, -25), (0.25, 0.93, 70),
                        (0.76, 0.94, 15), (0.90, 0.86, 55)]:
        bean = Image.new("RGBA", (int(0.09 * W), int(0.09 * W)), (0, 0, 0, 0))
        bd = ImageDraw.Draw(bean)
        bd.ellipse([4 * SS, 4 * SS, 0.09 * W - 4 * SS, 0.09 * W - 4 * SS],
                   fill=(120, 72, 40), outline=(80, 45, 22), width=3 * SS)
        bd.arc([0.09 * W * 0.35, 4 * SS, 0.09 * W * 0.65, 0.09 * W - 4 * SS],
               start=90, end=270, fill=(210, 170, 130), width=3 * SS)
        bean = bean.rotate(ang, resample=Image.BICUBIC, expand=False)
        img.paste(bean, (int(W * bx - 0.045 * W), int(W * by - 0.045 * W)), bean)

    # ---- downscale to final size for clean edges ----
    img = img.resize((SIZE, SIZE), Image.LANCZOS)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG", optimize=True)
    print(f"wrote {out} ({os.path.getsize(out)} bytes)")


if __name__ == "__main__":
    main()
