import sys

import numpy as np
import cv2
from PIL import Image
from rembg import remove, new_session

src, out = sys.argv[1:3]
top = tuple(map(float, sys.argv[3].split(","))) if len(sys.argv) > 3 else (230.0, 230.0, 230.0)
bot = tuple(map(float, sys.argv[4].split(","))) if len(sys.argv) > 4 else (212.0, 212.0, 212.0)

im = Image.open(src).convert("RGB")
a = np.array(remove(im, session=new_session("u2net_human_seg"), only_mask=True))

# keep only the largest connected region: drops sky and fence fragments
n, lab, st, _ = cv2.connectedComponentsWithStats((a > 128).astype(np.uint8))
if n < 2:
    sys.exit("no person found in mask")
keep = (lab == 1 + np.argmax(st[1:, cv2.CC_STAT_AREA])).astype(np.uint8)
keep = cv2.dilate(keep, np.ones((9, 9), np.uint8))
a = (a * keep).astype(np.float32) / 255.0
a = cv2.GaussianBlur(a, (3, 3), 0)[..., None]

h, w = a.shape[:2]
t = np.linspace(0.0, 1.0, h, dtype=np.float32)[:, None, None]
bg = np.array(top, np.float32)[None, None, :] * (1 - t) + np.array(bot, np.float32)[None, None, :] * t
bg = np.broadcast_to(bg, (h, w, 3))
comp = (np.array(im, np.float32) * a + bg * (1 - a)).clip(0, 255).astype(np.uint8)

ys = np.where(a[..., 0].max(1) > 0.5)[0]
top_y = max(0, ys[0] - int(w * 0.07))
sq = Image.fromarray(comp[top_y:top_y + w, :w])
sq.resize((640, 640), Image.LANCZOS).save(out + "-640.png")
sq.resize((224, 224), Image.LANCZOS).save(out + "-224.webp", quality=88)
