"""Contact sheet of a 9:16 video with Instagram's UI zones tinted red.
usage: python3 safe_zone_sheet.py VIDEO OUT.jpg [--ad] [t1 t2 ...]   (default: 10 evenly spaced frames)
needs ffmpeg, ffprobe, Pillow"""
import io
import subprocess
import sys

from PIL import Image, ImageDraw

args = [a for a in sys.argv[1:] if a != "--ad"]
ad = "--ad" in sys.argv
if len(args) < 2:
    sys.exit(__doc__)
video, out = args[:2]
times = [float(t) for t in args[2:]]
if not times:
    d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", video],
                             capture_output=True, text=True, check=True).stdout)
    times = [d * (i + 0.5) / 10 for i in range(10)]

top, bottom, right, left = (269, 672, 160, 65) if ad else (220, 466, 170, 65)
W, H, w, h = 1080, 1920, 400, 711
rows = (len(times) + 4) // 5
sheet = Image.new("RGB", (5 * w, rows * h), "white")
for i, t in enumerate(times):
    png = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", str(t), "-i", video, "-frames:v", "1",
                          "-vf", f"scale={W}:{H}", "-f", "image2pipe", "-c:v", "png", "-"], capture_output=True).stdout
    if not png:
        print(f"no frame at {t}s")
        continue
    im = Image.open(io.BytesIO(png)).convert("RGB")
    tint = im.copy()
    d = ImageDraw.Draw(tint)
    for box in ((0, 0, W, top), (0, H - bottom, W, H), (W - right, 900, W, H - bottom), (0, top, left, H - bottom)):
        d.rectangle(box, fill="red")
    im = Image.blend(im, tint, 0.3).resize((w, h))
    ImageDraw.Draw(im).text((8, 8), f"{t:.1f}s", fill="white")
    sheet.paste(im, ((i % 5) * w, (i // 5) * h))
sheet.save(out, quality=92)
print(out, [round(t, 1) for t in times])
