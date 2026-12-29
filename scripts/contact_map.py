#!/usr/bin/env python3
"""Draw the home page artwork: a simulated Hi-C contact map, rotated 45 degrees.

Simulated data, not an experiment: distance decay + nested TADs + corner loops
+ Poisson noise. Needs numpy and Pillow.

    python3 scripts/contact_map.py assets/img/contact-map.webp
"""
import sys
import numpy as np
from PIL import Image

BINS, DEPTH, PX = 350, 104, 8          # bins across, max distance drawn, pixels per bin
rng = np.random.default_rng(38)        # change the seed for a different map

n = BINS + 2 * DEPTH                   # pad so the edges are filled
i, j = np.meshgrid(np.arange(n), np.arange(n), indexing="ij")
dist = np.abs(i - j)
expected = 26 / (1 + dist) ** 0.92     # power-law distance decay
loops = np.zeros((n, n))

# Chain TADs of varying size along the diagonal, then nest smaller ones inside
start = 0
while start < n:
    size = int(rng.choice([16, 24, 34, 46, 62, 78], p=[.12, .22, .24, .2, .14, .08]))
    end = min(start + size, n)
    expected[start:end, start:end] *= rng.uniform(2.0, 3.1)
    if size >= 34:
        cut = start + int(size * rng.uniform(.35, .65))
        for a, b in ((start, cut), (cut, end)):
            if rng.random() < .75:
                expected[a:b, a:b] *= rng.uniform(1.35, 1.8)
    if rng.random() < .7 and end - start > 18:          # loop anchored at the TAD corner
        bump = np.exp(-(((i - start - 2) ** 2 + (j - end + 3) ** 2) / 6.0))
        expected += 9 * (bump + bump.T)
        loops += bump + bump.T
    start = end + int(rng.choice([0, 0, 2, 5]))

noisy = rng.poisson(expected * 9) / 9
noisy = np.triu(noisy) + np.triu(noisy, 1).T
value = np.log1p(noisy)

# Rotate: a pixel at (x, height) reads bin pair (mid - d/2, mid + d/2)
w, h = BINS * PX, DEPTH * PX // 2
x, y = np.meshgrid(np.arange(w) + .5, np.arange(h) + .5)
mid, d = x / PX + DEPTH, (h - y) / PX * 2
a, b = np.floor(mid - d / 2).astype(int), np.floor(mid + d / 2).astype(int)
v, loop = value[a, b], loops[a, b]
v = np.clip((v - .1) / (np.log1p(42) - .1), 0, 1) ** .92
v *= np.clip((DEPTH - d) / (DEPTH * .35), 0, 1)         # fade out at the top

# Site palette: hero navy -> blue -> pale blue, loops in orange
stops = np.array([0, .13, .36, .62, 1])
colors = np.array([[15, 33, 64], [22, 52, 98], [44, 108, 176], [122, 176, 226], [226, 239, 252]])
rgb = np.stack([np.interp(v, stops, colors[:, c]) for c in range(3)], axis=-1)
warm = np.clip(loop * 1.12, 0, 1)[..., None]
rgb = rgb * (1 - warm) + np.array([255, 140, 62]) * warm
img = Image.fromarray(rgb.round().astype("uint8"))
# Reduce colors for a small file; map and loops separately, or the rare oranges are lost
is_loop = Image.fromarray(((warm[..., 0] > .04) * 255).astype("uint8"))
small = img.quantize(96, dither=Image.Dither.NONE).convert("RGB")
small.paste(img, mask=is_loop)
img = small
img.save(sys.argv[1], lossless=True, quality=100, method=6)
print(sys.argv[1], img.size)
