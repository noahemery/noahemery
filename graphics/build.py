"""Draws the graphics on my GitHub profile.

    pip install uharfbuzz
    python graphics/build.py

Text is drawn as outlines, because GitHub doesn't load fonts inside images.
"""

from pathlib import Path

import uharfbuzz as hb

HERE = Path(__file__).parent
WIDTH = 960

INK, PANEL, EDGE = "#121212", "#1F1E1D", "#3A3836"
BONE, SOFT = "#F3EEE6", "#ABA59C"


def load(name):
    return hb.Font(hb.Face(hb.Blob.from_file_path(str(HERE / "fonts" / f"{name}.ttf"))))


FONTS = {"name": load("Archivo-Light"), "title": load("Archivo-ExpandedBlack"), "bold": load("Archivo-SemiBold"), "body": load("Archivo-Regular")}


def text(x, y, words, size, color, font="body", anchor="start"):
    """Return `words` as one SVG path with its baseline at y."""
    face = FONTS[font]
    buf = hb.Buffer()
    buf.add_str(words)
    buf.guess_segment_properties()
    hb.shape(face, buf)
    scale = size / face.face.upem
    width = sum(p.x_advance for p in buf.glyph_positions) * scale
    x -= {"start": 0, "middle": width / 2, "end": width}[anchor]
    parts, pen = [], 0
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        outline = draw(face, info.codepoint)
        if outline:
            parts.append(f'<path transform="translate({pen + pos.x_offset} {pos.y_offset})" d="{outline}"/>')
        pen += pos.x_advance
    return f'<g fill="{color}" transform="translate({x:.1f} {y}) scale({scale:.5f} {-scale:.5f})">{"".join(parts)}</g>'


def draw(face, glyph):
    out = []
    funcs = hb.DrawFuncs()
    funcs.set_move_to_func(lambda x, y, _: out.append(f"M{x:g} {y:g}"))
    funcs.set_line_to_func(lambda x, y, _: out.append(f"L{x:g} {y:g}"))
    funcs.set_quadratic_to_func(lambda a, b, x, y, _: out.append(f"Q{a:g} {b:g} {x:g} {y:g}"))
    funcs.set_cubic_to_func(lambda a, b, c, d, x, y, _: out.append(f"C{a:g} {b:g} {c:g} {d:g} {x:g} {y:g}"))
    funcs.set_close_path_func(lambda _: out.append("Z"))
    face.draw_glyph(glyph, funcs)
    return "".join(out)


def save(name, height, title, body):
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {height}" role="img">'
        f"<title>{title}</title>{''.join(body)}</svg>\n"
    )
    (HERE / name).write_text(svg)


def backdrop(height):
    """A dark studio wall, lit softly from the upper right."""
    return (
        '<defs><radialGradient id="light" gradientUnits="userSpaceOnUse" cx="720" cy="20" r="760">'
        '<stop offset="0" stop-color="#5A554F"/><stop offset=".45" stop-color="#2B2927"/>'
        f'<stop offset="1" stop-color="{INK}"/></radialGradient></defs>'
        f'<rect width="{WIDTH}" height="{height}" rx="14" fill="url(#light)"/>'
    )


def header():
    save("header.svg", 236, "Noah Emery. I build AI tools.", [
        backdrop(236),
        text(37, 130, "Noah Emery", 104, BONE, "name"),
        text(42, 194, "I build AI tools.", 32, BONE),
        text(918, 194, "AI engineering intern at Alltech", 24, SOFT, "body", "end"),
    ])


ICONS = {  # drawn on a 48 by 48 grid
    "fleet": "M6 8h36v24H6zM18 40h12M24 32v8M15 16l5 4-5 4M24 24h8",
    "alarm": "M24 14a14 14 0 1 0 0 28a14 14 0 1 0 0-28M24 20v8l5 4M6 14l8-7M42 14l-8-7",
    "drawing": "M8 6h22l10 10v26H8zM30 6v10h10M15 25h6M27 25h6M24 22a3 3 0 1 0 0 6a3 3 0 1 0 0-6M15 34h18",
    "news": "M7 8h28v32H11a4 4 0 0 1-4-4zM35 16h6v20a4 4 0 0 1-4 4M13 16h16M13 23h16M13 30h9",
    "cost": "M12 5h24v38l-6-4-6 4-6-4-6 4zM18 15h12M18 22h12M18 29h7",
    "chart": "M6 6v36h36M13 32l8-9 7 5 12-15M32 13h8v8",
    "trophy": "M15 6h18v13a9 9 0 0 1-18 0zM15 10H7v3a8 8 0 0 0 8 8M33 10h8v3a8 8 0 0 1-8 8M24 28v8M15 42h18M19 42v-6h10v6",
    "car": "M5 32v-8l7-3 6-9h14l7 9 4 3v8h-5M31 32H17M10 32H5M13.5 28a4 4 0 1 0 0 8a4 4 0 1 0 0-8M34.5 28a4 4 0 1 0 0 8a4 4 0 1 0 0-8M12 21h27",
    "run": "M30 5a4 4 0 1 0 0 8a4 4 0 1 0 0-8M12 20l8-6 8 3-6 12 9 5-2 10M22 29l-5 7H7M28 17l5 7h7",
}


