"""Character + prop drawing (from proven 30s sample).
Heads, full bodies, phone, speech bubbles, frame base, caption bars."""
import math
from PIL import Image, ImageDraw
from .palette import *

def draw_head(d, cx, cy, s, expr="smile", blink=False, sweat=None, tilt=0,
              hair="long", glasses=False, bow=None):
    """Draw head. s = scale (head radius = 130*s). expr: smile|wide|think|worried|laugh|angry|shifty.
    hair: long (heroine) | bob (friend) | short (anh photo). glasses: round glasses.
    bow: None or (dx, dy) orange bow position (friend)."""
    hr = 130 * s
    # back hair
    if hair == "short":
        d.pieslice([cx - 168 * s, cy - 175 * s, cx + 168 * s, cy + 150 * s],
                   start=180, end=360, fill=HAIR)
        d.ellipse([cx - 168 * s, cy - 40 * s, cx - 128 * s, cy + 30 * s], fill=HAIR)
        d.ellipse([cx + 128 * s, cy - 40 * s, cx + 168 * s, cy + 30 * s], fill=HAIR)
    else:
        d.ellipse([cx - 168 * s, cy - 175 * s, cx + 168 * s, cy + 150 * s], fill=HAIR)
    # head
    d.ellipse([cx - hr, cy - hr, cx + hr, cy + hr], fill=SKIN)
    # fringe (top half cap)
    d.pieslice([cx - hr - 4 * s, cy - hr - 4 * s, cx + hr + 4 * s, cy + hr + 4 * s],
               start=180, end=360, fill=HAIR)
    # side locks (radius clamped: Pillow needs width - 2*radius - 2 >= 0)
    rr = max(0, int(25 * s) - 1)
    if hair == "long":
        d.rounded_rectangle([cx - 168 * s, cy - 30 * s, cx - 118 * s, cy + 250 * s],
                            radius=rr, fill=HAIR)
        d.rounded_rectangle([cx + 118 * s, cy - 30 * s, cx + 168 * s, cy + 250 * s],
                            radius=rr, fill=HAIR)
        # fringe scallops
        for dx in (-70, -20, 30, 75):
            d.ellipse([cx + dx * s - 16 * s, cy - 95 * s, cx + dx * s + 16 * s, cy - 55 * s], fill=HAIR)
    elif hair == "bob":
        d.rounded_rectangle([cx - 168 * s, cy - 30 * s, cx - 118 * s, cy + 120 * s],
                            radius=rr, fill=HAIR)
        d.rounded_rectangle([cx + 118 * s, cy - 30 * s, cx + 168 * s, cy + 120 * s],
                            radius=rr, fill=HAIR)
        for dx in (-70, -20, 30, 75):
            d.ellipse([cx + dx * s - 16 * s, cy - 95 * s, cx + dx * s + 16 * s, cy - 55 * s], fill=HAIR)
        if bow is not None:
            bx, by = cx + bow[0] * s, cy + bow[1] * s
            d.polygon([(bx, by), (bx - 34 * s, by - 22 * s), (bx - 34 * s, by + 22 * s)], fill=ORANGE)
            d.polygon([(bx, by), (bx + 34 * s, by - 22 * s), (bx + 34 * s, by + 22 * s)], fill=ORANGE)
            d.ellipse([bx - 12 * s, by - 12 * s, bx + 12 * s, by + 12 * s], fill=(200, 90, 30))
    else:  # short: neat side part
        d.polygon([(cx - hr, cy - 60 * s), (cx - 20 * s, cy - hr - 10 * s),
                   (cx + 40 * s, cy - hr + 30 * s), (cx - 40 * s, cy - 40 * s)], fill=HAIR)
    # blush
    d.ellipse([cx - 108 * s, cy + 28 * s, cx - 62 * s, cy + 58 * s], fill=PINK_BLUSH)
    d.ellipse([cx + 62 * s, cy + 28 * s, cx + 108 * s, cy + 58 * s], fill=PINK_BLUSH)
    # eyes
    ex, ey = 56 * s, -8 * s
    if blink:
        d.line([cx - ex - 16 * s, cy + ey, cx - ex + 16 * s, cy + ey], fill=BLACK, width=int(6 * s))
        d.line([cx + ex - 16 * s, cy + ey, cx + ex + 16 * s, cy + ey], fill=BLACK, width=int(6 * s))
    elif expr == "wide":
        for sx in (-1, 1):
            d.ellipse([cx + sx * ex - 21 * s, cy + ey - 24 * s, cx + sx * ex + 21 * s, cy + ey + 24 * s],
                      fill=(255, 255, 255), outline=BLACK, width=int(4 * s))
            d.ellipse([cx + sx * ex - 11 * s, cy + ey - 12 * s, cx + sx * ex + 11 * s, cy + ey + 12 * s],
                      fill=BLACK)
            d.ellipse([cx + sx * ex - 4 * s, cy + ey - 16 * s, cx + sx * ex + 6 * s, cy + ey - 6 * s],
                      fill=(255, 255, 255))
        # lashes
        for sx in (-1, 1):
            d.line([cx + sx * ex - 18 * s, cy + ey - 22 * s, cx + sx * ex - 26 * s, cy + ey - 34 * s],
                   fill=BLACK, width=int(5 * s))
            d.line([cx + sx * ex + 4 * s, cy + ey - 24 * s, cx + sx * ex + 6 * s, cy + ey - 38 * s],
                   fill=BLACK, width=int(5 * s))
    elif expr == "angry":
        for sx in (-1, 1):
            d.ellipse([cx + sx * ex - 12 * s, cy + ey - 14 * s, cx + sx * ex + 12 * s, cy + ey + 10 * s],
                      fill=BLACK)
        # brows angled steeply down-inward
        d.line([cx - ex - 18 * s, cy + ey - 46 * s, cx - ex + 16 * s, cy + ey - 26 * s],
               fill=BLACK, width=int(6 * s))
        d.line([cx + ex - 16 * s, cy + ey - 26 * s, cx + ex + 18 * s, cy + ey - 46 * s],
               fill=BLACK, width=int(6 * s))
    elif expr == "shifty":
        for sx in (-1, 1):
            d.ellipse([cx + sx * ex - 19 * s, cy + ey - 20 * s, cx + sx * ex + 19 * s, cy + ey + 20 * s],
                      fill=(255, 255, 255), outline=BLACK, width=int(4 * s))
            # pupils slid to one side (looking away)
            d.ellipse([cx + sx * ex - 16 * s, cy + ey - 10 * s, cx + sx * ex + 2 * s, cy + ey + 10 * s],
                      fill=BLACK)
    elif expr == "think":
        for sx in (-1, 1):
            d.ellipse([cx + sx * ex - 13 * s, cy + ey - 22 * s, cx + sx * ex + 13 * s, cy + ey + 4 * s],
                      fill=BLACK)
        # brows raised inner (looking up-left)
        d.line([cx - ex - 18 * s, cy + ey - 40 * s, cx - ex + 14 * s, cy + ey - 48 * s],
               fill=BLACK, width=int(5 * s))
        d.line([cx + ex - 14 * s, cy + ey - 48 * s, cx + ex + 18 * s, cy + ey - 40 * s],
               fill=BLACK, width=int(5 * s))
    elif expr == "worried":
        for sx in (-1, 1):
            d.ellipse([cx + sx * ex - 12 * s, cy + ey - 14 * s, cx + sx * ex + 12 * s, cy + ey + 10 * s],
                      fill=BLACK)
        d.line([cx - ex - 16 * s, cy + ey - 34 * s, cx - ex + 12 * s, cy + ey - 44 * s],
               fill=BLACK, width=int(5 * s))
        d.line([cx + ex - 12 * s, cy + ey - 44 * s, cx + ex + 16 * s, cy + ey - 34 * s],
               fill=BLACK, width=int(5 * s))
    else:  # smile / laugh: closed happy eyes (arcs)
        for sx in (-1, 1):
            d.arc([cx + sx * ex - 18 * s, cy + ey - 14 * s, cx + sx * ex + 18 * s, cy + ey + 16 * s],
                  start=180, end=360, fill=BLACK, width=int(6 * s))
        for sx in (-1, 1):
            d.line([cx + sx * ex - 20 * s, cy + ey - 16 * s, cx + sx * ex - 28 * s, cy + ey - 28 * s],
                   fill=BLACK, width=int(5 * s))
    # round glasses (anh photo)
    if glasses:
        for sx in (-1, 1):
            d.ellipse([cx + sx * ex - 34 * s, cy + ey - 34 * s, cx + sx * ex + 34 * s, cy + ey + 34 * s],
                      outline=BLACK, width=int(5 * s))
        d.line([cx - ex + 30 * s, cy + ey, cx + ex - 30 * s, cy + ey], fill=BLACK, width=int(5 * s))
        d.line([cx - ex - 34 * s, cy + ey - 6 * s, cx - hr - 8 * s, cy + ey - 14 * s],
               fill=BLACK, width=int(5 * s))
        d.line([cx + ex + 34 * s, cy + ey - 6 * s, cx + hr + 8 * s, cy + ey - 14 * s],
               fill=BLACK, width=int(5 * s))
    # mouth
    mx, my = cx, cy + 58 * s
    if expr in ("wide", "laugh"):
        d.ellipse([mx - 26 * s, my - 16 * s, mx + 26 * s, my + 22 * s], fill=(150, 60, 60))
        d.ellipse([mx - 26 * s, my - 16 * s, mx + 26 * s, my + 2 * s], fill=(90, 30, 30))
    elif expr == "angry":
        d.line([mx - 24 * s, my + 12 * s, mx + 24 * s, my + 12 * s], fill=BLACK, width=int(6 * s))
        d.line([mx - 24 * s, my + 12 * s, mx - 30 * s, my + 2 * s], fill=BLACK, width=int(5 * s))
        d.line([mx + 24 * s, my + 12 * s, mx + 30 * s, my + 2 * s], fill=BLACK, width=int(5 * s))
    elif expr == "shifty":
        d.arc([mx - 20 * s, my - 10 * s, mx + 20 * s, my + 14 * s],
              start=200, end=340, fill=BLACK, width=int(5 * s))
    elif expr == "think":
        d.ellipse([mx - 10 * s, my - 6 * s, mx + 10 * s, my + 8 * s], fill=(150, 60, 60))
    elif expr == "worried":
        d.arc([mx - 18 * s, my - 6 * s, mx + 18 * s, my + 20 * s],
              start=200, end=340, fill=BLACK, width=int(5 * s))
    else:  # smile
        d.arc([mx - 26 * s, my - 14 * s, mx + 26 * s, my + 18 * s],
              start=15, end=165, fill=BLACK, width=int(6 * s))
    # sweat drop
    if sweat is not None:
        sx, sy, salpha = sweat
        d.ellipse([sx - 12 * s, sy - 6 * s, sx + 12 * s, sy + 18 * s], fill=(120, 180, 230))
        d.polygon([(sx - 11 * s, sy - 2 * s), (sx + 11 * s, sy - 2 * s), (sx, sy - 26 * s)],
                  fill=(120, 180, 230))

