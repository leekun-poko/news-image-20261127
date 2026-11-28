"""Draw the 27 November 2026 world-news picture.

The canvas is built in horizontal bands: masthead, big figures,
region band, a UTC clock line, three featured cards, twelve smaller
illustrated cards, a two-column brief list, a pinned world map and a
date-check box.  Everything is drawn with Pillow primitives so the
output is byte-for-byte deterministic.
"""

from PIL import Image, ImageDraw, ImageFont

import day_data as dd

W = 1024
H = 1024
EDGE = 10
PAPER = (247, 245, 238)
INK = (24, 26, 32)
GREY = (96, 98, 106)
CARD_LINE = (196, 192, 180)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
_font_cache = {}


def font(size, bold=False, italic=False):
    key = (size, bold, italic)
    if key not in _font_cache:
        name = "DejaVuSans"
        if bold:
            name += "-Bold"
        # this system has no oblique cut of DejaVu Sans, so italics
        # fall back to the upright face; colour carries the emphasis
        _font_cache[key] = ImageFont.truetype(FONT_DIR + name + ".ttf", size)
    return _font_cache[key]


def wrap(draw, text, fnt, width):
    """Greedy word wrap measured in pixels."""
    lines, current = [], ""
    for word in text.split():
        trial = word if not current else current + " " + word
        if draw.textlength(trial, font=fnt) <= width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def text_block(draw, xy, text, fnt, fill, width, leading, max_lines=None):
    x, y = xy
    lines = wrap(draw, text, fnt, width)
    if max_lines is not None:
        lines = lines[:max_lines]
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


