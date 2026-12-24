"""Draws the graphics on my GitHub profile.

    pip install uharfbuzz
    python graphics/build.py

Text is drawn as outlines, because GitHub doesn't load fonts inside images.
"""

from pathlib import Path

import uharfbuzz as hb

HERE = Path(__file__).parent
WIDTH = 960

# Every graphic comes in two versions, for GitHub's light and dark pages.
THEMES = {
    "light": {"text": "#17181A", "soft": "#656A72", "edge": "#D5D8DD", "silver": "#EDEFF2", "line": "#A9AEB6", "silvers": ("#2E333A", "#868D97")},
    "dark": {"text": "#F1F3F5", "soft": "#9CA2AB", "edge": "#343A43", "silver": "#2A3038", "line": "#8B919A", "silvers": ("#8E959F", "#F1F3F5")},
}


def load(name):
    return hb.Font(hb.Face(hb.Blob.from_file_path(str(HERE / "fonts" / f"{name}.ttf"))))


FONTS = {"light": load("Archivo-Light"), "bold": load("Archivo-SemiBold"), "body": load("Archivo-Regular")}


def measure(words, size, font="body", track=0):
    buf = hb.Buffer()
    buf.add_str(words)
    buf.guess_segment_properties()
    hb.shape(FONTS[font], buf)
    return sum(p.x_advance for p in buf.glyph_positions) * size / FONTS[font].face.upem + track * (len(words) - 1)


def text(x, y, words, size, color, font="body", anchor="start", track=0):
    """Return `words` as SVG outlines with the baseline at y. `track` adds space between letters."""
    face = FONTS[font]
    buf = hb.Buffer()
    buf.add_str(words)
    buf.guess_segment_properties()
    hb.shape(face, buf)
    scale = size / face.face.upem
    width = measure(words, size, font, track)
    x -= {"start": 0, "middle": width / 2, "end": width}[anchor]
    parts, pen = [], 0
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        outline = draw(face, info.codepoint)
        if outline:
            parts.append(f'<path transform="translate({pen + pos.x_offset} {pos.y_offset})" d="{outline}"/>')
        pen += pos.x_advance + track / scale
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


def save(name, height, title, body, width=WIDTH):
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img">'
        f"<title>{title}</title>{''.join(body)}</svg>\n"
    )
    (HERE / name).write_text(svg)


def panel(t, width, height):
    return f'<rect x="1" y="1" width="{width - 2}" height="{height - 2}" rx="14" fill="none" stroke="{t["edge"]}" stroke-width="1.5"/>'


DOTS = {  # 5 by 7 letters, one string per row
    "A": ".###. #...# #...# ##### #...# #...# #...#", "D": "####. #...# #...# #...# #...# #...# ####.",
    "E": "##### #.... #.... ####. #.... #.... #####", "F": "##### #.... #.... ####. #.... #.... #....",
    "G": ".###. #...# #.... #.### #...# #...# .###.", "I": "##### ..#.. ..#.. ..#.. ..#.. ..#.. #####",
    "N": "#...# ##..# ##..# #.#.# #..## #..## #...#", "O": ".###. #...# #...# #...# #...# #...# .###.",
    "R": "####. #...# #...# ####. #.#.. #..#. #...#", "U": "#...# #...# #...# #...# #...# #...# .###.",
    "&": ".##.. #..#. #.#.. .#... #.#.# #..#. .##.#", " ": "... ... ... ... ... ... ...",
}


def dot_matrix(words, y, pitch, fill):
    """Centred dot-matrix lettering with its top at y."""
    widths = [len(DOTS[c].split()[0]) for c in words]
    x = (WIDTH - (sum(widths) + len(words) - 1) * pitch) / 2
    out = []
    for c, width in zip(words, widths):
        for row, line in enumerate(DOTS[c].split()):
            out += [
                f'<circle cx="{x + (col + 0.5) * pitch:.1f}" cy="{y + (row + 0.5) * pitch:.1f}" r="{pitch * 0.4:.1f}"/>'
                for col, mark in enumerate(line) if mark == "#"
            ]
        x += (width + 1) * pitch
    return f'<g fill="{fill}">{"".join(out)}</g>'


def header(theme, t):
    top, mid = t["silvers"]
    save(f"header-{theme}.svg", 172, "AI engineer and founder", [
        f'<defs><linearGradient id="metal" gradientUnits="userSpaceOnUse" x1="0" x2="{WIDTH}" y1="0" y2="0">'
        f'<stop offset="0" stop-color="{top}"/><stop offset=".5" stop-color="{mid}"/><stop offset="1" stop-color="{top}"/></linearGradient>'
        '<linearGradient id="fade" gradientUnits="userSpaceOnUse" x1="150" x2="810" y1="0" y2="0">'
        f'<stop offset="0" stop-color="{t["line"]}" stop-opacity="0"/><stop offset=".5" stop-color="{t["line"]}"/>'
        f'<stop offset="1" stop-color="{t["line"]}" stop-opacity="0"/></linearGradient></defs>',
        dot_matrix("AI ENGINEER & FOUNDER", 34, 7.2, "url(#metal)"),
        '<rect x="150" y="112" width="660" height="1.5" fill="url(#fade)"/>',
        text(480, 150, "AGENTS   ·   MCP   ·   EVALS   ·   VISION   ·   FINE-TUNING", 17, t["soft"], anchor="middle", track=2.6),
    ])


