"""Render the invitation ribbon as two visible ends of one double-backed sash.

Run from the repository with numpy, scipy, opencv-python, numba and Pillow.
The moving weave comes from the ribbon photograph. Curves are parameterised
by material distance; taking length out of a loop pays it into its free end.
"""

from pathlib import Path

import cv2
import numpy as np
from numba import njit
from PIL import Image
from scipy.interpolate import CubicHermiteSpline, PchipInterpolator

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "public/assets/wedding"
PHOTO = np.asarray(Image.open(ASSETS / "gatefold-sage-bow.webp").convert("RGBA"))
# The expanded render box leaves room for the lifted tips and their shadows.
WIDTH, HEIGHT = 825, 570
SCALE = WIDTH / 1650
PIVOT = np.array([825.0, 355.0, 0.0])
FPS, RELEASE_FRAMES = 60, 39
THREAD_CLEAR = 0.48
# The right tail clears the crossing at 250 ms, releasing the standing strand.
KNOT_PROGRESS = PchipInterpolator(
    [0.0, 0.09, 0.25, 0.33, 0.45, 0.56, (RELEASE_FRAMES - 1) / FPS],
    [0.0, 0.15, THREAD_CLEAR, 0.57, 0.74, 0.94, 1.0],
)
CROSS = np.linspace(-1, 1, 19)
LONG = np.linspace(0, 1, 205)


def ease(t, start, end):
    p = np.clip((t - start) / (end - start), 0, 1)
    return p * p * (3 - 2 * p)


def spline(points, samples):
    a = np.asarray(points, dtype=float)
    u = np.r_[
        0.0,
        np.cumsum(np.maximum(0.1, np.linalg.norm(np.diff(a[:, :3], axis=0), axis=1))),
    ]
    u /= u[-1]
    deriv = np.gradient(a, u, axis=0)
    return CubicHermiteSpline(u, a, deriv * 0.84)(samples)


