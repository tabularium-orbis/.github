"""Geometry for the code globe: an orthographic Earth seen from above the equator.

Tilting it by the mark's 23.4 degrees turns the horizon into the ring, the equator
into the gold bar and the central meridian into the stem. Labels are ISO 3166-1
alpha-2 codes placed at each country's most central time zone city, taken from the
public-domain IANA zone.tab (coordinates.csv).

Run `python3 globe.py [longitude] [highlight]` to write a standalone SVG to stdout.
"""
import csv
import math
import pathlib
import sys

TILT = 23.4
POINTS = [
    (row["alpha2"], float(row["latitude"]), float(row["longitude"]))
    for row in csv.DictReader((pathlib.Path(__file__).parent / "coordinates.csv").open())
]
# Labels are placed greedily, so larger countries go first where space is short.
FIRST = (
    "RU CA US CN BR AU IN AR KZ DZ CD GL SA MX ID SD LY IR MN PE TD NE AO ML ZA CO ET BO MR EG "
    "TZ NG VE NA MZ PK TR CL ZM MM AF SO CF UA MG KE FR ES TH SE JP DE FI NO PL IT GB NZ PH VN "
    "MY PG IS IE PT RO GR CU EC PY UY GY MA CM CI BW YE OM IQ UZ TM KR FJ NC SB VU WS AQ"
).split()


def project(lat, lon, centre, r):
    """Return x, y and depth (1 facing the viewer, 0 on the horizon)."""
    phi, lam, t = math.radians(lat), math.radians(lon - centre), math.radians(-TILT)
    x, y = math.cos(phi) * math.sin(lam), -math.sin(phi)
    return (
        r + r * (x * math.cos(t) - y * math.sin(t)),
        r + r * (x * math.sin(t) + y * math.cos(t)),
        math.cos(phi) * math.cos(lam),
    )


def line(points):
    return "M" + "L".join(f"{x:.2f} {y:.2f}" for x, y, _ in points)


def graticule(r):
    """Parallels and meridians every 15 degrees, equator left out."""
    paths = []
    for lat in range(-75, 90, 15):
        if lat:
            paths.append(line([project(lat, -90, 0, r), project(lat, 90, 0, r)]))
    for lon in range(-75, 90, 15):
        paths.append(line([project(lat, lon, 0, r) for lat in range(-90, 91, 3)]))
    return "".join(paths)


def equator(r):
    return line([project(0, -90, 0, r), project(0, 90, 0, r)])


def labels(centre, r, size, highlight=""):
    """Return ([(code, x, y, font size, depth)], [(x, y, depth)]): codes, then dots."""
    order = {code: i for i, code in enumerate(FIRST)} | {highlight: -1}
    codes, dots, boxes, crowded = [], [], [], []
    for code, lat, lon in sorted(POINTS, key=lambda p: (order.get(p[0], 999), p[0])):
        x, y, depth = project(lat, lon, centre, r)
        if depth < 0.12:
            continue
        fs = size * (1.7 if code == highlight else 0.62 + 0.38 * depth)
        w, h = fs * 0.72, fs * 0.58
        t = math.radians(TILT)
        off_equator = abs((x - r) * math.sin(t) + (y - r) * math.cos(t))
        clear = off_equator > h + size * 0.15 or code == highlight
        if clear and all(abs(x - a) > w + c or abs(y - b) > h + d for a, b, c, d in boxes):
            codes.append((code, x, y, fs, depth))
            boxes.append((x, y, w, h))
        else:
            crowded.append((x, y, depth))
    # Dots come last, so none ends up under a label placed after it.
    pad = size * 0.12
    for x, y, depth in crowded:
        if all(math.hypot(x - a, y - b) > size * 0.5 for a, b, _ in dots) and all(
            abs(x - a) > c + pad or abs(y - b) > d + pad for a, b, c, d in boxes
        ):
            dots.append((x, y, depth))
    return codes, dots


def svg(centre=-30.0, highlight="", r=480, ground="#141414", ink="#e1e1e1", gold="#f0c674", rule="#363636"):
    codes, dots = labels(centre, r, r * 0.05, highlight)
    d = 2 * r
    body = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-8 -8 {d + 16} {d + 16}">',
        f'<rect x="-8" y="-8" width="{d + 16}" height="{d + 16}" fill="{ground}"/>',
        f'<path d="{graticule(r)}" fill="none" stroke="{rule}"/>',
        f'<circle cx="{r}" cy="{r}" r="{r}" fill="none" stroke="{ink}" stroke-width="2"/>',
        f'<path d="{equator(r)}" stroke="{gold}" stroke-width="{r * 0.012:g}"/>',
    ]
    body += [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r * 0.005:g}" fill="{ink}" opacity="{0.3 + 0.5 * z:.2f}"/>' for x, y, z in dots]
    body += [
        f'<text x="{x:.1f}" y="{y + fs * 0.35:.1f}" font-family="Hack" font-size="{fs:.1f}" text-anchor="middle" '
        f'fill="{gold if c == highlight else ink}" opacity="{1 if c == highlight else 0.35 + 0.65 * z:.2f}">{c}</text>'
        for c, x, y, fs, z in codes
    ]
    return "".join(body) + "</svg>\n"


if __name__ == "__main__":
    print(svg(float(sys.argv[1]) if len(sys.argv) > 1 else -30.0, sys.argv[2] if len(sys.argv) > 2 else ""), end="")
