"""Render the final gatefold ribbon with numpy, scipy, opencv, numba and Pillow.

Each end is a single strip, from the band behind the card, around the loop
and down to the cut edge. The two selvages and their heights are measured
in a 1100-unit wide card, relative to the knot. The seal is on the paper.
"""

from pathlib import Path

import cv2
import numpy as np
from numba import njit
from PIL import Image
from scipy.interpolate import PchipInterpolator

ASSETS = Path(__file__).resolve().parents[1] / "public/assets/wedding"
PHOTO = np.asarray(Image.open(ASSETS / "gatefold-sage-bow.webp").convert("RGBA"))
WIDTH, HEIGHT = 720, 900
SCALE = WIDTH / 1200
PIVOT = np.array([600, 180, 0])
FPS, RELEASE_FRAMES = 40, 34
CROSS = np.linspace(-1, 1, 31)
LONG = np.linspace(0, 1, 261)
# Rows are paired edge coordinates (x,y,z), with x positive outwards.
# The return path runs behind the front of the loop, above the band.
LEFT = [
    [850, -153, 3, 850, 60, 4],
    [545, -160, 4, 545, 84, 5],
    [350, -118, 5, 350, 104, 4],
    [142, -75, 16, 145, 84, 9],
    [0, -38, 30, 0, 33, 26],
    [82, -60, 90, 67, 9, 147],
    [220, -95, 148, 201, 7, 194],
    [363, -54, 117, 345, 33, 161],
    [418, -8, 87, 427, 49, 115],
    [429, 53, 63, 425, 84, 74],
    [333, 11, 42, 323, 115, 48],
    [174, -17, 40, 173, 113, 44],
    [18, -15, 46, 22, 40, 51],
    [13, 71, 72, 81, 57, 88],
    [83, 212, 62, 266, 207, 61],
    [122, 416, 24, 329, 376, 25],
    [191, 741, 8, 405, 634, 12],
]
RIGHT = [
    [850, -127, 3, 850, 113, 4],
    [545, -127, 4, 545, 115, 4],
    [345, -79, 7, 345, 98, 5],
    [154, -60, 11, 155, 67, 13],
    [0, -28, 31, 0, 22, 32],
    [78, -51, 62, 74, 32, 55],
    [200, -93, 54, 194, 57, 45],
    [366, -90, 87, 331, 40, 54],
    [437, -65, 105, 389, -26, 83],
    [450, -39, 132, 419, -31, 125],
    [354, -101, 157, 288, 91, 117],
    [198, -132, 179, 146, 175, 134],
    [93, -136, 145, 54, 104, 173],
    [18, -45, 100, 26, 49, 133],
    [18, 77, 77, 134, 74, 71],
    [92, 231, 38, 294, 177, 49],
    [124, 453, 19, 348, 399, 27],
    [167, 685, 8, 396, 678, 12],
]


def ease(t, start, end):
    p = np.clip((t - start) / (end - start), 0, 1)
    return p * p * (3 - 2 * p)


def strip(edges):
    """Sample material stations by mean distance along the two selvages."""
    points = np.array(edges, dtype=float).reshape(-1, 2, 3)
    lengths = np.linalg.norm(np.diff(points, axis=0), axis=2).mean(axis=1)
    u = np.r_[0, np.cumsum(lengths)]
    return PchipInterpolator(u / u[-1], points)(LONG), u[-1]


REST = {-1: strip(LEFT), 1: strip(RIGHT)}


def shape(t, side):
    rest, length = REST[side]
    right = side == 1
    # Tension crosses the knot before the bight slips free. The cut tip
    # leads on the right, but follows the sliding fold on the left.
    station = LONG[:, None]
    if right:
        pull = ease(t, 0.18 * (1 - station), 0.55)
    else:
        pull = ease(t, 0.37 + 0.09 * station, 0.78 + 0.08 * station)
    release = ease(t, 0.40, 0.82) if right else ease(t, 0.52, 1.0)
    tension = ease(t, 0, 0.45) * (1 - release)
    # The unrolled ribbon doubles back at the held edge, feeding the
    # length of the loop into the tail as it is pulled away from the seam.
    distance = station * length - 850
    outward = np.abs(distance)
    free = ease(distance, -25, 115)
    wave = np.sin(outward / 180 - 7 * t)
    slope = 0.28 if right else 1.36 - ease(t, 0.5, 1) * 0.67
    angle = slope * free
    roll = (0.55 + 0.47 * wave) * free
    width = 49 + 66 * ease(outward, 0, 430)
    edge = np.array([-1, 1])
    lateral = edge * width * np.cos(roll + np.pi * free) + free * (40 * wave + 25)
    loose = np.stack([
        outward * np.cos(angle) - lateral * np.sin(angle),
        outward * np.sin(angle) + lateral * np.cos(angle),
        7 + free * (78 + 22 * wave + edge * width * np.sin(roll)),
    ], axis=-1)
    # The outer lip rolls up before the two layers unfold.
    lip = np.exp(-((station - 0.51) / 0.13) ** 2)
    loose[:, :, 1] -= lip * (1 - pull) * (400 if right else 180)
    pair = rest + (loose - rest) * pull[:, :, None]
    flex = np.exp(-(rest[:, :, 0] / 430) ** 2) * tension
    pair[:, :, 0] += 86 * side * flex + release * 800
    pair[:, :, 1] += 34 * flex + release * (115 if right else 160)
    pair[:, :, 2] += 38 * flex
    if not right:
        # The loose end lags, sweeping a shallow arc across the wax.
        lag = ease(station, 0.69, 1) * np.sin(np.pi * pull)
        pair[:, :, 0] -= 490 * lag
        pair[:, :, 1] -= 295 * lag
    pair[:, :, 0] *= side
    return pair