def shape(t, side):
    # Positive x runs outward from the knot. The right end takes up tension
    # before the other bight can turn over and slide through the crossing.
    right = side == 1
    draw = ease(t, 0.035, THREAD_CLEAR)
    unfurl = ease(t, THREAD_CLEAR, 0.77)
    pull = draw if right else 0.0
    slip = ease(t, THREAD_CLEAR, 0.73) if right else 0.0
    pivot_x = 1400 * ease(t, THREAD_CLEAR, 0.87) if right else 0.0
    # Resistance at the knot draws the crossing to the right. The exposed
    # band bends toward that load while the end wrapped behind the paper holds.
    tension = ease(t, 0.0, 0.38) * (1 - ease(t, THREAD_CLEAR, 0.71))
    if right:
        pivot_x += 37 * tension
    pivot_y = -15 * slip
    spread = 359 if right else 378
    k = 1 - pull
    # x, y, height, half-width, rotation about the fabric centreline.
    # Roll turns the open edge over and exposes the reverse of the chiffon.
    core = [
        [1140 + (pivot_x if right else 0), 0, 2, 78, 0],
        [670 + pivot_x * 0.85, 0, 3, 78, 0],
        [270 + pivot_x, -4 + 15 * slip, 8, 62 + 14 * slip, 9],
        [pivot_x + 8, pivot_y, 15 + 8 * pull, 19 + 43 * slip, -14],
        [
            pivot_x + spread * 0.48 * k - 45 * slip,
            pivot_y - 65 * k - 13 * slip,
            53 * k + 18,
            30 + 21 * k,
            -36 + 58 * pull,
        ],
        [
            pivot_x + spread * k - 110 * slip,
            pivot_y - 94 * k + 26 * slip,
            94 * k + 20,
            72 - 26 * pull,
            -24 + 83 * pull,
        ],
        [
            pivot_x + (spread + 6) * k - 164 * slip,
            pivot_y - 56 * k + 45 * slip,
            83 * k + 15,
            70 - 18 * pull,
            77 + 58 * pull,
        ],
        [
            pivot_x + spread * 0.78 * k - 191 * slip,
            pivot_y - 2 * k + 52 * slip,
            39 * k + 14,
            57,
            141 + 36 * pull,
        ],
        [
            pivot_x + 26 * k - 230 * slip,
            pivot_y + 10 + 50 * slip,
            24 + 5 * k,
            17 + 40 * slip,
            170,
        ],
    ]
    if not right:
        # This turn belongs to the standing strand. It crosses OVER the
        # returning bight (z≈60 vs z≈24), then opens into that same strand.
        hold = 1 - slip
        start, end = np.array(core[3]), np.array(core[4])
        turn = []
        for fraction, contact in [
            (0.18, [-29, -23, 24, 27, -40]),
            (0.38, [-22, -9, 60, 33, -22]),
            (0.62, [1, 21, 64, 34, 8]),
            (0.80, [32, 29, 32, 29, 31]),
        ]:
            contact = np.array(contact) + [pivot_x, pivot_y, 0, 0, 0]
            free = start + fraction * (end - start)
            turn.append(free + hold * (contact - free))
        core[4:4] = turn
        # Open the standing loop outward from its held throat. Its upper
        # fold turns over before gravity lays the silk on the left panel.
        laid = np.array(
            [
                [1140, 0, 2, 78, 0],
                [670, 17, 3, 77, 3],
                [280, -19, 5, 65, -7],
                [132, -8, 6, 59, -12],
                [96, 7, 7, 55, -22],
                [73, 24, 11, 51, -38],
                [71, 48, 13, 51, -45],
                [90, 77, 12, 57, -32],
                [142, 110, 8, 63, -16],
                [225, 146, 6, 73, -6],
                [310, 161, 5, 75, 4],
                [381, 181, 5, 73, 11],
                [442, 218, 4, 69, 16],
            ]
        )
        core = np.array(core)
        # Release travels along the silk: the throat folds first, while the
        # outer lip stays raised. Its roll and its height settle separately.
        delay = np.linspace(0, 0.085, len(core))
        opening = ease(t, THREAD_CLEAR + delay, 0.76 + delay)
        contact = ease(t, 0.53 + delay, 0.81 + delay)
        roll = ease(t, 0.51 + delay, 0.79 + delay)
        core[:, :2] += opening[:, None] * (laid[:, :2] - core[:, :2])
        core[:, 2] += contact * (laid[:, 2] - core[:, 2])
        core[:, 3] += opening * (laid[:, 3] - core[:, 3])
        core[:, 4] += roll * (laid[:, 4] - core[:, 4])
    curve = spline(core, np.linspace(0, 1, 290))
    core_length = np.linalg.norm(np.diff(curve[:, :3], axis=0), axis=1).sum()
    # Integrate unit directions along the tail. As the loop feeds through
    # the knot, the exact lost arc length becomes available along this tail.
    length = max(220, REST_LENGTH[side] - core_length)
    pos = curve[-1, :3].copy()
    tail = []
    for v in np.linspace(0, 1, 89)[1:]:
        rest = (24 if right else 32) + 30 * np.sin(v * 2.7)
        # Pull below the stationary band so the running tail has its own
        # visible outline as material feeds underneath the crossing.
        taut = 20 + 6 * np.sin(4 * v + 5 * t)
        angle = np.deg2rad(rest * (1 - pull) + taut * pull)
        if not right:
            angle = angle * (1 - unfurl) + np.deg2rad(28 + 16 * np.sin(4 * v)) * unfurl
        lift = (0.11 * np.cos(5 * v + 3 * t) * pull - 0.05) * (1 - ease(v, 0.8, 1))
        direction = np.array([np.cos(angle), np.sin(angle), lift])
        pos = pos + direction / np.linalg.norm(direction) * length / 88
        pos[2] = max(3, pos[2])
        roll = (
            166
            + (17 if right else -7) * np.sin(5.3 * v)
            + 72 * pull * ease(v, 0.06, 0.65) * np.sin(5 * v - 3 * t)
        )
        if not right:
            roll = roll * (1 - unfurl) + (16 - 21 * np.sin(3 * v)) * unfurl
        tail.append(
            [
                *pos,
                74
                - (55 - (24 * slip if right else 50 * unfurl)) * (1 - ease(v, 0, 0.60)),
                roll,
            ]
        )
    full = np.vstack([curve, tail])
    distance = np.r_[0, np.cumsum(np.linalg.norm(np.diff(full[:, :3], axis=0), axis=1))]
    a = np.stack(
        [np.interp(LONG * distance[-1], distance, full[:, i]) for i in range(5)], axis=1
    )
    a[:, 0] *= side
    tangent = np.gradient(a[:, :3], axis=0)
    tangent /= np.maximum(1e-5, np.linalg.norm(tangent, axis=1, keepdims=True))
    # A transported cross section stays continuous around the doubled-back
    # loop, even when its centreline turns almost straight toward the camera.
    angle = np.unwrap(np.arctan2(tangent[:, 1], tangent[:, 0]))
    lateral = np.stack([-np.sin(angle), np.cos(angle), np.zeros_like(angle)], axis=1)
    up = np.cross(tangent, lateral)
    twist = np.deg2rad(a[:, 4] * side)
    across = lateral * np.cos(twist[:, None]) + up * np.sin(twist[:, None])
    normal = np.cross(tangent, across)
    cross = CROSS[None, :, None]
    surface = a[:, None, :3] + across[:, None, :] * cross * a[:, None, None, 3]
    crease = np.cos(cross * np.pi * 1.6 + LONG[:, None, None] * 12) * 0.10 + 0.16 * (
        1 - cross**2
    )
    surface += normal[:, None, :] * crease * a[:, None, None, 3]
    if right:
        # A soft diagonal crease follows one patch of material. It passes
        # under the stationary wrap and reappears on the outgoing tail.
        fold_distance = (LONG[:, None] - 0.755 + 0.012 * CROSS[None, :]) / 0.013
        ridge = 9 * np.exp(-(fold_distance**2)) * draw
        surface += normal[:, None, :] * ridge[:, :, None]
    surface[:, :, 2] = np.maximum(surface[:, :, 2], 1.2)
    surface += PIVOT
    return surface


