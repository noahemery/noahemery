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


FONTS = {"title": load("Archivo-ExpandedBlack"), "bold": load("Archivo-SemiBold"), "body": load("Archivo-Regular")}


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
        text(40, 236, "NOAH EMERY", 98, BONE, "title"),
        text(44, 306, "I build AI tools.", 38, BONE, "bold"),
        text(916, 306, "AI engineering intern at Alltech", 25, SOFT, "body", "end"),
    ])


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
    label_system()