def fabric(pair, phase):
    # Convex gathers and a smaller longitudinal fold put a highlight
    # along each rolled edge. The weave follows the material as it turns.
    v = CROSS[None, :]
    u = LONG[:, None]
    across = pair[:, 1] - pair[:, 0]
    surface = pair[:, :1] + (v[:, :, None] + 1) * 0.5 * across[:, None, :]
    width = np.linalg.norm(across, axis=1)[:, None]
    rolls = np.cos(5.3 * v + 16 * u + phase) + 0.4 * np.sin(10 * v - 23 * u)
    surface[:, :, 2] += (1 - v**2) * (0.065 + 0.027 * rolls) * width
    surface[:, :, 2] = np.maximum(1, surface[:, :, 2])
    return surface + PIVOT


def knot(t):
    # The short wrap sits over both bights until the right one pulls out.
    edges, _ = strip([
        [-37, -36, 53, 24, -64, 51],
        [-61, -5, 170, 35, -77, 163],
        [-50, 48, 207, 48, -19, 234],
        [-4, 75, 182, 63, 26, 202],
        [42, 82, 106, 57, 69, 94],
        [41, 58, 50, 53, 41, 38],
    ])
    load = ease(t, 0, 0.45)
    release = ease(t, 0.40, 0.82)
    edges[:, :, 0] += 86 * load * (1 - release) + 800 * release
    edges[:, :, 1] += 34 * load + 76 * release
    edges[:, :, 2] += 38 * load
    # Let the wrap flatten back into the moving band.
    centre = edges.mean(axis=(0, 1))
    edges += ease(t, 0.39, 0.70) * (centre - edges)
    return fabric(edges, 1)


@njit
def paint(grid, light, weave, rgba, depth):
    h, w = depth.shape
    for i in range(grid.shape[0] - 1):
        for j in range(grid.shape[1] - 1):
            for corner in range(2):
                ia, ja = i, j
                ib, jb = (i + 1, j) if corner == 0 else (i + 1, j + 1)
                ic, jc = (i + 1, j + 1) if corner == 0 else (i, j + 1)
                a, b, c = grid[ia, ja], grid[ib, jb], grid[ic, jc]
                bx, by = b[0] - a[0], b[1] - a[1]
                cx, cy = c[0] - a[0], c[1] - a[1]
                determinant = bx * cy - cx * by
                if abs(determinant) < 0.001:
                    continue
                for y in range(
                    max(0, int(np.floor(min(a[1], b[1], c[1])))),
                    min(h, int(max(a[1], b[1], c[1])) + 1),
                ):
                    for x in range(
                        max(0, int(np.floor(min(a[0], b[0], c[0])))),
                        min(w, int(max(a[0], b[0], c[0])) + 1),
                    ):
                        dx, dy = x + 0.5 - a[0], y + 0.5 - a[1]
                        s = (dx * cy - dy * cx) / determinant
                        v = (bx * dy - by * dx) / determinant
                        u = 1 - s - v
                        if min(u, s, v) < 0:
                            continue
                        z = u * a[2] + s * b[2] + v * c[2]
                        if z < depth[y, x]:
                            continue
                        along = (u * ia + s * ib + v * ic) * 11
                        tex_x = int(along) % (weave.shape[1] * 2)
                        if tex_x >= weave.shape[1]:
                            tex_x = 2 * weave.shape[1] - 1 - tex_x
                        across = (u * ja + s * jb + v * jc) / (grid.shape[1] - 1)
                        tex_y = min(weave.shape[0] - 1, int(across * weave.shape[0]))
                        pixel = weave[tex_y, tex_x]
                        a_tex = float(pixel[3])
                        if a_tex < 18:
                            continue
                        depth[y, x] = z
                        factor = (
                            u * light[ia, ja] + s * light[ib, jb] + v * light[ic, jc]
                        )
                        for k in range(3):
                            value = pixel[k] * factor
                            rgba[y, x, k] = min(255, value)
                        rgba[y, x, 3] = a_tex