REST_LENGTH = {1: 2400, -1: 2420}


def photographic_rest(side):
    """Pin the fabric's two selvages to their positions in the wedding photograph."""
    rest = shape(0, side)
    if side < 0:
        edges = [
            (0, -315, 115, -315, 288),
            (63, 435, 115, 435, 288),
            (96, 816, 178, 823, 216),
            (101, 748, 195, 743, 139),
            (110, 655, 185, 656, 66),
            (121, 539, 147, 542, 3),
            (130, 418, 182, 460, 0),
            (134, 416, 202, 427, 153),
            (141, 473, 241, 502, 146),
            (153, 609, 237, 621, 181),
            (167, 815, 215, 818, 198),
            (173, 663, 221, 737, 302),
            (187, 485, 300, 648, 436),
            (198, 347, 383, 523, 530),
            (204, 263, 419, 417, 553),
        ]
    else:
        edges = [
            (0, 1965, 288, 1965, 115),
            (63, 1220, 288, 1220, 115),
            (96, 824, 217, 831, 178),
            (104, 928, 125, 947, 211),
            (115, 1040, 52, 1057, 171),
            (127, 1135, 24, 1191, 117),
            (132, 1203, 101, 1224, 151),
            (137, 1196, 120, 1211, 208),
            (143, 1134, 154, 1165, 232),
            (155, 1010, 213, 1018, 233),
            (166, 833, 194, 833, 215),
            (174, 905, 302, 989, 250),
            (188, 975, 406, 1111, 324),
            (198, 1077, 499, 1172, 421),
            (204, 1161, 554, 1200, 477),
        ]
    e = np.array(edges)
    p = PchipInterpolator(e[:, 0], e[:, 1:])(np.arange(len(LONG)))
    c = (CROSS[None, :, None] + 1) / 2
    xy = p[:, None, :2] * (1 - c) + p[:, None, 2:] * c
    if side < 0:
        # The wax hid this crossing in the photo. Keep its curved upper
        # surface visible when the seal moves off and the tail runs below.
        station = np.arange(len(LONG))
        wrap = ease(station, 92, 99) * (1 - ease(station, 110, 117))
        crossing = rest[:, :, :2] - [0, PIVOT[1] - 198]
        xy += wrap[:, None, None] * (crossing - xy)
    uv = xy.copy()
    xy[:, :, 1] += PIVOT[1] - 198
    return uv, xy - rest[:, :, :2]


REST = {side: photographic_rest(side) for side in (-1, 1)}


