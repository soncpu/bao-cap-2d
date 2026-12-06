"""Canvas, palette, fonts, text + easing helpers (from proven 30s sample)."""
import math
import os
from PIL import ImageFont


W, H = 1080, 1920
FPS = 24

FONT_B = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
FONT_R = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"

# palette (matching reference)
CREAM = (245, 239, 224)
CREAM_D = (238, 228, 203)
NIGHT = (30, 42, 74)
NIGHT_D = (22, 32, 58)
GREEN_BAR = (31, 94, 61)
SKIN = (246, 215, 176)
SKIN_D = (238, 198, 152)
HAIR = (35, 32, 32)
TEAL = (74, 116, 128)
TEAL_D = (56, 92, 102)
WHITE_DRESS = (250, 250, 248)
MAGENTA = (197, 38, 96)
PINK_FRIEND = (214, 88, 150)   # áo bạn thân
PINK_FRIEND_D = (178, 58, 118)
ORANGE = (232, 120, 48)        # nơ tóc bạn thân
PHOTO_SHIRT = (38, 38, 44)    # áo đen anh photo
PHOTO_GRAY = (96, 96, 108)
MUSTARD = (216, 164, 48)
PURPLE_BG = (88, 64, 128)     # áo khách nền quán cà phê
RED = (214, 48, 49)
RED_D = (178, 34, 34)
YELLOW = (232, 180, 60)
YELLOW_L = (255, 214, 64)
BLACK = (20, 20, 20)
BROWN = (146, 96, 60)
BROWN_D = (120, 76, 44)
PINK_BLUSH = (244, 160, 150)
BLUE_PANTS = (52, 68, 96)

# Fallback fonts (GitHub ubuntu runners may not have Noto installed;
# the workflow apt-get installs fonts-noto-core, DejaVu is the last resort).
_FALLBACK_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
_FALLBACK_R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def _font_path(bold):
    for p in ((FONT_B, _FALLBACK_B) if bold else (FONT_R, _FALLBACK_R)):
        if os.path.exists(p):
            return p
    return None

_fonts = {}
def font(size, bold=True):
    key = (size, bold)
    if key not in _fonts:
        path = _font_path(bold)
        _fonts[key] = (ImageFont.truetype(path, size) if path
                       else ImageFont.load_default(size=size))
    return _fonts[key]

def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))

def ease_out_cubic(x):
    x = clamp(x)
    return 1 - (1 - x) ** 3

def ease_out_back(x):
    x = clamp(x)
    c1 = 1.70158
    c3 = c1 + 1
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2

def ease_in_out(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)

def wrap_text(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def text_center(d, cx, y, text, fnt, fill, stroke=0, stroke_fill=None):
    w = d.textlength(text, font=fnt)
    d.text((cx - w / 2, y), text, font=fnt, fill=fill,
           stroke_width=stroke, stroke_fill=stroke_fill or fill)
    return w

def text_block_center(d, cx, y, lines, fnt, fill, leading=None):
    if leading is None:
        leading = int(fnt.size * 1.25)
    for i, ln in enumerate(lines):
        text_center(d, cx, y + i * leading, ln, fnt, fill)
    return y + len(lines) * leading