def card(x, y, w, h, icon=None, strong=False):
    fill, edge = (BONE, BONE) if strong else (PANEL, EDGE)
    out = f'<rect x="{x + 1}" y="{y + 1}" width="{w - 2}" height="{h - 2}" rx="14" fill="{fill}" stroke="{edge}" stroke-width="1.5"/>'
    if icon:
        out += (
            f'<path transform="translate({x + 18} {y + 18})" d="{ICONS[icon]}" fill="none" stroke="{BONE}" '
            'stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>'
        )
    return out


def work():
    quiet = "#4A4641"
    body = [
        card(0, 0, 632, 236, strong=True),
        text(28, 48, "Label Verification System", 28, INK, "bold"),
        text(604, 48, "Live at Alltech", 22, quiet, "body", "end"),
        text(26, 156, "2,000+", 74, INK, "title"),
        text(28, 196, "labels checked every day", 23, quiet),
        text(392, 156, "30+", 74, INK, "title"),
        text(394, 196, "mismatches caught", 23, quiet),
    ]
    results = [
        (648, 0, 312, "Full Credit", "Winner", 46, "Kentucky PFM Challenge,", "savings category"),
        (0, 252, 308, "Drawing reader", "93%", 62, "accurate on tags it's", "confident about"),
        (324, 252, 308, "Agent fleet", "10 min", 54, "away, and my PC", "starts coding"),
        (648, 252, 312, "Cost agent", "1,000", 62, "past requests to check", "against. In progress"),
    ]
    for x, y, w, title, big, size, one, two in results:
        body += [
            card(x, y, w, 236),
            text(x + 24, y + 48, title, 26, BONE, "bold"),
            text(x + 23, y + 134, big, size, BONE, "title"),
            text(x + 24, y + 177, one, 22, SOFT),
            text(x + 24, y + 205, two, 22, SOFT),
        ]
    small = [
        ("chart", "Portfolio", "engine"), ("alarm", "Scan to Stop", "alarm"), ("news", "Daily AI", "digest"),
        ("trophy", "Hackathons", ""), ("car", "Detailing", "business"), ("run", "Morning", "runs"),
    ]
    size, gap = 147, 15.6
    for i, (icon, one, two) in enumerate(small):
        x = round(i * (size + gap), 1)
        body += [card(x, 504, size, size, icon), text(x + 18, 504 + (103 if two else 127), one, 19.5, BONE, "bold")]
        if two:
            body.append(text(x + 18, 504 + 127, two, 19.5, BONE, "bold"))
    save("work.svg", 652, "What I build and what I'm into", body)


def step(x, y, w, h, title, *lines, strong=False):
    fill, first, rest = (BONE, INK, "#4A4641") if strong else (PANEL, BONE, SOFT)
    edge = "" if strong else f' stroke="{EDGE}" stroke-width="1.5"'
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{fill}"{edge}/>']
    top = y + h / 2 - len(lines) * 13 + 9
    out.append(text(x + 20, top, title, 25, first, "bold"))
    for i, line in enumerate(lines, 1):
        out.append(text(x + 20, top + 27 * i, line, 20.5, rest))
    return "".join(out)


def arrow(*points):
    (x0, y0), (x1, y1) = points[-2:]
    dx, dy = (x1 > x0) - (x1 < x0), (y1 > y0) - (y1 < y0)
    head = f"M{x1 - 9 * dx - 6 * dy} {y1 - 9 * dy - 6 * dx}L{x1} {y1}L{x1 - 9 * dx + 6 * dy} {y1 - 9 * dy + 6 * dx}"
    line = "M" + "L".join(f"{x} {y}" for x, y in points)
    return f'<path d="{line}{head}" fill="none" stroke="{SOFT}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>'


def label_system():
    body = [
        backdrop(488),
        step(32, 32, 270, 100, "Sign in", "RFID badge"),
        arrow((308, 82), (339, 82)),
        step(345, 32, 270, 100, "Scan the batch", "QR code on its card"),
        arrow((621, 82), (652, 82)),
        step(658, 32, 270, 100, "Scan the label", "one by one"),
        arrow((793, 138), (793, 170)),
        step(32, 176, 896, 92, "Match or mismatch", "Compared on the spot, so nobody has to check by eye", strong=True),
        arrow((167, 274), (167, 318)),
        step(32, 324, 270, 132, "Locked history", "PostgreSQL with", "row-level security"),
        step(345, 324, 270, 132, "Works offline", "SQLite keeps scans if", "the network drops"),
        step(658, 324, 270, 132, "Updates itself", "from GitHub, after", "every test passes"),
    ]
    save("label-system.svg", 488, "How the label verification system works", body)


if __name__ == "__main__":
    header()
    work()
    label_system()
