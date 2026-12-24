"""Draws the graphics on my GitHub profile.

    pip install uharfbuzz
    python graphics/build.py

Text is drawn as outlines, because GitHub doesn't load fonts inside images.
"""

from pathlib import Path

import uharfbuzz as hb

HERE = Path(__file__).parent
WIDTH = 960

INK, BONE, SOFT = "#121212", "#F3EEE6", "#ABA59C"

# Every graphic except the header comes in two versions, for GitHub's light and dark pages.
THEMES = {
    "light": {"panel": "#FBF9F5", "edge": "#D9D2C6", "text": "#191816", "soft": "#676158", "days": ["#ECE7DE", "#CFC5B4", "#A09581", "#625A4D", "#191816"]},
    "dark": {"panel": "#191817", "edge": "#3A3836", "text": BONE, "soft": SOFT, "days": ["#262422", "#4A4640", "#7D766B", "#B8B0A3", BONE]},
}


def load(name):
    return hb.Font(hb.Face(hb.Blob.from_file_path(str(HERE / "fonts" / f"{name}.ttf"))))


FONTS = {"name": load("Archivo-Light"), "title": load("Archivo-ExpandedBlack"), "bold": load("Archivo-SemiBold"), "body": load("Archivo-Regular")}


def measure(words, size, font="body"):
    buf = hb.Buffer()
    buf.add_str(words)
    buf.guess_segment_properties()
    hb.shape(FONTS[font], buf)
    return sum(p.x_advance for p in buf.glyph_positions) * size / FONTS[font].face.upem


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


def save(name, height, title, body, width=WIDTH):
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img">'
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
    save("header.svg", 250, "Noah Emery. I build AI tools.", [
        backdrop(250),
        text(43, 134, "Noah Emery", 104, BONE, "name"),
        f'<path d="M48 172H912" stroke="{BONE}" stroke-opacity=".22" stroke-width="1.5"/>',
        text(48, 214, "I build AI tools.", 27, BONE),
        text(912, 214, "AI engineering intern at Alltech  /  Founder", 23, SOFT, "body", "end"),
    ])


def panel(t, width, height):
    return f'<rect x="1" y="1" width="{width - 2}" height="{height - 2}" rx="14" fill="{t["panel"]}" stroke="{t["edge"]}" stroke-width="1.5"/>'


def arrow(color, *points):
    (x0, y0), (x1, y1) = points[-2:]
    dx, dy = (x1 > x0) - (x1 < x0), (y1 > y0) - (y1 < y0)
    head = f"M{x1 - 7 * dx - 5 * dy} {y1 - 7 * dy - 5 * dx}L{x1} {y1}L{x1 - 7 * dx + 5 * dy} {y1 - 7 * dy + 5 * dx}"
    line = "M" + "L".join(f"{x:.1f} {y}" for x, y in points)
    return f'<path d="{line}{head}" fill="none" stroke="{color}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>'


CARDS = {
    "label-system": (
        "Label Verification System", "Live at Alltech",
        ("Checks every label against its batch card.", "Replaced a paper log and a check by eye."),
        ("Badge", "Batch QR", "Label", "*Match"),
        (("2,000+", "labels checked a day"), ("30+", "mismatches caught")),
    ),
    "invoice-agent": (
        "Invoice Approval Agent", "Live demo",
        ("Reads invoices and matches them to orders.", "Tested code, not AI, makes the final call."),
        ("PDF", "Reader", "Matcher", "*Rules"),
        (("0 of 20", "attack invoices paid"), ("$0.0027", "to check one invoice")),
    ),
    "drawing-reader": (
        "Drawing Reader", "Alltech",
        ("Pulls instrument tags out of engineering", "drawings that exist only as images."),
        ("Drawing", "OCR", "Vision", "*Tags"),
        (("93%", "right on confident tags"), ("$0.08", "a drawing, was $0.23")),
    ),
    "full-credit": (
        "Full Credit", "Won its category",
        ("Shows Kentucky teachers what their pension", "is worth, and what changes if they leave."),
        ("Career", "Pension", "Savings", "*Plan"),
        (("123", "checks on the math"), ("1 file", "that works offline")),
    ),
}