def arrow(color, *points):
    (x0, y0), (x1, y1) = points[-2:]
    dx, dy = (x1 > x0) - (x1 < x0), (y1 > y0) - (y1 < y0)
    head = f"M{x1 - 7 * dx - 5 * dy} {y1 - 7 * dy - 5 * dx}L{x1} {y1}L{x1 - 7 * dx + 5 * dy} {y1 - 7 * dy + 5 * dx}"
    line = "M" + "L".join(f"{x:.1f} {y}" for x, y in points)
    return f'<path d="{line}{head}" fill="none" stroke="{color}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>'


CARDS = {  # title, tag, two lines about it, how it works, stack, results
    "label-system": (
        "Label Verification System", "Live · Company project",
        ("Checks every label against its batch card.", "Replaced a paper log and a check by eye."),
        ("Badge", "Batch QR", "Label", "*Match"),
        "React · Supabase · PostgreSQL · SQLite",
        (("2,000+", "labels checked a day"), ("30+", "mismatches caught")),
    ),
    "invoice-agent": (
        "Invoice Approval Agent", "Live demo",
        ("Reads invoices and matches them to orders.", "Tested code, not AI, makes the final call."),
        ("PDF", "Reader", "Matcher", "*Rules"),
        "Python · Claude · MCP · PostgreSQL · AWS",
        (("0 of 20", "attack invoices paid"), ("$0.0027", "to check one invoice")),
    ),
    "drawing-reader": (
        "Drawing Reader", "Company project · Private code",
        ("Pulls instrument tags out of engineering", "drawings that exist only as images."),
        ("Drawing", "OCR", "Vision", "*Tags"),
        "OCR · Vision models",
        (("93%", "right on confident tags"), ("$0.08", "a drawing, was $0.23")),
    ),
    "full-credit": (
        "Full Credit", "Won its category",
        ("Shows Kentucky teachers what their pension", "is worth, and what changes if they leave."),
        ("Career", "Pension", "Savings", "*Plan"),
        "JavaScript · HTML · GitHub Actions",
        (("123", "checks on the math"), ("1 file", "that works offline")),
    ),
}


def cards(theme, t):
    width, height = 600, 462
    for name, (title, tag, about, steps, stack, numbers) in CARDS.items():
        body = [
            panel(t, width, height),
            text(32, 48, tag.upper(), 15.5, t["soft"], track=2.2),
            text(31, 100, title, 35, t["text"], "bold", track=-0.4),
            text(32, 140, about[0], 23, t["soft"]),
            text(32, 170, about[1], 23, t["soft"]),
        ]
        sizes = [measure(s.strip("*"), 20) + 30 for s in steps]
        gap, x = (536 - sum(sizes)) / (len(steps) - 1), 32
        for i, (label, size) in enumerate(zip(steps, sizes)):
            last = label.startswith("*")
            fill, edge = (t["silver"], t["line"]) if last else ("none", t["edge"])
            body.append(f'<rect x="{x:.1f}" y="204" width="{size:.1f}" height="46" rx="9" fill="{fill}" stroke="{edge}" stroke-width="1.5"/>')
            body.append(text(x + size / 2, 234, label.strip("*"), 20, t["text"], anchor="middle"))
            if not last:
                body.append(arrow(t["line"], (x + size + 10, 227), (x + size + gap - 10, 227)))
            x += size + gap
        body += [
            text(32, 296, stack, 20, t["soft"]),
            f'<path d="M32 324H568" stroke="{t["edge"]}" stroke-width="1.5"/>',
        ]
        for x, (big, small) in zip((32, 312), numbers):
            body += [text(x - 1, 386, big, 45, t["text"], track=-0.8), text(x, 422, small, 21, t["soft"])]
        save(f"{name}-{theme}.svg", height, title, body, width)


def how_it_works(theme, t):
    def step(x, y, w, h, title, *lines, strong=False):
        fill, edge = (t["silver"], t["line"]) if strong else ("none", t["edge"])
        top = y + h / 2 - len(lines) * 13 + 9
        return "".join(
            [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{fill}" stroke="{edge}" stroke-width="1.5"/>', text(x + 22, top, title, 25, t["text"], "bold")]
            + [text(x + 22, top + 27 * i, line, 21, t["soft"]) for i, line in enumerate(lines, 1)]
        )

    save(f"label-steps-{theme}.svg", 428, "How the label verification system works", [
        step(1, 1, 296, 100, "Sign in", "RFID badge"),
        arrow(t["line"], (303, 51), (326, 51)),
        step(332, 1, 296, 100, "Scan the batch", "QR code on its card"),
        arrow(t["line"], (634, 51), (657, 51)),
        step(663, 1, 296, 100, "Scan the label", "one by one"),
        arrow(t["line"], (811, 108), (811, 140)),
        step(1, 147, 958, 92, "Match or mismatch", "Compared on the spot, so nobody has to check by eye", strong=True),
        arrow(t["line"], (149, 246), (149, 286)),
        step(1, 293, 296, 132, "Locked history", "PostgreSQL with", "row-level security"),
        step(332, 293, 296, 132, "Works offline", "SQLite keeps scans if", "the network drops"),
        step(663, 293, 296, 132, "Updates itself", "from GitHub, after", "every test passes"),
    ])


if __name__ == "__main__":
    for theme, t in THEMES.items():
        header(theme, t)
        cards(theme, t)
        how_it_works(theme, t)