def draw_girl_full(d, cx, feet_y, s, expr="smile", arm="down", outfit="hoodie",
                   blink=False, sweat=None):
    """Full body girl. feet_y = y of feet. s = scale (head radius 130*s)."""
    hr = 130 * s
    hy = feet_y - 640 * s  # head center
    # legs
    leg_c = BLUE_PANTS if outfit == "hoodie" else SKIN
    d.rounded_rectangle([cx - 62 * s, feet_y - 150 * s, cx - 8 * s, feet_y - 18 * s],
                        radius=int(14 * s), fill=leg_c)
    d.rounded_rectangle([cx + 8 * s, feet_y - 150 * s, cx + 62 * s, feet_y - 18 * s],
                        radius=int(14 * s), fill=leg_c)
    # shoes
    d.ellipse([cx - 78 * s, feet_y - 34 * s, cx - 2 * s, feet_y - 2 * s], fill=(40, 40, 40))
    d.ellipse([cx + 2 * s, feet_y - 34 * s, cx + 78 * s, feet_y - 2 * s], fill=(40, 40, 40))
    # body
    top = hy + 118 * s
    if outfit == "hoodie":
        d.rounded_rectangle([cx - 150 * s, top, cx + 150 * s, feet_y - 110 * s],
                            radius=int(58 * s), fill=TEAL)
        # pocket
        d.rounded_rectangle([cx - 88 * s, feet_y - 300 * s, cx + 88 * s, feet_y - 180 * s],
                            radius=int(20 * s), fill=TEAL_D)
        # drawstrings
        d.line([cx - 24 * s, top + 26 * s, cx - 30 * s, top + 96 * s], fill=(240, 240, 240),
               width=int(7 * s))
        d.line([cx + 24 * s, top + 26 * s, cx + 30 * s, top + 96 * s], fill=(240, 240, 240),
               width=int(7 * s))
        # hood behind neck
        d.ellipse([cx - 118 * s, hy + 78 * s, cx + 118 * s, hy + 210 * s], fill=TEAL_D)
    else:  # white dress
        d.polygon([(cx - 118 * s, top), (cx + 118 * s, top),
                   (cx + 195 * s, feet_y - 130 * s), (cx - 195 * s, feet_y - 130 * s)],
                  fill=WHITE_DRESS, outline=(200, 200, 200))
        d.line([cx - 132 * s, top + 130 * s, cx + 132 * s, top + 130 * s],
               fill=YELLOW, width=int(10 * s))
    # arms
    sh_y = top + 40 * s
    if arm == "up":
        # left arm down, right arm raised
        d.line([cx - 138 * s, sh_y, cx - 158 * s, sh_y + 250 * s], fill=TEAL if outfit == "hoodie" else SKIN,
               width=int(30 * s))
        d.ellipse([cx - 182 * s, sh_y + 238 * s, cx - 134 * s, sh_y + 286 * s], fill=SKIN)
        d.line([cx + 138 * s, sh_y, cx + 235 * s, hy - 60 * s], fill=TEAL if outfit == "hoodie" else SKIN,
               width=int(30 * s))
        d.ellipse([cx + 212 * s, hy - 84 * s, cx + 260 * s, hy - 36 * s], fill=SKIN)
    elif arm == "chin":
        d.line([cx - 138 * s, sh_y, cx - 158 * s, sh_y + 250 * s], fill=TEAL if outfit == "hoodie" else SKIN,
               width=int(30 * s))
        d.ellipse([cx - 182 * s, sh_y + 238 * s, cx - 134 * s, sh_y + 286 * s], fill=SKIN)
        d.line([cx + 138 * s, sh_y, cx + 200 * s, sh_y + 150 * s], fill=TEAL if outfit == "hoodie" else SKIN,
               width=int(30 * s))
        d.line([cx + 200 * s, sh_y + 150 * s, cx + 92 * s, hy + 70 * s], fill=TEAL if outfit == "hoodie" else SKIN,
               width=int(30 * s))
        d.ellipse([cx + 68 * s, hy + 46 * s, cx + 116 * s, hy + 94 * s], fill=SKIN)
    else:  # down
        for sx in (-1, 1):
            col = TEAL if outfit == "hoodie" else SKIN
            d.line([cx + sx * 138 * s, sh_y, cx + sx * 158 * s, sh_y + 250 * s], fill=col,
                   width=int(30 * s))
            d.ellipse([cx + sx * 158 * s - 24 * s, sh_y + 238 * s,
                       cx + sx * 158 * s + 24 * s, sh_y + 286 * s], fill=SKIN)
    # head on top
    draw_head(d, cx, hy, s, expr=expr, blink=blink, sweat=sweat)