# Frayed chiffon. The individual warp threads extend by different lengths
# and stay on the same material stations throughout the animation.
def chiffon():
    rng = np.random.default_rng(2027)
    weave = np.tile(PHOTO[126:276, 65:365], (1, 4, 1)).copy()
    y, x = np.indices(weave.shape[:2])
    thread = x + np.rint(0.52 * y + 1.8 * np.sin(y * 0.18 + 0.05 * x)).astype(int)
    edge = np.minimum(y, 149 - y)
    fringe = rng.uniform(0, 12, 1400)[thread]
    weave[:, :, 3] = 252 * ease(edge, fringe, fringe + 2)
    grain = rng.normal(0, 8, x.shape) + rng.normal(0, 5, 1400)[thread]
    weave[:, :, :3] = np.clip(
        weave[:, :, :3] * [0.88, 0.87, 0.82] + grain[:, :, None], 0, 255
    )
    return weave


WEAVE = chiffon()


def render(frame):
    t = frame / (RELEASE_FRAMES - 1)
    out = np.zeros((HEIGHT, WIDTH, 4), np.uint8)
    depth = np.full((HEIGHT, WIDTH), -1.0, np.float32)
    for surface in (fabric(shape(t, -1), 0), fabric(shape(t, 1), 2), knot(t)):
        normals = np.cross(np.gradient(surface, axis=0), np.gradient(surface, axis=1))
        normals /= np.maximum(0.001, np.linalg.norm(normals, axis=2, keepdims=True))
        normals *= np.where(normals[:, :, 2:] < 0, -1, 1)
        lighting = (
            0.49
            + 0.53 * np.maximum(0, normals @ np.array([-0.31, -0.49, 0.81]))
            + 0.07 * normals[:, :, 2] ** 5
        )
        lighting *= 0.86 + 0.18 * ease(surface[:, :, 2], 0, 130)
        # The returning strip is shaded inside the rolled lip.
        inner = np.exp(-((LONG - 0.60) / 0.074) ** 2)
        lighting *= 1 - 0.19 * inner[:, None] * (1 - ease(t, 0, 0.54))
        paint(surface * SCALE, lighting, WEAVE, out, depth)
    # The upper fold occludes light on cloth underneath as the loop rolls.
    occlusion = np.zeros_like(depth)
    for r in (2, 4, 7, 10):
        ahead = np.roll(depth, (r, r // 2), axis=(0, 1))
        occlusion += np.clip((ahead - depth - 1.6 * r) / 7, 0, 1) * 0.085
    occlusion = cv2.GaussianBlur(occlusion, (0, 0), 1.25)
    out[:, :, :3] = (out[:, :, :3] * (1 - occlusion[:, :, None])).astype(np.uint8)
    # A higher fold casts a longer, softer shadow on the paper.
    alpha = out[:, :, 3].astype(float) / 255.0
    shadow = np.zeros_like(alpha)
    for lo, hi, blur, offset, strength in [
        (-0.1, 10, 1.3, 1, 0.28),
        (10, 32, 3.8, 4, 0.24),
        (32, 300, 7, 11, 0.27),
    ]:
        layer = alpha * ((depth >= lo) & (depth < hi))
        layer = cv2.GaussianBlur(layer, (0, 0), blur)
        shadow[offset:, offset // 2 :] += (
            strength * layer[:-offset, : WIDTH - offset // 2]
        )
    total = alpha + (1 - alpha) * shadow
    for k, color in enumerate((68, 50, 37)):
        out[:, :, k] = (
            out[:, :, k] * alpha + color * (1 - alpha) * shadow
        ) / np.maximum(0.00001, total)
    out[:, :, 3] = np.clip(total * 255, 0, 255)
    return Image.fromarray(out)


if __name__ == "__main__":
    frames = [render(f) for f in range(RELEASE_FRAMES)]
    frames[0].save(ASSETS / "chiffon-tied.webp", quality=94, method=5)
    durations = [
        round((f + 1) * 1000 / FPS) - round(f * 1000 / FPS) for f in range(RELEASE_FRAMES)
    ]
    frames[0].save(
        ASSETS / "chiffon-release.webp",
        save_all=True,
        append_images=frames[1:],
        lossless=False,
        quality=72,
        method=4,
        duration=durations,
        loop=1,
    )
