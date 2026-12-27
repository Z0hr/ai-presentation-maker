"""Build an offline comparison board using Python's standard library."""

import argparse
import re
from pathlib import Path


BORDERS = [
    ("Hairline", "M14 14H626V346H14Z"),
    ("Double inset", "M14 14H626V346H14Z M22 22H618V338H22Z"),
    ("Open corners", "M14 67V14H77 M563 14H626V67 M626 293V346H563 M77 346H14V293"),
    ("Long and short corners", "M14 110V14H156 M595 14H626V45 M626 250V346H484 M45 346H14V315"),
    ("Chamfered", "M37 14H603L626 37V323L603 346H37L14 323V37Z"),
    ("Stepped", "M14 96V32H36V14H604V32H626V264 M626 280V328H604V346H36V328H14V112"),
    ("Layered angles", "M14 103V14H103Z M14 78L78 14 M626 257V346H537Z M626 282L562 346"),
    ("Open diagonal", "M14 300V14H462 M626 60V346H178 M14 335L45 304 M595 56L626 25"),
    ("Rounded", "M40 14H600Q626 14 626 40V320Q626 346 600 346H40Q14 346 14 320V40Q14 14 40 14Z"),
    ("Wave edge", "M14 30Q125 4 230 22T430 22T626 17 M14 343Q140 314 250 339T450 339T626 333"),
    ("Parallel stripes", "M14 18H626 M14 27H626 M14 333H626 M14 342H626"),
    ("Structural rails", "M14 14H626V28H14Z M14 332H230V346H14Z"),
    ("Editorial rule", "M22 20V340 M22 20H178 M22 340H140 M552 340H626"),
    ("Technical ticks", "M14 44V14H44 M54 14H66 M76 14H88 M626 44V14H596 M586 14H574 M564 14H552 M14 316V346H44 M54 346H66 M626 316V346H596 M586 346H574"),
    ("Ornamented", "M14 73Q72 72 73 14H567Q568 72 626 73V287Q568 288 567 346H73Q72 288 14 287Z M24 58Q58 57 58 24 M582 336Q583 303 616 302"),
    ("Quiet asymmetric edge", "M14 48V14H110 M14 14L47 47 M626 312V346H510"),
]

PALETTES = [
    ("Night blue", "#101b2e", "#243953", "#f1f6ff", "#83c5f3"),
    ("Parchment", "#f4e9d6", "#e2d3ba", "#292323", "#86402c"),
    ("Greenhouse", "#102821", "#284338", "#ecf9eb", "#a9da91"),
    ("Gallery", "#17181b", "#35363b", "#f5f3ef", "#d4b075"),
    ("High contrast", "#f8fafc", "#dce7f2", "#172739", "#145484"),
    ("Deep violet", "#211633", "#392b53", "#fcf6ff", "#d8b4ff"),
    ("Graphite and red", "#251b1c", "#432a2a", "#fff3ef", "#ff9e89"),
    ("Warm neutral", "#f5efea", "#e6d9cb", "#302523", "#714a33"),
]

TYPE = [
    ("Modern", "Arial, sans-serif", "Verdana, sans-serif"),
    ("Editorial", "Georgia, serif", "Arial, sans-serif"),
    ("Elegant", "Baskerville, Georgia, serif", "Trebuchet MS, sans-serif"),
    ("Futuristic", "Space Mono, monospace", "Arial, sans-serif"),
    ("Engineering", "Trebuchet MS, sans-serif", "Courier New, monospace"),
    ("Academic", "Times New Roman, serif", "Georgia, serif"),
    ("Bold", "Impact, Arial Black, sans-serif", "Arial, sans-serif"),
    ("Soft", "Verdana, sans-serif", "Trebuchet MS, sans-serif"),
    ("Minimal", "Arial, sans-serif", "Arial, sans-serif"),
    ("Archive", "Palatino, Georgia, serif", "Times New Roman, serif"),
    ("Expressive", "Courier New, monospace", "Trebuchet MS, sans-serif"),
    ("Clean", "Tahoma, sans-serif", "Verdana, sans-serif"),
]

