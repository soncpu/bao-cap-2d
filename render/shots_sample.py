"""Shots A-F of the proven 30s reference-style sample.
Each shot function f(t) -> PIL Image, t in [0, 1] within the shot.
SHOT_MAP maps shot id -> (fn, duration_seconds, camera_center, (zoom0, zoom1))."""
import math
from PIL import Image, ImageDraw
from .palette import *
from .characters import *

# Each shot function f(t) -> PIL Image, t in [0,1] within the shot.
CAPTIONS = {
    "A": "11 giờ đêm. Điện thoại sáng lên.",
    "B": "Một tin nhắn lạ. Việc nhẹ, lương cao.",
    "C": "Một buổi một triệu. Cô tính nhẩm trong đầu.",
    "D": "Một tuần bốn buổi, một tháng mười sáu triệu.",
    "E": "Gấp ba lương quán cà phê.",
    "F": "Đẹp là tiền. Nhưng ảnh chụp xong thuộc về ai?",
}

def shot_A(t):
    img = frame_base()
    d = ImageDraw.Draw(img)
    # night room
    d.rectangle([0, 64, W, H - 180], fill=NIGHT)
    # window with moon (right)
    d.rectangle([700, 180, 1020, 620], fill=(120, 160, 210))
    d.rectangle([700, 180, 1020, 620], outline=(200, 60, 60), width=14)
    d.ellipse([880, 240, 960, 320], fill=(250, 240, 180))
    for (sx, sy) in ((740, 220), (820, 300), (980, 420), (760, 480), (900, 520)):
        d.ellipse([sx - 5, sy - 5, sx + 5, sy + 5], fill=(255, 255, 255))
    # curtains
    d.polygon([(680, 160), (740, 160), (720, 640), (680, 640)], fill=(180, 50, 50))
    d.polygon([(1040, 160), (980, 160), (1000, 640), (1040, 640)], fill=(180, 50, 50))
    # floor
    d.rectangle([0, 1300, W, H - 180], fill=(52, 60, 92))
    # desk (left)
    d.rectangle([90, 1160, 620, 1240], fill=BROWN)
    d.rectangle([130, 1240, 170, 1380], fill=BROWN_D)
    d.rectangle([540, 1240, 580, 1380], fill=BROWN_D)
    # books on desk
    d.rectangle([150, 1100, 260, 1160], fill=RED)
    d.rectangle([270, 1115, 360, 1160], fill=YELLOW)
    # phone glowing on desk (pulsing)
    glow = 0.5 + 0.5 * math.sin(t * math.pi * 4)
    px, py = 470, 1130
    for r, al in ((46, int(30 + 40 * glow)), (26, int(50 + 50 * glow))):
        d.ellipse([px - r, py - r, px + r, py + r], fill=(255, 240, 150))
    d.rounded_rectangle([px - 42, py - 72, px + 42, py + 72], radius=14, fill=(28, 28, 34))
    d.rounded_rectangle([px - 34, py - 64, px + 34, py + 64], radius=10, fill=(190, 230, 255))
    d.text((px - 20, py - 18), "1", font=font(52), fill=RED)
    # bed (left) where the friend sits, leaning in curiously
    d.rounded_rectangle([40, 1500, 470, 1640], radius=18, fill=(120, 70, 40))
    d.rounded_rectangle([60, 1440, 250, 1510], radius=16, fill=(250, 250, 248))
    d.rounded_rectangle([40, 1500, 470, 1560], radius=18, fill=(240, 220, 180))
    fbob = 4 * math.sin(t * math.pi * 2 + 1.0)
    fblink = (t % 0.45) < 0.06 and t > 0.3
    draw_friend_full(d, 255, 1620 + fbob, 0.52, expr="wide", arm="down", blink=fblink)
    # "?" bubble above friend pops in
    if t > 0.55:
        p = ease_out_back((t - 0.55) / 0.25)
        r = int(46 * p)
        if r > 8:
            d.ellipse([330 - r, 1150 - r, 330 + r, 1150 + r], fill=(255, 255, 255),
                      outline=(210, 210, 200), width=3)
            if p > 0.6:
                text_center(d, 330, 1112, "?", font(64), RED)
    # girl standing center-right, slight bob
    bob = 4 * math.sin(t * math.pi * 2)
    blink = (t % 0.5) < 0.06 and t > 0.3
    draw_girl_full(d, 800, 1400 + bob, 0.78, expr="smile", arm="down", outfit="hoodie",
                   blink=blink)
    # "11H ĐÊM" tag
    fnt = font(44)
    d.rounded_rectangle([70, 120, 330, 190], radius=12, fill=YELLOW)
    text_center(d, 200, 128, "11H ĐÊM", fnt, BLACK)
    add_bars_caption(d, CAPTIONS["A"])
    return img