def draw_man_full(d, cx, feet_y, s, expr="charm", arm="down", blink=False, sweat=None):
    """Anh Photo (scammer): short hair, round glasses, black shirt, camera.
    arm: down | camera (holds camera at chest) | point (points sideways)."""
    hr = 130 * s
    hy = feet_y - 640 * s
    # legs (dark trousers)
    d.rounded_rectangle([cx - 62 * s, feet_y - 150 * s, cx - 8 * s, feet_y - 18 * s],
                        radius=int(14 * s), fill=(40, 44, 56))
    d.rounded_rectangle([cx + 8 * s, feet_y - 150 * s, cx + 62 * s, feet_y - 18 * s],
                        radius=int(14 * s), fill=(40, 44, 56))
    d.ellipse([cx - 78 * s, feet_y - 34 * s, cx - 2 * s, feet_y - 2 * s], fill=(30, 30, 30))
    d.ellipse([cx + 2 * s, feet_y - 34 * s, cx + 78 * s, feet_y - 2 * s], fill=(30, 30, 30))
    # body: black shirt
    top = hy + 118 * s
    d.rounded_rectangle([cx - 150 * s, top, cx + 150 * s, feet_y - 110 * s],
                        radius=int(58 * s), fill=PHOTO_SHIRT)
    # collar + camera strap
    d.polygon([(cx - 46 * s, top), (cx, top + 52 * s), (cx + 46 * s, top)],
              fill=(255, 255, 255))
    d.line([cx - 118 * s, top + 40 * s, cx - 40 * s, top + 220 * s], fill=YELLOW, width=int(8 * s))
    d.line([cx + 118 * s, top + 40 * s, cx + 40 * s, top + 220 * s], fill=YELLOW, width=int(8 * s))
    # arms
    sh_y = top + 40 * s
    if arm == "camera":
        for sx in (-1, 1):
            d.line([cx + sx * 138 * s, sh_y, cx + sx * 96 * s, sh_y + 190 * s],
                   fill=PHOTO_SHIRT, width=int(30 * s))
        # camera box at chest
        d.rounded_rectangle([cx - 95 * s, sh_y + 165 * s, cx + 95 * s, sh_y + 265 * s],
                            radius=int(16 * s), fill=(50, 50, 58), outline=(20, 20, 20), width=3)
        d.ellipse([cx - 38 * s, sh_y + 190 * s, cx + 38 * s, sh_y + 240 * s],
                  fill=(140, 200, 235), outline=(20, 20, 20), width=3)
        d.rectangle([cx + 60 * s, sh_y + 150 * s, cx + 95 * s, sh_y + 175 * s], fill=(70, 70, 78))
    elif arm == "point":
        d.line([cx - 138 * s, sh_y, cx - 158 * s, sh_y + 250 * s], fill=PHOTO_SHIRT, width=int(30 * s))
        d.ellipse([cx - 182 * s, sh_y + 238 * s, cx - 134 * s, sh_y + 286 * s], fill=SKIN)
        d.line([cx + 138 * s, sh_y, cx + 260 * s, sh_y - 30 * s], fill=PHOTO_SHIRT, width=int(30 * s))
        d.ellipse([cx + 238 * s, sh_y - 54 * s, cx + 286 * s, sh_y - 6 * s], fill=SKIN)
        d.line([cx + 262 * s, sh_y - 30 * s, cx + 300 * s, sh_y - 30 * s], fill=SKIN, width=int(16 * s))
    else:  # down
        for sx in (-1, 1):
            d.line([cx + sx * 138 * s, sh_y, cx + sx * 158 * s, sh_y + 250 * s],
                   fill=PHOTO_SHIRT, width=int(30 * s))
            d.ellipse([cx + sx * 158 * s - 24 * s, sh_y + 238 * s,
                       cx + sx * 158 * s + 24 * s, sh_y + 286 * s], fill=SKIN)
    draw_head(d, cx, hy, s, expr=expr, blink=blink, sweat=sweat, hair="short", glasses=True)