GEOMETRY = [
    ("Simple rules", '<path d="M345 84H593M345 180H593M345 276H593" fill="none"/>'),
    ("Angled split", '<path d="M442 0H640V360H342Z"/>'),
    ("Bold stripes", '<path d="M451 0H477L375 360H349Z M510 0H640V360H408Z"/>'),
    ("Waves", '<path d="M335 254Q416 60 503 169T640 90V360H335Z"/>'),
    ("Orbits", '<circle cx="498" cy="178" r="114" fill="none"/><circle cx="498" cy="178" r="82" fill="none"/><circle cx="573" cy="216" r="18"/>'),
    ("Modular tiles", '<path d="M353 62H466V167H353Z M481 62H594V167H481Z M353 182H594V296H353Z"/>'),
    ("Organic shapes", '<path d="M420 76C477 0 608 95 589 173S585 300 481 289 339 182 420 76Z"/>'),
    ("Technical grid", '<path d="M368 69H600V292H368Z M426 69V292M485 69V292M543 69V292M368 125H600M368 180H600M368 236H600" fill="none"/>'),
    ("Layered planes", '<path d="M371 111H546V297H371Z"/><path d="M415 67H590V253H415Z" opacity=".62"/>'),
    ("Print columns", '<path d="M365 68H591V91H365Z M365 119H426V288H365Z M447 119H511V288H447Z M532 119H591V288H532Z"/>'),
    ("Gallery frames", '<path d="M353 66H598V226H353Z M426 251H525V297H426Z M370 83H581V210H370Z" fill="none"/>'),
    ("Full bleed", '<path d="M383 0H640V360H383Z"/><circle cx="523" cy="177" r="98" opacity=".6"/>'),
    ("Type as geometry", '<text x="363" y="249" font-size="170" font-weight="800" stroke="none">Aa</text>'),
    ("Connected nodes", '<path d="M387 201L487 114 564 249" fill="none"/><circle cx="387" cy="201" r="25"/><circle cx="487" cy="114" r="29"/><circle cx="564" cy="249" r="22"/>'),
    ("Subject motif", '<path d="M484 68L591 179 484 290 377 179Z M484 121L542 179 484 237 426 179Z" fill-rule="evenodd"/>'),
    ("Curve and line", '<path d="M380 289V81H591 M391 254Q468 77 597 233" fill="none"/>'),
]


def color(value):
    if not re.fullmatch(r"#[0-9a-fA-F]{6}", value):
        raise argparse.ArgumentTypeError("Use a color in #RRGGBB form.")
    return value


def luminance(value):
    channels = [int(value[i:i+2], 16) / 255 for i in (1, 3, 5)]
    converted = [v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4 for v in channels]
    return sum(a * b for a, b in zip(converted, (.2126, .7152, .0722)))


def contrast(a, b):
    light, dark = sorted((luminance(a), luminance(b)), reverse=True)
    return (light + .05) / (dark + .05)


def board(title, theme, content=None):
    import json
    catalog = {
        "border": {"B00": ["Frameless", ""]} | {f"B{i:02}": entry for i, entry in enumerate(BORDERS, 1)},
        "palette": {f"C{i:02}": entry for i, entry in enumerate([("Project colors", *theme), *PALETTES])},
        "type": {f"T{i:02}": entry for i, entry in enumerate(TYPE, 1)},
        "geometry": {f"G{i:02}": entry for i, entry in enumerate(GEOMETRY, 1)},
    }
    catalog["geometry"].update({
        "G17": ["Isometric", '<path d="M380 140L490 75 600 140 490 205Z M380 140V260L490 325V205M600 140V260L490 325" fill="none"/>'],
        "G18": ["Contours", '<ellipse cx="495" cy="180" rx="110" ry="145" fill="none"/><ellipse cx="495" cy="180" rx="85" ry="110" fill="none"/><ellipse cx="495" cy="180" rx="60" ry="75" fill="none"/>'],
        "G19": ["Polygon field", '<path d="M380 110L450 70 520 110 520 190 450 230 380 190Z M520 190L590 150 630 210 590 290 520 270Z" fill="none"/>']
    })
    data = {"title": title, "catalog": catalog, "content": content or {}}
    payload = json.dumps(data, ensure_ascii=True).replace("<", "\\u003c")
    template = Path(__file__).resolve().parent.parent / "assets" / "visual-studio.html"
    return template.read_text(encoding="utf-8").replace("/*__DATA__*/", payload)


def main():
    import json
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--title", default="Design study")
    parser.add_argument("--content", type=Path, help="JSON with opener, evidence, image and close text; optional image_data data URI")
    for role, default in zip(("base", "surface", "text", "accent"), PALETTES[0][1:]):
        parser.add_argument(f"--{role}", type=color, default=default)
    options = parser.parse_args()
    theme = options.base, options.surface, options.text, options.accent
    if not options.title.strip():
        parser.error("Title cannot be empty.")
    if min(contrast(options.text, c) for c in theme[:2]) < 4.5:
        parser.error("Text must reach 4.5:1 contrast on both base and surface.")
    content = json.loads(options.content.read_text(encoding="utf-8")) if options.content else {}
    if not isinstance(content, dict):
        parser.error("Content must be a JSON object.")
    options.output.write_text(board(options.title, theme, content), encoding="utf-8")


if __name__ == "__main__":
    main()