def shot_B(t):
    img = frame_base()
    d = ImageDraw.Draw(img)
    d.rectangle([0, 64, W, H - 180], fill=CREAM)
    # soft circles deco
    d.ellipse([-140, 300, 160, 600], outline=(220, 205, 160), width=10)
    d.ellipse([940, 1100, 1240, 1400], outline=(220, 205, 160), width=10)
    # phone big, slight shake on pop
    shake = 0
    if 0.24 < t < 0.32 or 0.48 < t < 0.56:
        shake = 6 if int(t * 40) % 2 == 0 else -6
    draw_phone(d, W // 2 + shake, 850, 620, 1080)
    # chat bubbles pop in
    fnt = font(46)
    if t > 0.12:
        p = ease_out_back((t - 0.12) / 0.25)
        bw = int(500 * p)
        if bw > 60:
            bx, by = W // 2 - 250, 330
            d.rounded_rectangle([bx, by, bx + bw, by + 120], radius=26, fill=(255, 255, 255),
                                outline=(210, 210, 200), width=3)
            if p > 0.7:
                d.text((bx + 28, by + 34), "Anh Photo:", font=font(40), fill=(120, 120, 120))
                d.text((bx + 28, by + 76), "Em đẹp lắm!", font=fnt, fill=BLACK)
    if t > 0.42:
        p = ease_out_back((t - 0.42) / 0.25)
        bw = int(500 * p)
        if bw > 60:
            bx, by = W // 2 - 250, 560
            d.rounded_rectangle([bx, by, bx + bw, by + 190], radius=26, fill=(220, 245, 200),
                                outline=(170, 200, 150), width=3)
            if p > 0.7:
                lines = ["Chụp một buổi", "một triệu, không", "cần kinh nghiệm!"]
                for i, ln in enumerate(lines):
                    d.text((bx + 28, by + 22 + i * 56), ln, font=fnt, fill=BLACK)
    if t > 0.72:
        p = ease_out_back((t - 0.72) / 0.25)
        bw = int(420 * p)
        if bw > 60:
            bx, by = W // 2 - 250, 830
            d.rounded_rectangle([bx, by, bx + bw, by + 120], radius=26, fill=(255, 255, 255),
                                outline=(210, 210, 200), width=3)
            if p > 0.7:
                d.text((bx + 28, by + 34), "11h đêm mai nhé?", font=fnt, fill=BLACK)
    # friend's warning bubble pops in below the phone
    if t > 0.82:
        p = ease_out_back((t - 0.82) / 0.18)
        bw = int(760 * p)
        if bw > 60:
            bx, by = W // 2 - 380, 1440
            d.rounded_rectangle([bx, by, bx + bw, by + 130], radius=26, fill=(220, 245, 200),
                                outline=(170, 200, 150), width=3)
            if p > 0.7:
                d.text((bx + 30, by + 18), "Bạn thân:", font=font(40), fill=(120, 120, 120))
                d.text((bx + 30, by + 62), "Coi chừng lừa đó!", font=fnt, fill=RED)
            # friend avatar
            d.ellipse([bx - 84, by + 20, bx - 4, by + 100], fill=PINK_FRIEND)
            d.text((bx - 68, by + 34), "BẠN", font=font(30), fill=(255, 255, 255))
    # sender avatar
    d.ellipse([W // 2 - 290, 330, W // 2 - 210, 410], fill=TEAL)
    d.text((W // 2 - 272, 344), "AP", font=font(36), fill=(255, 255, 255))
    add_bars_caption(d, CAPTIONS["B"])
    return img

def shot_C(t):
    img = frame_base()
    d = ImageDraw.Draw(img)
    d.rectangle([0, 64, W, H - 180], fill=CREAM)
    # soft vignette rings
    d.ellipse([-260, 240, 300, 800], outline=(228, 214, 180), width=12)
    d.ellipse([820, 1150, 1340, 1670], outline=(228, 214, 180), width=12)
    # expression timeline: wide (0-0.35) -> blink -> think (0.45-1.0)
    if t < 0.35:
        expr, blink = "wide", False
    elif t < 0.45:
        expr, blink = "wide", True
    else:
        expr, blink = "think", (t % 0.6) < 0.05
    # friend reacts beside her: worried, then angry (warning) from t=0.7
    fexpr = "worried" if t < 0.7 else "angry"
    fblink = (t % 0.55) < 0.05
    # sweat drop slides down from t=0.55 (heroine)
    sweat = None
    if t > 0.55:
        st = (t - 0.55) / 0.45
        sx = 330 + 200
        sy = 700 + 260 * ease_in_out(st)
        sweat = (sx, sy, 255)
    draw_head(d, 330, 880, 1.45, expr=expr, blink=blink, sweat=sweat)
    draw_head(d, 760, 880, 1.45, expr=fexpr, blink=fblink, hair="bob", bow=(120, -120))
    # "?" over heroine, "!" over friend pop in
    if t > 0.6:
        p = ease_out_back((t - 0.6) / 0.25)
        for (mx, txt, col) in ((330, "?", RED), (760, "!", RED)):
            r = int(40 * p)
            if r > 8:
                d.ellipse([mx - r, 560 - r, mx + r, 560 + r], fill=(255, 255, 255),
                          outline=(210, 210, 200), width=3)
                if p > 0.6:
                    text_center(d, mx, 522, txt, font(56), col)
    # red italic headline at TOP pops at t=0.3 (rotate, not shear)
    if t > 0.30:
        p = ease_out_back((t - 0.30) / 0.3)
        fnt = font(88)
        for j, txt in enumerate(("1 TRIỆU", "MỘT BUỔI?")):
            tw = int(d.textlength(txt, font=fnt))
            tmp = Image.new("RGBA", (tw + 60, 120), (0, 0, 0, 0))
            td = ImageDraw.Draw(tmp)
            td.text((30, 8), txt, font=fnt, fill=RED + (255,))
            tmp = tmp.rotate(-6, expand=True, resample=Image.BICUBIC)
            w2 = max(20, int(tmp.width * p))
            h2 = max(10, int(tmp.height * p))
            tmp2 = tmp.resize((w2, h2), Image.LANCZOS)
            img.paste(tmp2, (W // 2 - w2 // 2, 120 + j * 118), tmp2)
    add_bars_caption(d, CAPTIONS["C"])
    return img

def shot_D(t):
    img = frame_base()
    d = ImageDraw.Draw(img)
    d.rectangle([0, 64, W, H - 180], fill=CREAM)
    # money stack icon
    for i, (dx, dy) in enumerate(((0, 0), (30, -14), (60, -28))):
        d.rounded_rectangle([180 + dx, 420 + dy, 360 + dx, 470 + dy], radius=10,
                            fill=(90, 160, 90), outline=(40, 110, 40), width=4)
        d.ellipse([250 + dx, 432 + dy, 290 + dx, 458 + dy], fill=(255, 255, 255))
    # count-up number
    ct = clamp(t / 0.62)
    val = int(1_000_000 + (16_000_000 - 1_000_000) * ease_out_cubic(ct))
    num = f"{val:,}".replace(",", ".")
    fnt = font(150)
    text_center(d, W // 2, 560, num, fnt, YELLOW, stroke=4, stroke_fill=(160, 110, 20))
    text_center(d, W // 2, 740, "ĐỒNG", font(90), YELLOW, stroke=3, stroke_fill=(160, 110, 20))
    # formula line
    if t > 0.62:
        p = ease_out_back((t - 0.62) / 0.2)
        f2 = font(58)
        txt = "1 triệu × 4 buổi × 4 tuần"
        tw = d.textlength(txt, font=f2)
        d.text((W // 2 - tw / 2 * p, 940), txt, font=f2, fill=BLACK)
    # growing bar
    if t > 0.70:
        bt = ease_out_cubic((t - 0.70) / 0.3)
        bh = int(420 * bt)
        d.rounded_rectangle([240, 1420 - bh, 840, 1420], radius=18, fill=RED)
        text_center(d, W // 2, 1440, "16 TRIỆU / THÁNG", font(64), RED)
    # small caption inside scene
    text_center(d, W // 2, 300, "TÍNH NHẨM NHANH:", font(54), (120, 110, 95))
    # two small reactors at the top corners: heroine excited (left), anh photo counting (right)
    bob2 = 6 * math.sin(t * math.pi * 3)
    draw_girl_full(d, 165, 540 + bob2, 0.40, expr="laugh", arm="up", outfit="hoodie")
    draw_man_full(d, 915, 540 - bob2, 0.40, expr="laugh", arm="down")
    # floating coins above heroine + money bag above anh photo pop in
    if t > 0.55:
        p = ease_out_back((t - 0.55) / 0.3)
        for (ccx, ccy) in ((120, 118), (215, 92)):
            r = int(26 * p)
            if r > 6:
                d.ellipse([ccx - r, ccy - r, ccx + r, ccy + r], fill=YELLOW,
                          outline=(160, 110, 20), width=3)
                if p > 0.7:
                    text_center(d, ccx, ccy - 16, "đ", font(34), (160, 110, 20))
        br = int(44 * p)
        if br > 8:
            bx, by = 915, 108
            d.ellipse([bx - br, by - br + 10, bx + br, by + br + 10], fill=(90, 160, 90),
                      outline=(40, 110, 40), width=4)
            d.polygon([(bx - 16, by - br), (bx + 16, by - br), (bx, by - br - 26)], fill=(90, 160, 90))
            if p > 0.7:
                text_center(d, bx, by - 8, "$", font(44), (255, 255, 255))
    add_bars_caption(d, CAPTIONS["D"])
    return img

def shot_E(t):
    img = frame_base()
    d = ImageDraw.Draw(img)
    # left: cafe warm
    d.rectangle([0, 64, W // 2, H - 180], fill=(244, 226, 190))
    # right: studio light
    d.rectangle([W // 2, 64, W, H - 180], fill=(238, 238, 230))
    # divider
    d.rectangle([W // 2 - 6, 64, W // 2 + 6, H - 180], fill=BLACK)
    # left: cafe counter + sign (girls drawn first, counter overlaps their legs)
    d.rounded_rectangle([60, 420, 480, 470], radius=10, fill=(120, 70, 40))
    text_center(d, 270, 428, "QUÁN CÀ PHÊ", font(34), (255, 255, 255))
    draw_girl_full(d, 250, 1000, 0.42, expr="smile", arm="down", outfit="hoodie")
    draw_friend_full(d, 400, 1000, 0.36, expr="smile", arm="down")
    d.rectangle([60, 870, 480, 960], fill=BROWN)
    d.rectangle([90, 960, 130, 1120], fill=BROWN_D)
    d.rectangle([410, 960, 450, 1120], fill=BROWN_D)
    text_center(d, 270, 1240, "NGỒI SAU QUẦY", font(48), BLACK)
    text_center(d, 270, 1320, "5 TRIỆU / THÁNG", font(52), TEAL_D)
    # background customer at a small table, bottom-left
    draw_head(d, 95, 1452, 0.32, expr="smile", hair="short")
    d.rounded_rectangle([40, 1500, 190, 1560], radius=10, fill=BROWN)
    d.ellipse([150, 1472, 176, 1498], fill=(255, 255, 255))
    d.rectangle([156, 1462, 170, 1474], fill=BROWN_D)
    # right: studio ring light + camera
    d.ellipse([700, 300, 940, 540], outline=(60, 60, 60), width=16)
    d.ellipse([748, 348, 892, 492], outline=(200, 200, 190), width=10)
    d.line([820, 540, 820, 700], fill=(60, 60, 60), width=12)
    d.rectangle([760, 700, 880, 780], fill=(60, 60, 60))
    draw_man_full(d, 680, 1180, 0.38, expr="charm", arm="camera")
    draw_girl_full(d, 895, 1180, 0.40, expr="laugh", arm="up", outfit="dress")
    text_center(d, 810, 1240, "ĐI CHỤP ẢNH", font(48), BLACK)
    text_center(d, 810, 1320, "16 TRIỆU / THÁNG", font(52), RED)
    # VS badge
    d.ellipse([W // 2 - 75, 700, W // 2 + 75, 850], fill=RED, outline=(255, 255, 255), width=6)
    text_center(d, W // 2, 716, "VS", font(72), (255, 255, 255))
    # bars at bottom growing (short, below the texts)
    if t > 0.25:
        bt = ease_out_cubic((t - 0.25) / 0.45)
        h1 = int(60 * bt)
        h2 = int(140 * bt)
        d.rectangle([210, 1560 - h1, 370, 1560], fill=TEAL)
        d.rectangle([780, 1560 - h2, 960, 1560], fill=RED)
        text_center(d, 290, 1580, "5TR", font(48), TEAL_D)
        text_center(d, 870, 1580, "16TR", font(48), RED)
    add_bars_caption(d, CAPTIONS["E"])
    return img

def shot_F(t):
    img = frame_base()
    d = ImageDraw.Draw(img)
    d.rectangle([0, 64, W, H - 180], fill=CREAM)
    # warning lines pop in staggered
    lines = [("NHƯNG ẢNH", RED, 110), ("CHỤP XONG", RED, 110), ("THUỘC VỀ AI?", RED, 110)]
    y = 330
    for i, (txt, col, size) in enumerate(lines):
        t0 = i * 0.18
        if t > t0:
            p = ease_out_back((t - t0) / 0.25)
            fnt = font(size)
            tw = d.textlength(txt, font=fnt)
            w2 = int(tw * p)
            if w2 > 20:
                # highlight behind last line sweeps in
                if i == 2 and t > 0.55:
                    ht = ease_out_cubic((t - 0.55) / 0.35)
                    d.rectangle([W // 2 - int(tw / 2 * ht) - 16, y - 8,
                                 W // 2 + int(tw / 2 * ht) + 16, y + size + 14],
                                fill=YELLOW_L)
                d.text((W // 2 - tw / 2, y), txt, font=fnt, fill=col,
                       stroke_width=2, stroke_fill=(120, 20, 20))
            y += size + 46
    # friend's warning bubble pops in above the heads
    if t > 0.78:
        p = ease_out_back((t - 0.78) / 0.22)
        bw = int(430 * p)
        if bw > 60:
            bx, by = 60, 1020
            d.rounded_rectangle([bx, by, bx + bw, by + 110], radius=26, fill=(255, 255, 255),
                                outline=(210, 210, 200), width=3)
            if p > 0.7:
                d.text((bx + 28, by + 30), "Đừng tin hắn!", font=font(52), fill=RED)
    # three heads pop in staggered: friend (angry, pointing) -> heroine (worried) -> anh photo (shifty)
    if t > 0.5:
        p = ease_out_back((t - 0.5) / 0.3)
        s = 0.78 * p
        if s > 0.3:
            draw_head(d, 250, 1420, s, expr="angry", hair="bob", bow=(120, -120))
            # pointing hand from friend toward the scammer
            if t > 0.72:
                d.line([250 + 150 * s, 1420 - 40 * s, 250 + 330 * s, 1420 - 90 * s],
                       fill=SKIN, width=int(26 * s))
                d.ellipse([250 + 310 * s, 1420 - 112 * s, 250 + 356 * s, 1420 - 66 * s], fill=SKIN)
    if t > 0.62:
        p = ease_out_back((t - 0.62) / 0.3)
        s = 0.85 * p
        if s > 0.3:
            sweat = None
            if t > 0.8:
                sweat = (W // 2 + 130 * s, 1330, 255)
            draw_head(d, W // 2, 1400, s, expr="worried", sweat=sweat)
    if t > 0.74:
        p = ease_out_back((t - 0.74) / 0.3)
        s = 0.78 * p
        if s > 0.3:
            sweat = None
            if t > 0.86:
                sweat = (830 + 120 * s, 1330, 255)
            draw_head(d, 830, 1420, s, expr="shifty", sweat=sweat, hair="short", glasses=True)
    add_bars_caption(d, CAPTIONS["F"])
    return img

SHOTS = [
    (shot_A, 0.0, 5.0, (0.55, 0.55), (1.00, 1.07)),
    (shot_B, 5.0, 10.0, (0.5, 0.5), (1.00, 1.00)),
    (shot_C, 10.0, 15.0, (0.5, 0.42), (1.00, 1.12)),
    (shot_D, 15.0, 20.0, (0.5, 0.5), (1.00, 1.00)),
    (shot_E, 20.0, 25.0, (0.5, 0.5), (1.00, 1.00)),
    (shot_F, 25.0, 30.0, (0.5, 0.5), (1.00, 1.00)),
]

SHOT_IDS = ["A", "B", "C", "D", "E", "F"]
SHOT_MAP = {}
for _sid, (_fn, _t0, _t1, _center, _zoom) in zip(SHOT_IDS, SHOTS):
    SHOT_MAP[_sid] = (_fn, _t1 - _t0, _center, _zoom)