@njit
def paint(grid, light, weave, rgba, depth, uv, photo, fidelity):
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
                        px = int(
                            u * uv[ia, ja, 0] + s * uv[ib, jb, 0] + v * uv[ic, jc, 0]
                        )
                        py = int(
                            u * uv[ia, ja, 1] + s * uv[ib, jb, 1] + v * uv[ic, jc, 1]
                        )
                        use_photo = 0.0
                        if 0 <= px < photo.shape[1] and 0 <= py < photo.shape[0]:
                            wax = ((px - 822) / 129) ** 2 + ((py - 198) / 131) ** 2
                            wax_edge = min(1.0, max(0.0, (wax - 1.0) * 3.5))
                            visible_band = (
                                1.0
                                if i >= 97
                                else min(1.0, max(0.0, (abs(px - 825) - 417) / 90))
                            )
                            use_photo = (
                                fidelity
                                * wax_edge
                                * visible_band
                                * (photo[py, px, 3] / 255.0)
                            )
                        a_tex = float(pixel[3])
                        if use_photo > 0:
                            a_tex += use_photo * (photo[py, px, 3] - a_tex)
                        if a_tex < 18:
                            continue
                        depth[y, x] = z
                        factor = (
                            u * light[ia, ja] + s * light[ib, jb] + v * light[ic, jc]
                        )
                        for k in range(3):
                            value = pixel[k] * factor
                            if use_photo > 0:
                                value += use_photo * (
                                    photo[py, px, k] * (0.91 + 0.09 * factor) - value
                                )
                            rgba[y, x, k] = min(255, value)
                        rgba[y, x, 3] = a_tex


@njit
def settle_tail(points, previous, old_guide, guide, lengths, pulled):
    """Advance the free cloth with damped inertia and fixed material lengths."""
    dt = 1 / (4 * FPS)
    last = len(points) - 1
    for step in range(4):
        target = old_guide + (guide - old_guide) * ((step + 1) / 4)
        velocity = (points - previous) * 0.90
        previous[:] = points
        points += velocity + (target - points) * 0.032
        points[:, 2] -= 1400 * dt**2
        for sweep in range(10):
            points[0] = target[0]
            if pulled:
                points[last] = target[last]
            for j in range(last):
                i = j if sweep % 2 == 0 else last - 1 - j
                delta = points[i + 1] - points[i]
                distance = max(1e-6, np.linalg.norm(delta))
                correction = delta * (1 - lengths[i] / distance)
                left = 0.0 if i == 0 else 1.0
                right = 0.0 if pulled and i + 1 == last else 1.0
                points[i] += correction * left / (left + right)
                points[i + 1] -= correction * right / (left + right)
            points[:, 2] = np.maximum(2.0, points[:, 2])


