"""Gambar pratinjau tautan (Open Graph) 1200×630 untuk beranda & halaman tanpa foto sendiri.
Jalankan ulang bila foto/logo berganti: python3 _alat/og.py  ->  assets/img/og-jelajah-klamono.jpg"""
import os
from PIL import Image, ImageDraw, ImageFont

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W, H = 1200, 630
FONT = '/usr/share/fonts/opentype/inter/'

foto = Image.open(os.path.join(R, 'assets/img/foto/hutan-klawosom.jpg')).convert('RGB')
s = max(W / foto.width, H / foto.height)
foto = foto.resize((round(foto.width * s), round(foto.height * s)), Image.LANCZOS)
x0, y0 = (foto.width - W) // 2, (foto.height - H) // 2
im = foto.crop((x0, y0, x0 + W, y0 + H))

# gradasi hijau hutan dari kiri supaya teks terbaca
g = Image.new('L', (W, 1))
for x in range(W): g.putpixel((x, 0), int(248 * max(0, 1 - x / (W * .95)) ** .8))
lapis = Image.new('RGB', (W, H), (16, 33, 21))
im = Image.composite(lapis, im, g.resize((W, H)))

d = ImageDraw.Draw(im)
logo = Image.open(os.path.join(R, 'logo-512.png')).convert('RGBA').resize((96, 96), Image.LANCZOS)
im.paste(logo, (72, 96), logo)
judul = ImageFont.truetype(FONT + 'InterDisplay-Bold.otf', 88)
sub = ImageFont.truetype(FONT + 'Inter-Medium.otf', 32) if os.path.exists(FONT + 'Inter-Medium.otf') else ImageFont.truetype(FONT + 'InterDisplay-Medium.otf', 32)
kecil = ImageFont.truetype(FONT + 'Inter-Bold.otf', 24)
d.text((72, 236), 'Jelajah Klamono', font=judul, fill=(241, 246, 228))
d.text((72, 352), 'Wisata kampung & tanaman obat Suku Moi', font=sub, fill=(214, 228, 186))
d.text((72, 396), 'Distrik Klamono, Sorong, Papua Barat Daya', font=sub, fill=(214, 228, 186))
d.rounded_rectangle((72, 486, 72 + d.textlength('jelajahklamono.com', font=kecil) + 40, 534), radius=24, fill=(182, 209, 103))
d.text((92, 495), 'jelajahklamono.com', font=kecil, fill=(20, 40, 26))
out = os.path.join(R, 'assets/img/og-jelajah-klamono.jpg')
im.save(out, quality=86)
assert Image.open(out).size == (W, H)
print(out)
