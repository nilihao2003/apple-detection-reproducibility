from pathlib import Path
from PIL import Image, ImageOps, ImageDraw

src = Path("./pred_test_v2")
out = Path("./figure2_final.jpg")

selected = [
    ("dataset2_front_120.jpg", "(a) Normal scene"),
    ("dataset3_front_720.jpg", "(b) Dense fruit scene"),
    ("dataset1_front_1501.jpg", "(c) Partial occlusion"),
    ("dataset2_back_1320.jpg", "(d) Challenging scene"),
]

cell_w, cell_h = 900, 650
label_h = 50
margin = 30
cols = 2
rows = 2

canvas_w = cols * cell_w + (cols + 1) * margin
canvas_h = rows * (cell_h + label_h) + (rows + 1) * margin
canvas = Image.new("RGB", (canvas_w, canvas_h), "white")
draw = ImageDraw.Draw(canvas)

for i, (name, caption) in enumerate(selected):
    f = src / name
    img = Image.open(f).convert("RGB")
    img.thumbnail((cell_w, cell_h))
    frame = Image.new("RGB", (cell_w, cell_h), "white")
    x0 = (cell_w - img.width) // 2
    y0 = (cell_h - img.height) // 2
    frame.paste(img, (x0, y0))
    frame = ImageOps.expand(frame, border=2, fill="black")

    r = i // cols
    c = i % cols
    x = margin + c * (cell_w + margin)
    y = margin + r * (cell_h + label_h + margin)

    canvas.paste(frame, (x, y))
    draw.text((x + 10, y + cell_h + 10), caption, fill="black")

canvas.save(out, quality=95)
print("saved:", out)
