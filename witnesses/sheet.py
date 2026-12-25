"""Build witnesses.jpg from the saved crops. Run from the project root: python witnesses/sheet.py"""
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
W = 1800
big, small = ImageFont.load_default(size=26), ImageFont.load_default(size=22)
def fit(im): return im.resize((W, round(im.height * W / im.width)), Image.LANCZOS)
v = Image.open("marginalia/f116v-yale.jpg").convert("RGB")
voy = [fit(ImageEnhance.Contrast(v.crop(b)).enhance(1.5)) for b in ((600, 335, 1600, 455), (1500, 335, 2500, 455))]
L = Image.open("witnesses/kassel-7v-left.jpg").convert("RGB").crop((12, 245, 1012, 523))
R = Image.open("witnesses/kassel-7v-right.jpg").convert("RGB").crop((12, 245, 1012, 523))
# left crop starts at x=1300 and right at x=2750 of the scan, 1.5 scan px per crop px: overlap 33 px
k = Image.new("RGB", (1967, 278)); k.paste(L, (0, 0)); k.paste(R, (967, 0))
hd = fit(Image.open("charm_check/heidelberg-79v-charm.jpg").convert("RGB").crop((40, 425, 920, 670)))
rows = [("Voynich manuscript, last page (f116v), line 2. Yale, Beinecke MS 408.", big), *voy,
        ("anchiton oladabas + multos + te + tar cere + portas +", small),
        ("Kassel, 4° Ms. med. 10, f. 7v. North Germany, 1401-1425 (catalogue date). Kassel University Library, public domain.", big), fit(k),
        ("Si quis hec nomina secum portaverit, invictus permanebit + archia + nadabas + etiam non potest detineri in carcere", small),
        ("Heidelberg, Cod. Pal. germ. 229, f. 79v. Regensburg, 1500-1525. Heidelberg University Library, public domain.", big), hd,
        ("... hoc nomen Anthionadabas / Anthionadabas multas de carcere portas / A quo portatur invictus esse probatur", small),
        ("Berlin, Ms. theol. lat. fol. 311, f. 124v (I found no photograph online; text as printed in Rose's catalogue, no. 829):", big),
        ("+ Anthiona dabas + multas d' portas +   + A quo portatur + evictus esse probatur +", small)]
H = 24 + sum(r.height + 12 if isinstance(r, Image.Image) else 44 for r in rows)
s = Image.new("RGB", (W + 40, H), "white"); d = ImageDraw.Draw(s); y = 12
for r in rows:
    if isinstance(r, Image.Image): s.paste(r, (20, y)); y += r.height + 12
    else: d.text((20, y + 6), r[0], font=r[1], fill="black" if r[1] is big else (120, 30, 30)); y += 44
s.save("witnesses/witnesses.jpg", quality=88); print(s.size)