def drape_tail(surface, side, t, state):
    # Dynamics act on the initially free tail. The knot above is still
    # constrained by contact. Rotate the cross sections with the new bend.
    strip = surface[170:]
    guide = strip[:, len(CROSS) // 2].copy()
    if side not in state:
        lengths = np.linalg.norm(np.diff(guide, axis=0), axis=1)
        state[side] = (guide.copy(), guide.copy(), guide.copy(), lengths)
        return
    points, previous, old_guide, lengths = state[side]
    settle_tail(points, previous, old_guide, guide, lengths, side == 1)
    old_guide[:] = guide
    weight = ease(t, 0.025, 0.18) if side == 1 else ease(t, 0.04, 0.40)
    centre = guide + weight * (points - guide)
    before, after = np.gradient(guide, axis=0), np.gradient(centre, axis=0)
    before /= np.maximum(1e-6, np.linalg.norm(before, axis=1, keepdims=True))
    after /= np.maximum(1e-6, np.linalg.norm(after, axis=1, keepdims=True))
    axis = np.cross(before, after)[:, None, :]
    cosine = np.sum(before * after, axis=1)[:, None, None]
    offsets = strip - guide[:, None, :]
    turn = np.cross(axis, offsets)
    strip[:] = (
        centre[:, None, :]
        + offsets
        + turn
        + np.cross(axis, turn) / np.maximum(0.001, 1 + cosine)
    )
    strip[:, :, 2] = np.maximum(strip[:, :, 2], 1.2)


def render(frame, state):
    t = float(KNOT_PROGRESS(frame / FPS))
    out = np.zeros((HEIGHT, WIDTH, 4), np.uint8)
    depth = np.full((HEIGHT, WIDTH), -1.0, np.float32)
    for side in (-1, 1):
        surface = shape(t, side)
        drape_tail(surface, side, t, state)
        if side < 0:
            # The near selvage touches first. Let the opposite edge curl
            # down onto it, keeping a little loft in the final soft crease.
            lag = 0.07 * LONG[:, None] + 0.035 * (CROSS[None, :] + 1)
            contact = ease(t, 0.67 + lag, 0.81 + lag)
            # Keep a soft bias fold in the settled chiffon, tapering along
            # the length rather than leaving a uniform cross section.
            fold_axis = 0.31 + 0.20 * np.sin(12 * LONG[:, None])
            resting_height = 2 + (5 + 6 * np.sin(8 * LONG[:, None]) ** 2) * np.exp(
                -(((CROSS[None, :] - fold_axis) / 0.39) ** 2)
            )
            surface[:, :, 2] += contact * (resting_height - surface[:, :, 2])
        uv, offset = REST[side]
        deformation = ease(t, 0.06, 0.68) if side == 1 else ease(t, THREAD_CLEAR, 0.83)
        surface[:, :, :2] += offset * (1 - deformation)
        if side < 0:
            # Transmit the first tug across the photographed fold. Deform its
            # two overlapping faces together so the weave stays continuous.
            reach = np.clip((PIVOT[0] - surface[:, :, 0]) / 550, 0, 1.8)
            drop = np.clip((surface[:, :, 1] - PIVOT[1]) / 320, -0.5, 1.0)
            lag = 0.06 * reach + 0.055 * np.maximum(drop, 0)
            load = ease(t, lag, 0.37 + lag) * (
                1 - ease(t, THREAD_CLEAR + lag, 0.78 + lag)
            )
            flex = load * np.exp(-0.88 * reach**2)
            surface[:, :, 0] += (37 + 13 * drop) * flex
            surface[:, :, 1] += (25 * reach - 17 * drop) * flex
            surface[:, :, 2] += 14 * np.sin(np.minimum(reach, 1) * np.pi) * flex
            # Once the right tail is clear, the standing strand draws the
            # fold off the left edge. The loose tip follows a few frames later.
            lag = 0.045 * LONG[:, None] ** 2
            slide = ease(t, THREAD_CLEAR + lag, 0.78 + lag)
            surface[:, :, 0] -= slide * (PIVOT[0] + 140)
            surface[:, :, 1] += slide * (14 + 26 * LONG[:, None])
        if side == 1:
            wax_contact = surface[167, len(CROSS) // 2, :2].copy()
        normals = np.cross(np.gradient(surface, axis=0), np.gradient(surface, axis=1))
        normals /= np.maximum(0.001, np.linalg.norm(normals, axis=2, keepdims=True))
        normals *= np.where(normals[:, :, 2:] < 0, -1, 1)
        lighting = (
            0.61
            + 0.46 * np.maximum(0, normals @ np.array([-0.31, -0.49, 0.81]))
            + 0.07 * normals[:, :, 2] ** 5
        )
        paint(
            surface * SCALE,
            lighting,
            WEAVE,
            out,
            depth,
            uv,
            PHOTO,
            1 - 0.94 * deformation,
        )
    # The upper fold occludes light on cloth underneath as the loop rolls.
    occlusion = np.zeros_like(depth)
    for r in (2, 4, 7, 10):
        ahead = np.roll(depth, (r, r // 2), axis=(0, 1))
        occlusion += np.clip((ahead - depth - 1.6 * r) / 7, 0, 1) * 0.063
    occlusion = cv2.GaussianBlur(occlusion, (0, 0), 1.25)
    out[:, :, :3] = (out[:, :, :3] * (1 - occlusion[:, :, None])).astype(np.uint8)
    # A higher fold casts a longer, softer shadow on the paper.
    alpha = out[:, :, 3].astype(float) / 255.0
    shadow = np.zeros_like(alpha)
    for lo, hi, blur, offset, strength in [
        (-0.1, 10, 1.3, 1, 0.28),
        (10, 32, 3.8, 4, 0.24),
        (32, 300, 6, 9, 0.21),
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
    return add_seal(Image.fromarray(out), t, wax_contact)


WEAVE = PHOTO[112:290, 65:365].copy()


def stamped_wax():
    crop = PHOTO[60:335, 680:957].copy()
    # Follow the same wax outline as the still, including the uneven rim.
    contour = np.array(
        [
            [819, 73],
            [876, 70],
            [920, 111],
            [935, 160],
            [951, 210],
            [937, 266],
            [899, 296],
            [873, 318],
            [842, 326],
            [808, 322],
            [755, 318],
            [718, 283],
            [706, 238],
            [692, 193],
            [701, 145],
            [729, 112],
            [751, 85],
            [783, 72],
            [819, 73],
        ]
    )
    u = np.linspace(0, 1, 25)[:, None]
    weights = np.hstack([(1 - u) ** 3, 3 * u * (1 - u) ** 2, 3 * u**2 * (1 - u), u**3])
    outline = np.concatenate(
        [weights @ contour[i : i + 4] for i in range(0, len(contour) - 1, 3)]
    )
    mask = np.zeros(crop.shape[:2], np.uint8)
    cv2.fillPoly(
        mask, [np.int32((outline - [680, 60]) * 16)], 255, cv2.LINE_AA, shift=4
    )
    matrix = np.array([[0.21, 0.59, 0.05], [0.28, 0.90, 0.06], [0.23, 0.72, 0.05]])
    crop[:, :, :3] = np.clip(
        crop[:, :, :3] @ matrix.T + np.array([-0.012, 0.020, -0.006]) * 255, 0, 255
    )
    crop[:, :, 3] = np.minimum(crop[:, :, 3], mask)
    stamp = Image.fromarray(crop)
    mark = Image.open(ASSETS / "wax-monogram-vr.png").convert("RGBA").getchannel("A")
    mark.thumbnail((146, 148), Image.Resampling.LANCZOS)
    stamp.paste((50, 64, 43, 255), (68, 66, 68 + mark.width, 66 + mark.height), mark)
    stamp.paste((182, 199, 174, 255), (68, 64, 68 + mark.width, 64 + mark.height), mark)
    return np.asarray(stamp)


WAX = stamped_wax()
WAX_ANCHOR = shape(0, 1)[167, len(CROSS) // 2, :2] + REST[1][1][167, len(CROSS) // 2]


def add_seal(frame, t, wax_contact):
    # The stamp travels with the pulled end. Its centre is material station
    # 167, so it remains attached while that length of chiffon runs out.
    centre = np.array([821.0, PIVOT[1]]) + wax_contact - WAX_ANCHOR
    hinge = ease(t, 0, 0.12)
    centre[1] -= 22 * hinge
    rotation = -0.42 * ease(t, 0.035, 0.28) + 0.11 * ease(t, 0.32, 0.50)
    c, s = np.cos(rotation), np.sin(rotation)
    corners = np.array([[-141, -138], [136, -138], [136, 137], [-141, 137.0]])
    corners[:, 1] *= 1 - 0.29 * hinge
    corners[:, 0] *= 1 + 0.09 * hinge * corners[:, 1] / 137
    dest = (corners @ np.array([[c, s], [-s, c]]) + centre) * SCALE
    source = np.float32([[0, 0], [277, 0], [277, 275], [0, 275]])
    transform = cv2.getPerspectiveTransform(source, dest.astype(np.float32))
    wax = cv2.warpPerspective(WAX, transform, (WIDTH, HEIGHT), flags=cv2.INTER_LINEAR)
    shadow = Image.new("RGBA", frame.size, (47, 41, 26, 0))
    shadow.putalpha(
        Image.fromarray(
            (cv2.GaussianBlur(wax[:, :, 3], (0, 0), 2 + 3 * hinge) * 0.27).astype(
                np.uint8
            )
        )
    )
    frame.alpha_composite(shadow, (2, int(3 + 6 * hinge)))
    frame.alpha_composite(Image.fromarray(wax))
    return frame


if __name__ == "__main__":
    state = {}
    frames = [render(f, state) for f in range(RELEASE_FRAMES)]
    durations = [
        round((f + 1) * 1000 / FPS) - round(f * 1000 / FPS) for f in range(RELEASE_FRAMES)
    ]
    frames[0].save(
        ASSETS / "chiffon-release.webp",
        save_all=True,
        append_images=frames[1:],
        lossless=False,
        quality=78,
        method=4,
        duration=durations,
        loop=1,
    )
