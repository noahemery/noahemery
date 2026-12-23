"""Draws the graphics on my GitHub profile.

    pip install uharfbuzz
    python graphics/build.py

Text is drawn as outlines, because GitHub doesn't load fonts inside images.
The header lines are real data: GPS speed against distance for the 14 timed
runs that the Formula Kentucky car (FK07) made at an SCCA autocross on
October 12, 2025. They come from https://github.com/noahemery/telemetry-api.
"""

import json
from pathlib import Path

import uharfbuzz as hb

HERE = Path(__file__).parent
WIDTH = 960

BLUE = "#0033A0"
YELLOW = "#FFD23F"
THEMES = {
    "light": dict(ink="#14213D", soft="#51607A", line="#9AA8C0", box="#EEF2FA", main=BLUE, on_main="#FFFFFF"),
    "dark": dict(ink="#E8EDF7", soft="#A3B0C8", line="#5C6B87", box="#1A2438", main="#7FA6FF", on_main="#0B1220"),
}


def load(name):
    return hb.Font(hb.Face(hb.Blob.from_file_path(str(HERE / "fonts" / f"{name}.ttf"))))


FONTS = {"title": load("BarlowCondensed-Bold"), "bold": load("Barlow-SemiBold"), "body": load("Barlow-Medium")}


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


def header():
    runs = json.loads((HERE / "runs.json").read_text())
    fastest = min(runs, key=lambda r: r["seconds"])
    height, base, tall = 400, 362, 178

    def trace(run):
        length = run["points"][-1][0]
        points = [(d / length * WIDTH, base - v / 100 * tall) for d, v in run["points"]]
        return "M" + "L".join(f"{x:.0f} {y:.1f}" for x, y in points)

    body = [f'<rect width="{WIDTH}" height="{height}" rx="14" fill="{BLUE}"/>']
    body.append(text(44, 112, "Noah Emery", 92, "#FFFFFF", "title"))
    body.append(text(46, 158, "I build AI tools that people use at work.", 32, "#FFFFFF", "body"))
    for run in runs:
        if run is not fastest:
            body.append(f'<path d="{trace(run)}" fill="none" stroke="#A9C1FF" stroke-opacity=".5" stroke-width="1.8" stroke-linejoin="round"/>')
    body.append(f'<path d="{trace(fastest)}" fill="none" stroke="{YELLOW}" stroke-width="4" stroke-linejoin="round"/>')
    body.append(text(46, 386, "Speed of our race car over 14 autocross runs.", 20, "#D5E0FF"))
    body.append(text(914, 386, f"Fastest run, {fastest['seconds']} s", 20, YELLOW, "bold", "end"))
    save("header.svg", height, "Noah Emery", body)


def box(x, y, w, h, lines, t, main=False):
    """A rounded box with a bold first line and plain lines under it."""
    fill = t["main"] if main else t["box"]
    first, rest = (t["on_main"], t["on_main"]) if main else (t["ink"], t["soft"])
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{fill}"/>']
    top = y + h / 2 - (len(lines) - 1) * 15 + 9
    for i, line in enumerate(lines):
        out.append(text(x + w / 2, top + i * 30, line, 27 if i == 0 else 23, first if i == 0 else rest, "bold" if i == 0 else "body", "middle"))
    return "".join(out)


def arrow(points, t):
    (x0, y0), (x1, y1) = points[-2:]
    dx, dy = (x1 > x0) - (x1 < x0), (y1 > y0) - (y1 < y0)
    head = f"M{x1 - 10 * dx - 7 * dy} {y1 - 10 * dy - 7 * dx}L{x1} {y1}L{x1 - 10 * dx + 7 * dy} {y1 - 10 * dy + 7 * dx}"
    line = "M" + "L".join(f"{x} {y}" for x, y in points)
    return f'<path d="{line}{head}" fill="none" stroke="{t["line"]}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'


def label_check(theme, t):
    body = [
        box(0, 75, 200, 110, ["Sign in", "RFID badge"], t),
        arrow([(208, 130), (242, 130)], t),
        box(250, 75, 200, 110, ["Scan twice", "batch card, label"], t),
        arrow([(458, 130), (492, 130)], t),
        box(500, 75, 190, 110, ["Do they", "match?"], t, main=True),
        arrow([(698, 105), (720, 105), (720, 50), (752, 50)], t),
        arrow([(698, 155), (720, 155), (720, 210), (752, 210)], t),
        box(760, 0, 200, 100, ["Yes", "scan recorded"], t),
        box(760, 160, 200, 100, ["No", "mismatch caught"], t),
    ]
    save(f"label-check-{theme}.svg", 260, "How the label check works", body)


def invoice_agent(theme, t):
    body = [
        box(0, 75, 200, 110, ["Read", "the invoice"], t),
        arrow([(208, 130), (242, 130)], t),
        box(250, 75, 200, 110, ["Match", "order and receipt"], t),
        arrow([(458, 130), (492, 130)], t),
        box(500, 75, 190, 110, ["Check rules", "plain code"], t, main=True),
        arrow([(698, 105), (720, 105), (720, 50), (752, 50)], t),
        arrow([(698, 155), (720, 155), (720, 210), (752, 210)], t),
        box(760, 0, 200, 100, ["Pay", "simulated"], t),
        box(760, 160, 200, 100, ["Escalate", "to a person"], t),
    ]
    save(f"invoice-agent-{theme}.svg", 260, "How the invoice agent will work", body)


if __name__ == "__main__":
    header()
    for theme, colors in THEMES.items():
        label_check(theme, colors)
        invoice_agent(theme, colors)
