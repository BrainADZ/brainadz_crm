from pathlib import Path
from zipfile import ZipFile
from io import BytesIO
from docx import Document
from docx.oxml.ns import qn
from PIL import Image, ImageDraw, ImageFont

root = Path.cwd()
file = root / "outputs" / "BrainADZ CRM Product Overview.docx"
doc = Document(file)
base = root / "tmp" / "crm-product-doc" / "render"
base.mkdir(exist_ok=True)
with ZipFile(file) as archive:
    assert archive.testzip() is None
    logo_path = next(n for n in archive.namelist() if n.startswith("word/media/"))
    logo = Image.open(BytesIO(archive.read(logo_path))).convert("RGBA")
assert len(doc.inline_shapes) == 1
assert len([p for p in doc.paragraphs if p.style.name == "Heading 2"]) == 11
assert len([p for p in doc.paragraphs if p.style.name == "List Bullet"]) == 23

scale = 1.66
section = doc.sections[0]
points = lambda length: round(length.pt * scale)
width, height = points(section.page_width), points(section.page_height)
left, right = points(section.left_margin), width - points(section.right_margin)
top = points(section.top_margin)
page = 0

def new_page():
    canvas = Image.new("RGB", (width, height), "white")
    return canvas, ImageDraw.Draw(canvas), top

def font(size, bold=False):
    return ImageFont.truetype("C:/Windows/Fonts/" + ("calibrib.ttf" if bold else "calibri.ttf"), size)

def save():
    assert y < height - points(section.bottom_margin), (page, y, height)
    d.text((right, height - 55), f"BrainADZ CRM  /  {page}", font=font(15), fill="#485A71", anchor="ra")
    canvas.save(base / f"page-{page}.png")
    print(f"Page {page} approximate body height check passed at {y} of {height} px")

canvas, d, y = new_page()
page = 1
last_after = 0
for p in doc.paragraphs:
    if p.paragraph_format.page_break_before:
        save()
        canvas, d, y = new_page()
        page += 1
        last_after = 0
    st = p.style
    fmt = st.paragraph_format
    before = points(fmt.space_before)
    after = points(fmt.space_after)
    y += max(last_after, before)
    last_after = after
    if st.name == "Brand":
        inline = doc.inline_shapes[0]
        logo_sized = logo.resize((points(inline.width), points(inline.height)), Image.Resampling.LANCZOS)
        canvas.paste(logo_sized, (left, y), logo_sized)
        y += points(inline.height)
        continue
    size = points(st.font.size)
    advance = round(size * 1.17 * fmt.line_spacing)
    color = "#" + str(st.font.color.rgb)
    bullet = st.name == "List Bullet"
    indent = 30 if bullet else 0
    x = left + indent
    if bullet:
        d.text((left + 9, y), "•", font=font(size), fill=color)
    for run in p.runs:
        f = font(size, run.bold or st.font.bold)
        for word in run.text.split(" "):
            if not word:
                continue
            word_width = d.textlength(word, font=f)
            if x + word_width > right and x > left + indent:
                y += advance
                x = left + indent
            d.text((x, y), word, font=f, fill=color)
            x += word_width + d.textlength(" ", font=f)
    y += advance
save()
assert page == 3