def draw_friend_full(d, cx, feet_y, s, expr="smile", arm="down", blink=False, sweat=None):
    """Ban than (friend): short bob hair + orange bow, magenta top.
    arm: down | point (points at scammer) | hips (hands on hips)."""
    hr = 130 * s
    hy = feet_y - 640 * s
    # legs (dark jeans)
    d.rounded_rectangle([cx - 62 * s, feet_y - 150 * s, cx - 8 * s, feet_y - 18 * s],
                        radius=int(14 * s), fill=(52, 68, 96))
    d.rounded_rectangle([cx + 8 * s, feet_y - 150 * s, cx + 62 * s, feet_y - 18 * s],
                        radius=int(14 * s), fill=(52, 68, 96))
    d.ellipse([cx - 78 * s, feet_y - 34 * s, cx - 2 * s, feet_y - 2 * s], fill=(214, 88, 150))
    d.ellipse([cx + 2 * s, feet_y - 34 * s, cx + 78 * s, feet_y - 2 * s], fill=(214, 88, 150))
    # body: magenta top
    top = hy + 118 * s
    d.rounded_rectangle([cx - 150 * s, top, cx + 150 * s, feet_y - 110 * s],
                        radius=int(58 * s), fill=PINK_FRIEND)
    d.rounded_rectangle([cx - 150 * s, top, cx + 150 * s, top + 60 * s],
                        radius=int(14 * s), fill=PINK_FRIEND_D)
    # arms
    sh_y = top + 40 * s
    if arm == "point":
        d.line([cx - 138 * s, sh_y, cx - 158 * s, sh_y + 250 * s], fill=PINK_FRIEND, width=int(30 * s))
        d.ellipse([cx - 182 * s, sh_y + 238 * s, cx - 134 * s, sh_y + 286 * s], fill=SKIN)
        d.line([cx + 138 * s, sh_y, cx + 260 * s, sh_y - 30 * s], fill=PINK_FRIEND, width=int(30 * s))
        d.ellipse([cx + 238 * s, sh_y - 54 * s, cx + 286 * s, sh_y - 6 * s], fill=SKIN)
        d.line([cx + 262 * s, sh_y - 30 * s, cx + 300 * s, sh_y - 30 * s], fill=SKIN, width=int(16 * s))
    elif arm == "hips":
        for sx in (-1, 1):
            d.line([cx + sx * 138 * s, sh_y, cx + sx * 185 * s, sh_y + 150 * s],
                   fill=PINK_FRIEND, width=int(30 * s))
            d.line([cx + sx * 185 * s, sh_y + 150 * s, cx + sx * 95 * s, sh_y + 240 * s],
                   fill=PINK_FRIEND, width=int(30 * s))
            d.ellipse([cx + sx * 95 * s - 24 * s, sh_y + 216 * s,
                       cx + sx * 95 * s + 24 * s, sh_y + 264 * s], fill=SKIN)
    else:  # down
        for sx in (-1, 1):
            d.line([cx + sx * 138 * s, sh_y, cx + sx * 158 * s, sh_y + 250 * s],
                   fill=PINK_FRIEND, width=int(30 * s))
            d.ellipse([cx + sx * 158 * s - 24 * s, sh_y + 238 * s,
                       cx + sx * 158 * s + 24 * s, sh_y + 286 * s], fill=SKIN)
    draw_head(d, cx, hy, s, expr=expr, blink=blink, sweat=sweat, hair="bob", bow=(120, -120))

