"""Tabularium Orbis orbital T mark with the T ends clipped to the outer circle."""
import math
import pathlib

OUT = pathlib.Path(__file__).resolve().parent.parent  # brand/

C, R, W, K, TILT = 256, 168, 36, 16, 23.4

DARK = dict(bg="#141414", fg="#e1e1e1", gold="#f0c674")
LIGHT = dict(bg="#f4f4f4", fg="#1d1f21", gold="#95670f")


def fmt(value):
    return f"{value:.3f}".rstrip("0").rstrip(".")


def pair(x, y):
    return f"{fmt(x)} {fmt(y)}"


def polar(angle, radius):
    angle = math.radians(angle)
    return C + radius * math.cos(angle), C + radius * math.sin(angle)


def ring_segments(color):
    """Return annular paths left between the original T-shaped mask gaps."""
    inner, outer = R - W / 2, R + W / 2
    gap_half = (W + 2 * K) / 2
    outer_gap_angle = math.degrees(math.asin(gap_half / outer))
    inner_gap_angle = math.degrees(math.asin(gap_half / inner))
    # Gaps are centered on both arms of the crossbar and the descending stem.
    gaps = sorted(((-TILT) % 360, (90 - TILT) % 360, (180 - TILT) % 360))
    paths = []
    for i, center in enumerate(gaps):
        next_center = gaps[(i + 1) % len(gaps)]
        if next_center <= center:
            next_center += 360
        outer_start = center + outer_gap_angle
        outer_end = next_center - outer_gap_angle
        inner_start = center + inner_gap_angle
        inner_end = next_center - inner_gap_angle
        span = outer_end - outer_start
        large_outer = 1 if span > 180 else 0
        inner_span = inner_end - inner_start
        large_inner = 1 if inner_span > 180 else 0
        a = pair(*polar(outer_start, outer))
        b = pair(*polar(outer_end, outer))
        c = pair(*polar(inner_end, inner))
        d = pair(*polar(inner_start, inner))
        paths.append(
            f'<path d="M {a} A {fmt(outer)} {fmt(outer)} 0 {large_outer} 1 {b} '
            f'L {c} A {fmt(inner)} {fmt(inner)} 0 {large_inner} 0 {d} Z" fill="{color}"/>'
        )
    return "".join(paths)


def t_paths(fg, gold):
    """Build the T as filled paths whose rounded ends lie on the outer circle."""
    theta = math.radians(-TILT)
    ux, uy = math.cos(theta), math.sin(theta)
    nx, ny = -uy, ux
    outer, half = R + W / 2, W / 2
    reach = math.sqrt(outer * outer - half * half)

    def basis(along_u, along_n):
        return C + along_u * ux + along_n * nx, C + along_u * uy + along_n * ny

    stem_start_a = pair(*basis(half, 0))
    stem_outer_a = pair(*basis(half, reach))
    stem_outer_b = pair(*basis(-half, reach))
    stem_start_b = pair(*basis(-half, 0))
    stem = (
        f'<path d="M {stem_start_a} L {stem_outer_a} '
        f'A {fmt(outer)} {fmt(outer)} 0 0 1 {stem_outer_b} '
        f'L {stem_start_b} Z" fill="{fg}"/>'
    )

    bar_start_a = pair(*basis(reach, half))
    bar_end_a = pair(*basis(-reach, half))
    bar_end_b = pair(*basis(-reach, -half))
    bar_start_b = pair(*basis(reach, -half))
    bar = (
        f'<path d="M {bar_start_a} L {bar_end_a} '
        f'A {fmt(outer)} {fmt(outer)} 0 0 1 {bar_end_b} '
        f'L {bar_start_b} A {fmt(outer)} {fmt(outer)} 0 0 1 {bar_start_a} Z" fill="{gold}"/>'
    )
    return stem + bar


def logo(p, background=True, compact=False):
    corners = ' rx="96"' if compact else ""
    bg = f'<rect width="512" height="512"{corners} fill="{p["bg"]}"/>' if background else ""
    mark = ring_segments(p["fg"]) + t_paths(p["fg"], p["gold"])
    if compact:
        mark = f'<g transform="translate(-32 -32) scale(1.125)">{mark}</g>'
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512">'
        f'{bg}{mark}'
        '</svg>\n'
    )


VARIANTS = {
    "favicon": logo(DARK, compact=True),
    "favicon-light": logo(LIGHT, compact=True),
    "tabularium-orbis": logo(DARK),
    "tabularium-orbis-light": logo(LIGHT),
    "tabularium-orbis-transparent-on-dark": logo(DARK, background=False),
    "tabularium-orbis-transparent-on-light": logo(LIGHT, background=False),
}

if __name__ == "__main__":
    for name, body in VARIANTS.items():
        (OUT / f"{name}.svg").write_text(body)