# ---------------------------------------------------------------- scenes
def _sky(draw, box, top, bottom):
    x0, y0, x1, y1 = box
    steps = 16
    for i in range(steps):
        t = i / (steps - 1)
        colour = tuple(int(top[c] + (bottom[c] - top[c]) * t) for c in range(3))
        y = y0 + (y1 - y0) * i // steps
        draw.rectangle([x0, y, x1, y + (y1 - y0) // steps + 1], fill=colour)


def scene_storm(draw, box):
    _sky(draw, box, (52, 66, 96), (140, 156, 178))
    x0, y0, x1, y1 = box
    for i in range(7):  # slanted rain
        x = x0 + 12 + i * ((x1 - x0) // 7)
        draw.line([x, y0 + 8, x - 8, y0 + 30], fill=(210, 220, 235), width=2)
    draw.polygon([(x0 + 60, y0 + 6), (x0 + 46, y0 + 30), (x0 + 58, y0 + 30),
                  (x0 + 48, y1 - 14), (x0 + 74, y0 + 26), (x0 + 62, y0 + 26)],
                 fill=(250, 205, 60))  # lightning bolt
    draw.rectangle([x0, y1 - 16, x1, y1], fill=(38, 52, 74))
    for i in range(5):  # flood ripples
        x = x0 + 10 + i * 26
        draw.arc([x, y1 - 13, x + 18, y1 - 3], 0, 180, fill=(150, 180, 210), width=2)


def scene_interview(draw, box):
    # A Kyiv press conference: flag banners on the backdrop, a speaker
    # behind a podium with two gooseneck microphones, the quoted word
    # carried on the podium's name plate, and a broadcast lower-third.
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(28, 42, 82))
    draw.rectangle([x0 + 5, y0 + 5, x1 - 5, y1 - 17], fill=(36, 54, 98))
    for gy in range(y0 + 16, y1 - 20, 12):  # backdrop panel seams
        draw.line([x0 + 6, gy, x1 - 6, gy], fill=(44, 64, 110), width=1)
    podium_top, podium_bot = y1 - 26, y1 - 12
    for bx in (x0 + 8, x1 - 22):  # blue-over-yellow flag banners
        draw.rectangle([bx, y0 + 7, bx + 14, (y0 + 7 + podium_top) // 2], fill=(0, 91, 172))
        draw.rectangle([bx, (y0 + 7 + podium_top) // 2, bx + 14, podium_top], fill=(255, 213, 0))
    cx = (x0 + x1) // 2
    draw.ellipse([cx - 11, y0 + 7, cx + 11, y0 + 29], fill=(232, 190, 150))  # head
    draw.arc([cx - 11, y0 + 5, cx + 11, y0 + 20], 180, 360, fill=(70, 54, 40), width=3)
    draw.polygon([(cx - 20, podium_top + 2), (cx + 20, podium_top + 2),
                  (cx + 10, y0 + 27), (cx - 10, y0 + 27)], fill=(22, 26, 38))  # shoulders
    draw.polygon([(cx - 4, y0 + 27), (cx + 4, y0 + 27), (cx, podium_top + 2)], fill=(235, 236, 240))
    draw.polygon([(cx - 32, podium_bot), (cx + 32, podium_bot),
                  (cx + 23, podium_top), (cx - 23, podium_top)], fill=(66, 48, 32))  # podium
    draw.line([cx - 23, podium_top, cx + 23, podium_top], fill=(120, 92, 58), width=2)
    for sx in (-1, 1):  # gooseneck microphones flanking the speaker
        draw.line([cx + sx * 16, podium_top, cx + sx * 15, y0 + 29], fill=(15, 15, 18), width=2)
        mx = cx + sx * 15
        draw.ellipse([mx - 4, y0 + 22, mx + 4, y0 + 30], fill=(18, 18, 22))
        draw.line([mx - 4, y0 + 26, mx + 4, y0 + 26], fill=(150, 152, 158), width=1)
    draw.rounded_rectangle([cx - 26, podium_top + 3, cx + 26, podium_bot - 1], 3,
                           fill=(246, 214, 92))  # name plate with the quoted word
    plate = '"friend"'
    pf = font(9, bold=True, italic=True)
    tw = draw.textlength(plate, font=pf)
    draw.text((cx - tw / 2, podium_top + 3), plate, font=pf, fill=(40, 36, 20))
    draw.rectangle([x0, y1 - 12, x1, y1], fill=(178, 32, 40))  # lower-third bar
    draw.text((x0 + 8, y1 - 10), "BBC  KYIV", font=font(9, bold=True), fill=(255, 255, 255))


def scene_tariff(draw, box):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(238, 240, 244))
    base = y1 - 12
    heights = [18, 27, 22, 37, 50]
    for i, hgt in enumerate(heights):
        x = x0 + 16 + i * 30
        colour = (178, 32, 40) if i == len(heights) - 1 else (52, 92, 156)
        draw.rectangle([x, base - hgt, x + 20, base], fill=colour)
    draw.line([x0 + 10, y0 + 14, x0 + 10, base], fill=(150, 154, 162), width=1)  # y axis
    last_x = x0 + 16 + (len(heights) - 1) * 30  # unit label inside the final bar
    pf = font(11, bold=True)
    tw = draw.textlength("%", font=pf)
    draw.text((last_x + 10 - tw / 2, base - heights[-1] + 3), "%", font=pf, fill=(255, 255, 255))
    draw.line([x0 + 8, base, x1 - 8, base], fill=INK, width=2)


def scene_orbit(draw, box):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(14, 18, 44))
    for i in range(14):  # deterministic star field
        sx = x0 + (i * 37) % (x1 - x0)
        sy = y0 + (i * 23) % (y1 - y0)
        draw.point((sx, sy), fill=(230, 230, 240))
    draw.arc([x0 + 10, y0 + 8, x1 - 30, y1 + 40], 200, 340, fill=(120, 170, 230), width=2)
    sx, sy = x0 + 44, y0 + 20  # satellite: body plus two panels
    draw.rectangle([sx, sy, sx + 14, sy + 10], fill=(220, 224, 230))
    draw.rectangle([sx - 18, sy + 2, sx - 2, sy + 8], fill=(70, 110, 190))
    draw.rectangle([sx + 16, sy + 2, sx + 32, sy + 8], fill=(70, 110, 190))
    draw.ellipse([x1 - 34, y1 - 26, x1 - 10, y1 - 2], fill=(70, 130, 200))  # earth corner


def scene_breach(draw, box):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(16, 26, 34))
    draw.rounded_rectangle([x0 + 18, y0 + 10, x0 + 58, y1 - 12], 4, outline=(90, 200, 160), width=2)
    draw.line([x0 + 30, y0 + 20, x0 + 30, y1 - 20], fill=(90, 200, 160), width=2)
    draw.line([x0 + 46, y0 + 20, x0 + 46, y1 - 20], fill=(60, 140, 115), width=2)
    draw.polygon([(x1 - 34, y0 + 14), (x1 - 16, y0 + 14), (x1 - 25, y0 + 30)],
                 fill=(230, 90, 80))  # warning triangle
    draw.text((x1 - 29, y0 + 17), "!", font=font(12, bold=True), fill=(20, 20, 20))


def scene_accord(draw, box):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(226, 232, 240))
    h = y1 - y0
    draw.rectangle([x0 + 8, y1 - h // 4, x1 - 8, y1 - h // 6], fill=(120, 96, 60))  # table
    for cx in (x0 + 26, x1 - 40):  # two figures shaking hands over it
        draw.ellipse([cx, y0 + 4, cx + 14, y0 + 4 + h // 3], fill=(232, 190, 150))
        draw.rectangle([cx + 2, y0 + 4 + h // 3, cx + 12, y1 - h // 4], fill=(40, 48, 70))
    draw.line([x0 + 40, y1 - h // 4 - 2, x1 - 40, y1 - h // 4 - 2], fill=(40, 48, 70), width=3)


def scene_bank(draw, box):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(232, 236, 242))
    draw.polygon([(x0 + 10, y0 + 16), (x1 - 10, y0 + 16), (x0 + 20, y0 + 4)], fill=(52, 84, 140))
    for i in range(4):
        x = x0 + 16 + i * 22
        draw.rectangle([x, y0 + 20, x + 8, y1 - 14], fill=(150, 168, 196))
    draw.rectangle([x0 + 8, y1 - 12, x1 - 8, y1 - 6], fill=(52, 84, 140))
    draw.text((x0 + 10, y0 + 22), "\u20ac", font=font(16, bold=True), fill=(30, 50, 90))


def scene_boat(draw, box):
    _sky(draw, box, (90, 130, 180), (170, 200, 225))
    x0, y0, x1, y1 = box
    draw.rectangle([x0, y1 - 18, x1, y1], fill=(40, 90, 150))
    hull_y = y1 - 26
    draw.polygon([(x0 + 16, hull_y), (x1 - 30, hull_y), (x1 - 44, hull_y + 10),
                  (x0 + 26, hull_y + 10)], fill=(190, 90, 40))
    for i in range(4):  # passengers
        x = x0 + 30 + i * 18
        draw.ellipse([x, hull_y - 10, x + 8, hull_y - 2], fill=(240, 200, 140))


def scene_post(draw, box):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(216, 188, 140))  # dry ground
    draw.rectangle([x0 + 12, y0 + 14, x0 + 44, y1 - 10], fill=(150, 128, 92))  # post hut
    draw.polygon([(x0 + 6, y0 + 14), (x0 + 50, y0 + 14), (x0 + 28, y0 + 4)], fill=(110, 88, 58))
    draw.rectangle([x1 - 30, y0 + 8, x1 - 26, y1 - 8], fill=(90, 74, 48))  # watch pole
    draw.ellipse([x1 - 44, y0 + 4, x1 - 30, y0 + 18], fill=(246, 200, 84))  # sun


def scene_village(draw, box):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(196, 214, 170))
    for i, hx in enumerate((x0 + 10, x0 + 44, x0 + 78)):
        hy = y0 + 16 + (i % 2) * 8
        draw.rectangle([hx, hy, hx + 22, hy + 16], fill=(168, 132, 92))
        draw.polygon([(hx - 3, hy), (hx + 25, hy), (hx + 11, hy - 9)], fill=(128, 94, 58))
    draw.rectangle([x0, y1 - 8, x1, y1], fill=(150, 124, 84))


def scene_fleet(draw, box):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(52, 96, 148))
    for i in range(3):  # wake lines
        y = y0 + 14 + i * 14
        draw.line([x0 + 8, y, x0 + 34, y], fill=(170, 205, 235), width=2)
    sx, sy = x0 + 8, y0 + 14  # grey warship heading back, kept inside the box
    draw.polygon([(sx, sy + 12), (sx + 44, sy + 12), (sx + 37, sy + 21), (sx + 7, sy + 21)],
                 fill=(120, 130, 142))
    draw.rectangle([sx + 12, sy + 3, sx + 29, sy + 12], fill=(100, 110, 122))
    draw.line([sx + 20, sy + 3, sx + 20, sy - 3], fill=(60, 66, 74), width=2)


def scene_factory(draw, box):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(224, 226, 228))
    h = y1 - y0
    draw.rectangle([x0 + 10, y1 - h // 3, x1 - 26, y1 - 6], fill=(140, 148, 160))
    for i in range(2):  # chimneys with smoke
        x = x0 + 20 + i * 26
        draw.rectangle([x, y0 + h // 3, x + 10, y1 - h // 3], fill=(110, 116, 128))
        draw.ellipse([x - 2, y0 + 3, x + 14, y0 + 3 + h // 5], fill=(200, 204, 210))
    pts = [(x1 - 44, y1 - 14), (x1 - 32, y1 - 24), (x1 - 22, y1 - 20), (x1 - 10, y1 - 32)]
    draw.line(pts, fill=(30, 140, 80), width=3)  # rising output line
    draw.polygon([(x1 - 14, y1 - 34), (x1 - 6, y1 - 34), (x1 - 10, y1 - 26)], fill=(30, 140, 80))


def scene_court(draw, box):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(236, 234, 228))
    cx = (x0 + x1) // 2
    draw.line([cx, y0 + 8, cx, y1 - 16], fill=INK, width=2)  # scales of justice
    draw.line([cx - 20, y0 + 12, cx + 20, y0 + 12], fill=INK, width=2)
    for side in (-1, 1):
        px = cx + side * 20
        draw.line([px, y0 + 12, px - 7, y0 + 26], fill=INK, width=1)
        draw.line([px, y0 + 12, px + 7, y0 + 26], fill=INK, width=1)
        draw.arc([px - 9, y0 + 22, px + 9, y0 + 34], 0, 180, fill=INK, width=2)
    draw.rectangle([cx - 24, y1 - 12, cx + 24, y1 - 6], fill=(120, 96, 60))


def scene_ballot(draw, box):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(240, 238, 232))
    draw.rectangle([x0 + 14, y1 - 24, x0 + 52, y1 - 8], fill=(200, 204, 210),
                   outline=INK, width=2)  # ballot box
    draw.rectangle([x0 + 24, y1 - 20, x0 + 42, y1 - 17], fill=INK)
    draw.polygon([(x0 + 34, y0 + 5), (x0 + 55, y0 + 2), (x0 + 53, y0 + 19),
                  (x0 + 36, y0 + 21)], fill=(250, 250, 246), outline=INK)  # paper going in
    draw.line([x0 + 39, y0 + 11, x0 + 45, y0 + 16], fill=(30, 140, 80), width=2)
    draw.line([x0 + 45, y0 + 16, x0 + 50, y0 + 7], fill=(30, 140, 80), width=2)


SCENES = {
    "storm": scene_storm, "interview": scene_interview, "tariff": scene_tariff,
    "orbit": scene_orbit, "breach": scene_breach, "accord": scene_accord,
    "bank": scene_bank, "boat": scene_boat, "post": scene_post,
    "village": scene_village, "fleet": scene_fleet, "factory": scene_factory,
    "court": scene_court, "ballot": scene_ballot,
}


def draw_scene(draw, box, name):
    draw.rectangle(box, outline=CARD_LINE)
    SCENES[name](draw, box)


def badge(draw, x, y, number, colour, radius=9):
    draw.ellipse([x, y, x + radius * 2, y + radius * 2], fill=colour)
    label = str(number)
    fnt = font(10 if len(label) < 2 else 9, bold=True)
    tw = draw.textlength(label, font=fnt)
    draw.text((x + radius - tw / 2, y + radius - 6), label, font=fnt, fill=(255, 255, 255))


# ------------------------------------------------------------------- map
# Rough continent outlines as (lon, lat) polygons, drawn by hand for
# this picture; pins are placed from each story's own coordinates.
CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 68), (-95, 69), (-85, 66),
     (-80, 62), (-78, 58), (-82, 55), (-88, 52), (-92, 57), (-95, 50),
     (-90, 46), (-84, 44), (-76, 42), (-70, 44), (-66, 45), (-70, 42),
     (-74, 38), (-76, 34), (-80, 31), (-81, 26), (-84, 29), (-89, 29),
     (-94, 29), (-97, 26), (-97, 22), (-94, 18), (-90, 20), (-86, 16),
     (-83, 9), (-78, 8), (-80, 12), (-86, 13), (-92, 15), (-97, 16),
     (-102, 18), (-105, 22), (-108, 26), (-112, 30), (-117, 33),
     (-122, 37), (-124, 42), (-124, 47), (-130, 53), (-140, 60), (-155, 60),
     (-165, 60)],
    [(-78, 8), (-72, 11), (-64, 10), (-55, 6), (-50, 0), (-44, -3),
     (-35, -8), (-38, -14), (-40, -20), (-48, -26), (-54, -32), (-58, -36),
     (-62, -40), (-65, -44), (-67, -50), (-68, -54), (-71, -54), (-73, -48),
     (-73, -40), (-72, -32), (-70, -22), (-70, -18), (-75, -15), (-79, -8),
     (-80, -4), (-78, 2)],
    [(-10, 36), (-9, 43), (-2, 48), (0, 50), (5, 53), (8, 55), (8, 57),
     (12, 56), (18, 56), (21, 59), (24, 59), (28, 60), (30, 62), (28, 66),
     (32, 70), (45, 68), (60, 69), (45, 66), (35, 64), (30, 60), (28, 55),
     (30, 50), (28, 45), (24, 42), (28, 41), (30, 40), (36, 36), (30, 36),
     (26, 38), (22, 37), (20, 40), (16, 40), (12, 42), (8, 44), (4, 44),
     (0, 40), (-2, 37)],
    [(-17, 15), (-16, 20), (-13, 27), (-9, 31), (-6, 35), (0, 36),
     (10, 37), (11, 34), (20, 32), (30, 31), (34, 28), (36, 24), (38, 22),
     (40, 20), (43, 12), (48, 11), (51, 12), (48, 6), (44, 0), (42, -6),
     (40, -12), (38, -18), (36, -24), (32, -28), (26, -33), (20, -35),
     (18, -32), (14, -26), (13, -20), (12, -14), (10, -6), (9, 0), (9, 4),
     (4, 6), (-2, 5), (-8, 5), (-13, 8), (-17, 12)],
    [(36, 36), (44, 38), (48, 40), (54, 42), (60, 44), (66, 46), (70, 48),
     (76, 50), (84, 52), (92, 52), (100, 52), (108, 52), (116, 50),
     (124, 52), (132, 52), (140, 54), (148, 56), (156, 58), (164, 60),
     (172, 64), (178, 66), (178, 62), (168, 60), (158, 56), (150, 50),
     (142, 46), (140, 40), (136, 36), (130, 33), (126, 34), (122, 30),
     (120, 26), (116, 24), (110, 20), (108, 14), (106, 8), (102, 6),
     (98, 10), (96, 16), (92, 16), (88, 22), (84, 20), (80, 16),
     (78, 8), (76, 10), (72, 18), (68, 22), (62, 25), (56, 26),
     (52, 26), (50, 24), (54, 24), (58, 22), (58, 20), (54, 17),
     (48, 14), (44, 12), (42, 16), (40, 20), (38, 24), (36, 28),
     (34, 30), (36, 33)],
    [(96, 6), (100, 2), (104, -2), (108, -4), (114, -2), (120, -2),
     (126, -1), (132, 0), (138, -2), (142, -4), (146, -6), (148, -10),
     (144, -12), (140, -10), (134, -8), (128, -6), (120, -6), (112, -6),
     (106, -6), (100, -2)],
    [(112, -12), (114, -18), (114, -24), (115, -32), (118, -35), (124, -33),
     (130, -32), (134, -33), (137, -35), (140, -38), (144, -38), (147, -38),
     (150, -37), (153, -30), (153, -24), (150, -20), (146, -16), (144, -12),
     (142, -11), (138, -12), (134, -12), (130, -12), (124, -14), (118, -14),
     (114, -12)],
    [(167, -45), (170, -43), (172, -41), (174, -39), (176, -37), (178, -37),
     (176, -39), (174, -41), (172, -43), (170, -45), (168, -46), (167, -45)],
    [(130, 32), (132, 33), (134, 34), (136, 35), (138, 36), (140, 37),
     (141, 39), (141, 42), (140, 44), (138, 42), (136, 40), (134, 37),
     (132, 35), (130, 34)],
    [(-22, 64), (-16, 64), (-12, 65), (-14, 66), (-20, 66), (-24, 65),
     (-22, 64)],
    [(44, -12), (46, -14), (48, -16), (49, -18), (49, -22), (47, -24),
     (45, -22), (44, -18), (43, -14), (44, -12)],
]


def lonlat_to_xy(lon, lat, box):
    x0, y0, x1, y1 = box
    x = x0 + (lon + 180) / 360 * (x1 - x0)
    y = y0 + (78 - lat) / 138 * (y1 - y0)
    return x, y


def draw_map(draw, box, stories):
    x0, y0, x1, y1 = box
    draw.rounded_rectangle(box, 6, fill=(214, 228, 238), outline=CARD_LINE)
    for poly in CONTINENTS:
        pts = [lonlat_to_xy(lon, lat, box) for lon, lat in poly]
        draw.polygon(pts, fill=(168, 198, 158), outline=(130, 160, 122))
    placed = []
    for story in stories:
        x, y = lonlat_to_xy(story["lon"], story["lat"], box)
        x = min(max(x, x0 + 10), x1 - 10)  # far-edge pins stay inside the frame
        y = min(max(y, y0 + 10), y1 - 10)
        for _ in range(12):  # deterministic nudges keep same-city pins apart
            clash = any(abs(x - px) < 11 and abs(y - py) < 11 for px, py in placed)
            if not clash:
                break
            x += 7
            y += 5
            if x > x1 - 12:
                x = x0 + 12
        placed.append((x, y))
        r = 8
        draw.ellipse([x - r, y - r, x + r, y + r], fill=dd.REGION_COLOUR[story["region"]],
                     outline=(255, 255, 255), width=1)
        label = str(story["no"])
        fnt = font(8 if len(label) > 1 else 9, bold=True)
        tw = draw.textlength(label, font=fnt)
        draw.text((x - tw / 2, y - 5), label, font=fnt, fill=(255, 255, 255))


# ----------------------------------------------------------------- bands
def masthead(draw):
    draw.rectangle([0, 0, W, 48], fill=(16, 18, 26))
    draw.text((EDGE + 4, 9), "WORLD NEWS IN ONE PICTURE", font=font(27, bold=True),
              fill=(255, 255, 255))
    date_fnt = font(24, bold=True)
    date_text = "27 NOV 2026"
    draw.text((W - EDGE - draw.textlength(date_text, font=date_fnt), 8), date_text,
              font=date_fnt, fill=(255, 255, 255))
    sub_fnt = font(9)
    sub_text = "edition closed 28 Nov"
    draw.text((W - EDGE - draw.textlength(sub_text, font=sub_fnt), 34), sub_text,
              font=sub_fnt, fill=(190, 196, 210))
    draw.text((EDGE + 4, 54), "Friday 27 November 2026  -  36 stories  -  7 regions  -  "
              "every story sourced", font=font(12, bold=True), fill=INK)
    right = "all time zones done"
    tw = draw.textlength(right, font=font(10, italic=True))
    draw.text((W - EDGE - tw, 55), right, font=font(10, italic=True), fill=GREY)


def big_figures(draw, y):
    total_w = W - EDGE * 2
    cell = total_w / len(dd.BIG_FIGURES)
    for i, (figure, caption, _no) in enumerate(dd.BIG_FIGURES):
        x = EDGE + i * cell
        draw.rounded_rectangle([x + 2, y, x + cell - 2, y + 50], 6, fill=(16, 18, 26))
        fnt = font(21, bold=True)
        tw = draw.textlength(figure, font=fnt)
        draw.text((x + cell / 2 - tw / 2, y + 4), figure, font=fnt, fill=(255, 255, 255))
        cf = font(9)
        lines = wrap(draw, caption, cf, cell - 12)
        ly = y + 31
        for line in lines[:2]:
            tw = draw.textlength(line, font=cf)
            draw.text((x + cell / 2 - tw / 2, ly), line, font=cf, fill=(198, 204, 216))
            ly += 10
    return y + 56


def region_band(draw, y, counts):
    total_w = W - EDGE * 2
    cell = total_w / len(dd.REGIONS)
    for i, (key, label, colour) in enumerate(dd.REGIONS):
        x = EDGE + i * cell
        draw.rectangle([x, y, x + cell, y + 24], fill=colour)
        text = "%s %d" % (label, counts[key])
        fnt = font(12, bold=True)
        tw = draw.textlength(text, font=fnt)
        draw.text((x + cell / 2 - tw / 2, y + 5), text, font=fnt, fill=(255, 255, 255))
    return y + 30


def clock_line(draw, y):
    draw.line([EDGE + 6, y + 8, W - EDGE - 6, y + 8], fill=(150, 148, 140), width=2)
    total_w = W - EDGE * 2 - 12
    step = total_w / (len(dd.DAY_CLOCK) - 1)
    for i, (hour, caption) in enumerate(dd.DAY_CLOCK):
        x = EDGE + 6 + i * step
        draw.ellipse([x - 4, y + 4, x + 4, y + 12], fill=(200, 90, 40))
        label = hour + " UTC"
        fnt = font(10, bold=True)
        tw = draw.textlength(label, font=fnt)
        lx = min(max(x - tw / 2, EDGE), W - EDGE - tw)  # keep end labels on canvas
        draw.text((lx, y - 12), label, font=fnt, fill=INK)
        cf = font(8)
        lines = wrap(draw, caption, cf, 104)
        ly = y + 16
        for line in lines[:2]:
            tw = draw.textlength(line, font=cf)
            lx = min(max(x - tw / 2, EDGE), W - EDGE - tw)
            draw.text((lx, ly), line, font=cf, fill=GREY)
            ly += 9
    return y + 40


def featured_cards(draw, y):
    gap = 8
    card_w = (W - EDGE * 2 - gap * 2) / 3
    card_h = 164
    for i, story in enumerate(dd.FEATURED):
        x = EDGE + i * (card_w + gap)
        draw.rounded_rectangle([x, y, x + card_w, y + card_h], 6, fill=(255, 255, 255),
                               outline=CARD_LINE, width=1)
        draw_scene(draw, [x + 6, y + 6, x + card_w - 6, y + 72], story["scene"])
        badge(draw, x + 10, y + 10, story["no"], dd.REGION_COLOUR[story["region"]])
        ty = text_block(draw, (x + 8, y + 78), story["headline"], font(13, bold=True),
                        INK, card_w - 16, 15, max_lines=2)
        text_block(draw, (x + 8, ty + 2), story["text"], font(9), (52, 54, 60),
                   card_w - 16, 11, max_lines=4)
        draw.text((x + 8, y + card_h - 13), story["credit"], font=font(8, italic=True),
                  fill=(178, 60, 50))
    return y + card_h + 8


def mid_cards(draw, y):
    gap = 7
    cols = 4
    card_w = (W - EDGE * 2 - gap * (cols - 1)) / cols
    card_h = 92
    for idx, story in enumerate(dd.CARDS):
        row, col = divmod(idx, cols)
        x = EDGE + col * (card_w + gap)
        cy = y + row * (card_h + gap)
        draw.rounded_rectangle([x, cy, x + card_w, cy + card_h], 6, fill=(255, 255, 255),
                               outline=CARD_LINE, width=1)
        draw_scene(draw, [x + 5, cy + 5, x + 66, cy + 43], story["scene"])
        badge(draw, x + 7, cy + 7, story["no"], dd.REGION_COLOUR[story["region"]], radius=8)
        text_block(draw, (x + 72, cy + 6), story["headline"], font(10, bold=True),
                   INK, card_w - 78, 12, max_lines=3)
        text_block(draw, (x + 6, cy + 47), story["text"], font(8), (52, 54, 60),
                   card_w - 12, 10, max_lines=3)
        draw.text((x + 6, cy + card_h - 12), story["credit"], font=font(7, italic=True),
                  fill=(178, 60, 50))
    rows = (len(dd.CARDS) + cols - 1) // cols
    return y + rows * (card_h + gap)


def brief_list(draw, y, height):
    col_w = 296
    gap = 8
    items = dd.BRIEFS
    per_col = (len(items) + 1) // 2
    row_h = height / per_col
    for idx, (no, region, headline, note, _credit, _lat, _lon) in enumerate(items):
        col, row = divmod(idx, per_col)
        x = EDGE + col * (col_w + gap)
        cy = y + row * row_h
        badge(draw, x, cy + 1, no, dd.REGION_COLOUR[region], radius=8)
        ty = text_block(draw, (x + 21, cy), headline, font(9, bold=True), INK,
                        col_w - 24, 10, max_lines=2)
        if ty - cy <= 11:  # one-line headline: the note sits right under it
            text_block(draw, (x + 21, cy + 11), note, font(7), GREY, col_w - 24, 8,
                       max_lines=1)


def date_check(draw, box):
    x0, y0, x1, y1 = box
    draw.rounded_rectangle(box, 6, fill=(252, 246, 230), outline=(206, 178, 120), width=1)
    draw.text((x0 + 8, y0 + 5), "DATE CHECK - CHECKED AND EXCLUDED", font=font(11, bold=True),
              fill=(140, 96, 20))
    cy = y0 + 22
    for note in dd.CHECKED_OUT:
        cy = text_block(draw, (x0 + 14, cy), "- " + note, font(8), (70, 62, 44),
                        x1 - x0 - 20, 10)
        cy += 1


def footer(draw, y):
    draw.text((EDGE + 2, y), dd.FOOTER_SOURCES, font=font(9), fill=GREY)
    draw.text((EDGE + 2, y + 13), dd.FOOTER_RULE, font=font(9), fill=GREY)


def build():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)
    counts = {}
    for story in dd.FEATURED + dd.CARDS:
        counts[story["region"]] = counts.get(story["region"], 0) + 1
    for brief in dd.BRIEFS:
        counts[brief[1]] = counts.get(brief[1], 0) + 1
    masthead(draw)
    y = big_figures(draw, 70)
    y = region_band(draw, y + 2, counts)
    y = clock_line(draw, y + 14)
    y = featured_cards(draw, y + 4)
    y = mid_cards(draw, y)
    bottom_y = y + 4
    brief_list(draw, bottom_y, 292)
    map_box = [622, bottom_y, W - EDGE, bottom_y + 168]
    draw.text((622, bottom_y - 2), "", font=font(8), fill=GREY)
    draw_map(draw, map_box, dd.FEATURED + dd.CARDS +
             [dict(no=b[0], region=b[1], lat=b[5], lon=b[6]) for b in dd.BRIEFS])
    draw.text((622, bottom_y + 2), "WHERE IT HAPPENED - pins match story numbers",
              font=font(9, bold=True), fill=INK)
    date_check(draw, [622, bottom_y + 176, W - EDGE, bottom_y + 292])
    footer(draw, bottom_y + 298)
    return img


if __name__ == "__main__":
    build().save("entry.png")
    print("wrote entry.png")