def cards(theme, t):
    width, height = 600, 408
    for name, (title, tag, about, steps, numbers) in CARDS.items():
        body = [
            panel(t, width, height),
            text(32, 58, title, 30, t["text"], "bold"),
            text(568, 57, tag, 21, t["soft"], "body", "end"),
            text(32, 103, about[0], 23.5, t["soft"]),
            text(32, 134, about[1], 23.5, t["soft"]),
        ]
        sizes = [measure(s.strip("*"), 21, "bold") + 32 for s in steps]
        gap, x = (536 - sum(sizes)) / (len(steps) - 1), 32
        for i, (label, size) in enumerate(zip(steps, sizes)):
            strong = label.startswith("*")
            fill, ink = (t["text"], t["panel"]) if strong else ("none", t["text"])
            body.append(f'<rect x="{x:.1f}" y="172" width="{size:.1f}" height="50" rx="9" fill="{fill}" stroke="{t["text"] if strong else t["edge"]}" stroke-width="1.5"/>')
            body.append(text(x + size / 2, 204, label.strip("*"), 21, ink, "bold", "middle"))
            if i < len(steps) - 1:
                body.append(arrow(t["soft"], (x + size + 9, 197), (x + size + gap - 9, 197)))
            x += size + gap
        body.append(f'<path d="M32 260H568" stroke="{t["edge"]}" stroke-width="1.5"/>')
        for x, (big, small) in zip((32, 312), numbers):
            body += [text(x - 1, 328, big, 46, t["text"], "title"), text(x, 366, small, 21.5, t["soft"])]
        save(f"{name}-{theme}.svg", height, title, body, width)


def how_it_works(theme, t):
    def step(x, y, w, h, title, *lines, strong=False):
        fill, first, rest = (t["text"], t["panel"], t["panel"]) if strong else (t["panel"], t["text"], t["soft"])
        top = y + h / 2 - len(lines) * 13 + 9
        return "".join(
            [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{fill}" stroke="{t["edge"]}" stroke-width="1.5"/>', text(x + 22, top, title, 25, first, "bold")]
            + [text(x + 22, top + 27 * i, line, 21, rest) for i, line in enumerate(lines, 1)]
        )

    save(f"label-steps-{theme}.svg", 428, "How the label verification system works", [
        step(1, 1, 296, 100, "Sign in", "RFID badge"),
        arrow(t["soft"], (303, 51), (326, 51)),
        step(332, 1, 296, 100, "Scan the batch", "QR code on its card"),
        arrow(t["soft"], (634, 51), (657, 51)),
        step(663, 1, 296, 100, "Scan the label", "one by one"),
        arrow(t["soft"], (811, 108), (811, 140)),
        step(1, 147, 958, 92, "Match or mismatch", "Compared on the spot, so nobody has to check by eye", strong=True),
        arrow(t["soft"], (149, 246), (149, 286)),
        step(1, 293, 296, 132, "Locked history", "PostgreSQL with", "row-level security"),
        step(332, 293, 296, 132, "Works offline", "SQLite keeps scans if", "the network drops"),
        step(663, 293, 296, 132, "Updates itself", "from GitHub, after", "every test passes"),
    ])


def activity(theme, t, total, weeks):
    """Draw a year of contributions. `weeks` is a list of weeks, each a list of (weekday, date, count)."""
    left, top, size = 32, 134, 13.2
    gap = (896 - size) / (len(weeks) - 1)
    counts = sorted(c for week in weeks for _, _, c in week if c)
    cuts = [counts[len(counts) * q // 4] for q in (1, 2, 3)] if counts else []
    body = [
        panel(t, WIDTH, 304),
        text(30, 82, f"{total:,}", 58, t["text"], "title"),
        text(30 + measure(f"{total:,}", 58, "title") + 18, 80, "contributions in the last year", 25, t["soft"]),
    ]
    month = None
    for i, week in enumerate(weeks):
        x = left + i * gap
        for weekday, date, count in week:
            level = 0 if not count else 1 + sum(count > c for c in cuts)
            body.append(f'<rect x="{x:.1f}" y="{top + weekday * gap:.1f}" width="{size}" height="{size}" rx="3" fill="{t["days"][level]}"/>')
        name = week[0][1].strftime("%b")
        if name != month:
            if month and i < len(weeks) - 2:
                body.append(text(x, 276, name, 19, t["soft"]))
            month = name
    save(f"activity-{theme}.svg", 304, f"{total:,} contributions in the last year", body)


if __name__ == "__main__":
    header()
    for theme, t in THEMES.items():
        cards(theme, t)
        how_it_works(theme, t)
