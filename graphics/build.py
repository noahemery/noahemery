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
    save("header.svg", 380, "Noah Emery. I build AI tools.", [
        backdrop(380),
        text(37, 226, "Noah Emery", 124, BONE, "name"),
        text(44, 306, "I build AI tools.", 34, BONE),
        text(916, 306, "AI engineering intern at Alltech", 25, SOFT, "body", "end"),
    ])


ICONS = {  # drawn on a 48 by 48 grid
    "fleet": "M6 8h36v24H6zM18 40h12M24 32v8M15 16l5 4-5 4M24 24h8",
    "alarm": "M24 14a14 14 0 1 0 0 28a14 14 0 1 0 0-28M24 20v8l5 4M6 14l8-7M42 14l-8-7",
    "drawing": "M8 6h22l10 10v26H8zM30 6v10h10M15 25h6M27 25h6M24 22a3 3 0 1 0 0 6a3 3 0 1 0 0-6M15 34h18",
    "cost": "M12 5h24v38l-6-4-6 4-6-4-6 4zM18 15h12M18 22h12M18 29h7",
    "chart": "M6 6v36h36M13 32l8-9 7 5 12-15M32 13h8v8",
    "trophy": "M15 6h18v13a9 9 0 0 1-18 0zM15 10H7v3a8 8 0 0 0 8 8M33 10h8v3a8 8 0 0 1-8 8M24 28v8M15 42h18M19 42v-6h10v6",
    "car": "M5 32v-8l7-3 6-9h14l7 9 4 3v8h-5M31 32H17M10 32H5M13.5 28a4 4 0 1 0 0 8a4 4 0 1 0 0-8M34.5 28a4 4 0 1 0 0 8a4 4 0 1 0 0-8M12 21h27",
    "run": "M30 5a4 4 0 1 0 0 8a4 4 0 1 0 0-8M12 20l8-6 8 3-6 12 9 5-2 10M22 29l-5 7H7M28 17l5 7h7",
}


def tiles():
    items = [
        ("fleet", "Agent fleet", "AI coders on my PC"),
        ("alarm", "Scan to Stop", "an alarm I can't ignore"),
        ("drawing", "Drawing reader", "reads P&ID tags"),
        ("cost", "Cost agent", "finds what's missing"),
        ("chart", "Portfolio engine", "with a six-person team"),
        ("trophy", "Hackathons", "four and counting"),
        ("car", "Detailing", "a business I ran"),
        ("run", "Morning runs", "how I start the day"),
    ]
    size, gap, body = 228, 16, []
    for i, (icon, title, line) in enumerate(items):
        x, y = i % 4 * (size + gap), i // 4 * (size + gap)
        body.append(f'<rect x="{x + 1}" y="{y + 1}" width="{size - 2}" height="{size - 2}" rx="14" fill="{PANEL}" stroke="{EDGE}" stroke-width="1.5"/>')
        body.append(f'<path transform="translate({x + 20} {y + 22}) scale(1.35)" d="{ICONS[icon]}" fill="none" stroke="{BONE}" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"/>')
        body.append(text(x + 20, y + 174, title, 25, BONE, "bold"))
        body.append(text(x + 20, y + 203, line, 18.5, SOFT))
    save("tiles.svg", 2 * size + gap, "What I build and what I'm into", body)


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
        backdrop(732),
        text(40, 104, "2,000+", 76, BONE, "title"),
        text(42, 142, "labels verified every day", 24, SOFT),
        text(520, 104, "30+", 76, BONE, "title"),
        text(522, 142, "mismatches caught since launch", 24, SOFT),

        text(40, 214, "In the label room", 22, SOFT, "bold"),
        step(40, 232, 262, 104, "Sign in", "RFID badge"),
        arrow((308, 284), (343, 284)),
        step(349, 232, 262, 104, "Scan the batch", "QR code on its card"),
        arrow((617, 284), (652, 284)),
        step(658, 232, 262, 104, "Scan the label", "one by one"),

        arrow((789, 342), (789, 376)),
        step(40, 382, 880, 92, "Match or mismatch", "Compared on the spot, so nobody has to check by eye", strong=True),
        arrow((171, 480), (171, 554)),

        text(204, 540, "Behind it", 22, SOFT, "bold"),
        step(40, 560, 262, 132, "Locked history", "PostgreSQL with", "row-level security"),
        step(349, 560, 262, 132, "Works offline", "SQLite keeps scans if", "the network drops"),
        step(658, 560, 262, 132, "Updates itself", "from GitHub, after", "every test passes"),
    ]
    save("label-system.svg", 732, "How the label verification system works", body)


if __name__ == "__main__":
    header()
    tiles()
    label_system()
