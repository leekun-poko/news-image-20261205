"""Build the compact coastline table used by the 2026-12-05 image.

Reads Natural Earth 50m land polygons (downloaded separately into
/tmp), simplifies every ring with Douglas-Peucker, drops Antarctica
and specks, quantises to a half-degree grid and packs each ring into
one string of base-36 coordinate pairs.  The 50m source and the
smaller span cut-off keep the Japanese archipelago and the
Indonesian islands on the map (the 110m pass dropped or thinned
them).  The output, land_data.py, sits beside this file in the
repository and is decoded by picture.py at draw time.
"""
import json
import math
import os

SRC = "/tmp/ne50.json"
DST = os.path.join(os.path.dirname(os.path.abspath(__file__)), "land_data.py")
TOL = 0.30          # Douglas-Peucker tolerance, degrees
MIN_SPAN = 0.5      # drop rings smaller than this in both dimensions
DIGITS = "0123456789abcdefghijklmnopqrstuvwxyz"


def seg_dist(p, a, b):
    ax, ay = a
    bx, by = b
    px, py = p
    dx, dy = bx - ax, by - ay
    if dx == 0 and dy == 0:
        return math.hypot(px - ax, py - ay)
    t = max(0.0, min(1.0, ((px - ax) * dx + (py - ay) * dy) / (dx * dx + dy * dy)))
    return math.hypot(px - (ax + t * dx), py - (ay + t * dy))


def dp(points, tol):
    if len(points) <= 2:
        return points
    a, b = points[0], points[-1]
    worst, idx = -1.0, -1
    for i in range(1, len(points) - 1):
        d = seg_dist(points[i], a, b)
        if d > worst:
            worst, idx = d, i
    if worst <= tol:
        return [a, b]
    return dp(points[: idx + 1], tol)[:-1] + dp(points[idx:], tol)


def encode(value):
    return DIGITS[value // 36] + DIGITS[value % 36]


def quantise(lon, lat):
    x = int(round((lon + 180.0) * 2))
    y = int(round((85.0 - lat) * 2))
    return max(0, min(720, x)), max(0, min(340, y))


def main():
    data = json.load(open(SRC))
    rings = []
    for feature in data["features"]:
        geom = feature["geometry"]
        polys = [geom["coordinates"]] if geom["type"] == "Polygon" else geom["coordinates"]
        for poly in polys:
            ring = [(float(x), float(y)) for x, y in poly[0]]
            lons = [p[0] for p in ring]
            lats = [p[1] for p in ring]
            if max(lats) < -58:            # Antarctica: off the map crop
                continue
            if max(lons) - min(lons) < MIN_SPAN and max(lats) - min(lats) < MIN_SPAN:
                continue
            simple = dp(ring, TOL)
            if len(simple) < 3:
                continue
            packed = []
            prev = None
            for lon, lat in simple:
                q = quantise(lon, lat)
                if q != prev:
                    packed.append(encode(q[0]) + encode(q[1]))
                    prev = q
            if len(packed) >= 3:
                rings.append("".join(packed))
    rings.sort(key=len, reverse=True)
    with open(DST, "w") as fh:
        fh.write('"""Coastline rings packed as base-36 half-degree grid pairs.\n')
        fh.write("Generated from Natural Earth 110m land by build_land_data.py;\n")
        fh.write('each string is one ring of (x, y) pairs, 2 base-36 chars each."""\n')
        fh.write("RINGS = [\n")
        for r in rings:
            fh.write('    "%s",\n' % r)
        fh.write("]\n")
    points = sum(len(r) // 4 for r in rings)
    print("rings:", len(rings), "points:", points)


if __name__ == "__main__":
    main()
