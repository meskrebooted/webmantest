from PIL import Image, ImageDraw
import math

S = 1024  # disegno grande, poi riduco

BG = (16, 19, 26)
SYM = {
    "tri": (84, 209, 127),
    "cir": (255, 107, 107),
    "cro": (90, 169, 255),
    "squ": (255, 134, 200),
}


def lerp(a, b, t):
    return tuple(int(round(a[i] + (b[i] - a[i]) * t)) for i in range(3))


def make(maskable=False):
    img = Image.new("RGB", (S, S), BG)
    d = ImageDraw.Draw(img)

    # alone blu in alto
    for y in range(S):
        t = y / (S - 1)
        col = lerp((28, 42, 66), (11, 14, 20), min(1.0, t * 1.25))
        d.line([(0, y), (S, y)], fill=col)

    cx, cy = S / 2, S / 2
    scale = 0.78 if maskable else 0.94

    # anello sottile
    r = S * 0.34 * scale
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(52, 74, 110), width=int(S * 0.006))

    # posizioni a rombo: triangolo sopra, cerchio destra, croce sotto, quadrato sinistra
    off = S * 0.185 * scale
    size = S * 0.115 * scale
    lw = int(S * 0.022 * scale)

    def triangle(x, y, s, col):
        pts = [(x, y - s), (x - s * 0.92, y + s * 0.75), (x + s * 0.92, y + s * 0.75)]
        d.polygon(pts, outline=col, width=lw)

    def circle(x, y, s, col):
        d.ellipse([x - s, y - s, x + s, y + s], outline=col, width=lw)

    def cross(x, y, s, col):
        k = s * 0.72
        d.line([(x - k, y - k), (x + k, y + k)], fill=col, width=lw)
        d.line([(x - k, y + k), (x + k, y - k)], fill=col, width=lw)

    def square(x, y, s, col):
        k = s * 0.8
        d.rectangle([x - k, y - k, x + k, y + k], outline=col, width=lw)

    triangle(cx, cy - off, size, SYM["tri"])
    circle(cx + off, cy, size * 0.95, SYM["cir"])
    cross(cx, cy + off, size, SYM["cro"])
    square(cx - off, cy, size * 0.95, SYM["squ"])

    return img


def save(img, path, size):
    small = img.resize((size, size), Image.LANCZOS).convert(
        "P", palette=Image.ADAPTIVE, colors=16
    )
    small.save(path, "PNG", optimize=True)


full = make(maskable=False)
save(full, "icon-512.png", 512)
save(full, "icon-192.png", 192)
save(make(maskable=True), "icon-512-maskable.png", 512)
print("icone ok")