def draw_phone(d, cx, cy, w, h, glow=0.0):
    """Smartphone, slight glow behind."""
    if glow > 0:
        for r, a in ((70, 26), (45, 40)):
            d.rounded_rectangle([cx - w / 2 - r, cy - h / 2 - r, cx + w / 2 + r, cy + h / 2 + r],
                                radius=70, fill=(255, 240, 150))
    d.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2],
                        radius=44, fill=(28, 28, 34))
    d.rounded_rectangle([cx - w / 2 + 14, cy - h / 2 + 14, cx + w / 2 - 14, cy + h / 2 - 14],
                        radius=34, fill=(246, 246, 242))
    d.ellipse([cx - 12, cy - h / 2 + 26, cx + 12, cy - h / 2 + 50], fill=(90, 90, 100))

def draw_bubble(d, x, y, w, lines, fnt, fill=(255, 255, 255), text_fill=BLACK,
                tail="left", line_h=None):
    if line_h is None:
        line_h = int(fnt.size * 1.3)
    h = 34 + len(lines) * line_h
    d.rounded_rectangle([x, y, x + w, y + h], radius=26, fill=fill,
                        outline=(210, 210, 200), width=3)
    if tail == "left":
        d.polygon([(x + 30, y + h - 4), (x + 8, y + h + 26), (x + 62, y + h - 4)], fill=fill)
    else:
        d.polygon([(x + w - 30, y + h - 4), (x + w - 8, y + h + 26), (x + w - 62, y + h - 4)], fill=fill)
    for i, ln in enumerate(lines):
        d.text((x + 28, y + 18 + i * line_h), ln, font=fnt, fill=text_fill)
    return h

def frame_base():
    img = Image.new("RGB", (W, H), CREAM)
    return img

def add_bars_caption(d, caption):
    d.rectangle([0, 0, W, 64], fill=GREEN_BAR)
    d.rectangle([0, H - 64, W, H], fill=GREEN_BAR)
    d.rectangle([0, H - 180, W, H - 64], fill=BLACK)
    if caption:
        fnt = font(46)
        lines = wrap_text(d, caption, fnt, W - 80)
        y = H - 180 + (116 - len(lines) * 56) // 2
        for i, ln in enumerate(lines):
            text_center(d, W // 2, y + i * 56, ln, fnt, YELLOW_L)
