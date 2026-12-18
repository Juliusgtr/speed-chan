"""Ikon Kencang-chan: jarum speedometer pastel. Digambar kode."""
from PIL import Image, ImageDraw, ImageFont
import math
import os

S = 1024
small = Image.new('RGB', (256, 256))
px = small.load()
for y in range(256):
    for x in range(256):
        t = (x + y) / 510
        px[x, y] = (int(255 + (227 - 255) * t), int(214 + (242 - 214) * t),
                    int(232 + (253 - 232) * t))
img = small.resize((S, S)).convert('RGBA')
d = ImageDraw.Draw(img, 'RGBA')
PINK = (255, 95, 162, 255)
PINK_D = (214, 51, 132, 255)
PURPLE = (155, 89, 216, 255)
WHITE = (255, 255, 255, 255)

# lingkaran speedometer
d.ellipse([112, 112, 912, 912], fill=WHITE, outline=PINK, width=34)
cx, cy, r = 512, 540, 300
# busur skala
d.arc([cx - r, cy - r, cx + r, cy + r], start=150, end=390,
      fill=(255, 217, 234, 255), width=56)
d.arc([cx - r, cy - r, cx + r, cy + r], start=150, end=330,
      fill=PINK, width=56)
# titik skala
for i in range(7):
    ang = math.radians(150 + i * 40)
    x = cx + (r - 78) * math.cos(ang)
    y = cy + (r - 78) * math.sin(ang)
    d.ellipse([x - 17, y - 17, x + 17, y + 17], fill=PURPLE)
# jarum menunjuk cepat (kanan atas)
ang = math.radians(-38)
x2 = cx + 255 * math.cos(ang)
y2 = cy + 255 * math.sin(ang)
d.line([(cx, cy), (x2, y2)], fill=PINK_D, width=42)
d.ellipse([cx - 52, cy - 52, cx + 52, cy + 52], fill=PURPLE)
d.ellipse([cx - 24, cy - 24, cx + 24, cy + 24], fill=WHITE)
# garis kecepatan
for yy, x1 in [(790, 330), (850, 390)]:
    d.line([(x1, yy), (x1 + 180, yy)], fill=PINK, width=30)

try:
    f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 110)
    d.text((150, 150), '♪', font=f, fill=PINK, anchor='mm')
    d.text((880, 860), '✦', font=f, fill=PURPLE, anchor='mm')
except Exception:
    pass

for name, size in [('mdpi', 48), ('hdpi', 72), ('xhdpi', 96),
                   ('xxhdpi', 144), ('xxxhdpi', 192)]:
    folder = f'/home/hatch/workspace/kencang-chan/android/res/mipmap-{name}'
    os.makedirs(folder, exist_ok=True)
    # PNG, bukan WebP: launcher Android 7 lama belum tentu bisa ikon WebP.
    # Palet 256 warna supaya tetap ringan seperti WebP.
    img.resize((size, size), Image.LANCZOS).quantize(
        colors=256, method=Image.FASTOCTREE).save(
        f'{folder}/ic_launcher.png', 'PNG', optimize=True)
print('ikon Kencang-chan PNG tersimpan')
