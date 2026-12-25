import sys
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageEnhance
voy, hd_charm, hd_list, out = sys.argv[1:5]
W = 1800
font = ImageFont.load_default(size=26); small = ImageFont.load_default(size=21)
v = Image.open(voy).convert("RGB")
parts = [ImageEnhance.Contrast(v.crop(b)).enhance(1.6) for b in ((600, 352, 1600, 442), (1500, 352, 2500, 442))]
parts = [p.resize((W, int(p.height * W / p.width)), Image.LANCZOS) for p in parts]
h1 = Image.open(hd_charm).convert("RGB").crop((0, 350, 920, 680))
h1 = h1.resize((W, int(h1.height * W / h1.width)), Image.LANCZOS)
h2 = Image.open(hd_list).convert("RGB").crop((0, 225, 920, 700))
h2 = h2.resize((W, int(h2.height * W / h2.width)), Image.LANCZOS)
rows = [
 ("Voynich manuscript, last page (f116v), second line of the marginal writing. Yale, Beinecke MS 408.", None),
 (None, parts[0]), (None, parts[1]),
 ("Usual reading:  + anchiton oladabas + multos + te + tar cere + portas +", "s"),
 ("Heidelberg, Cod. Pal. germ. 229, f. 79v (household book, Regensburg, early 1500s). Heidelberg University Library, public domain.", None),
 (None, h1),
 ("My reading:  Ut nunquam captivaris ... porta tecum in annulo hoc nomen Anthionadabas /", "s"),
 ("Anthionadabas multas de carcere portas / A quo portatur invictus esse probatur", "s"),
 ("Same page, last entry: the name again, in a list of holy names separated by red crosses (... + Adonay + Antio-nadabas +)", None),
 (None, h2),
]
H = sum((r[1].height + 10) if isinstance(r[1], Image.Image) else 44 for r in rows) + 20
sheet = Image.new("RGB", (W + 40, H), "white"); d = ImageDraw.Draw(sheet); y = 12
for text, item in rows:
    if isinstance(item, Image.Image):
        sheet.paste(item, (20, y)); y += item.height + 10
    else:
        d.text((20, y + 6), text, fill=(0, 0, 0) if item is None else (120, 30, 30), font=font if item is None else small); y += 44
sheet.save(out, quality=88); print(sheet.size)
