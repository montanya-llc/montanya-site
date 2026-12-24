from tkinter import Tk, StringVar, filedialog, ttk
from PIL import Image, ImageEnhance, ImageOps
from pathlib import Path

def convert():
    src = filedialog.askopenfilename()
    if not src: return
    im = Image.open(src).convert("L")
    size = (1218, 812) if im.width > im.height else (812, 1218)
    im = ImageOps.pad(im, size, Image.LANCZOS, color=255) if fmt.get() == "pdf" else ImageOps.contain(im, size, Image.LANCZOS)
    im = ImageEnhance.Sharpness(im).enhance(1.6).point(lambda v: round((v - 62) * 255 / 164))
    p = Path(src)
    im.convert("1").save(p.with_name(f"bw-{p.stem}.{fmt.get()}"), dpi=(203, 203), resolution=203)

root = Tk()
fmt = StringVar(value="pdf")
for f in ("pdf", "png"): ttk.Radiobutton(root, text=f.upper(), variable=fmt, value=f).pack(padx=40)
ttk.Button(root, text="Open image and convert", command=convert).pack(padx=10, pady=10)
root.mainloop()
