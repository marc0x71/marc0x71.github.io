"""Generate share images for the Zola blog's TOML-front-matter articles."""

import argparse
from pathlib import Path
import re
import textwrap
import tomllib
import unicodedata

from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / "content"
OUTPUT = ROOT / "static" / "social-cards"
WIDTH, HEIGHT = 1200, 630
MARGIN = 110


def render_card(title, site_title, font_path):
    image = Image.new("RGB", (WIDTH, HEIGHT), "#1d2021")
    draw = ImageDraw.Draw(image)
    draw.rounded_rectangle((62, 62, 1138, 568), radius=24, fill="#282828",
                           outline="#504945", width=2)
    draw.rounded_rectangle((MARGIN, 108, MARGIN + 62, 114), radius=3, fill="#b8bb26")

    label_font = ImageFont.truetype(font_path, 34)
    missing_glyph = bytes(label_font.getmask("\uffff"))
    title = "".join(
        char for char in title
        if unicodedata.category(char) != "So"
        or bytes(label_font.getmask(char)) != missing_glyph
    )
    title = re.sub(r"\s+([?!,.;:])", r"\1", title)

    # The monospace font lets us wrap to the available width before measuring height.
    title = title.replace("`", "")
    title = " ".join(title.split())
    for size in (72, 64, 56, 48, 40):
        font = ImageFont.truetype(font_path, size)
        columns = int((WIDTH - 2 * MARGIN) / font.getlength("M"))
        lines = textwrap.wrap(title, width=columns)
        if len(lines) <= 5 and len(lines) * (size + 12) <= 320:
            break
    else:
        lines = textwrap.wrap(title, width=columns, max_lines=5, placeholder="…")

    line_height = size + 12
    top = 306 - (len(lines) - 1) * line_height / 2
    for index, line in enumerate(lines):
        draw.text((MARGIN, top + index * line_height), line, font=font,
                  fill="#fbf1c7", anchor="lm")

    draw.line((MARGIN, 468, WIDTH - MARGIN, 468), fill="#504945", width=2)
    draw.text((MARGIN, 512), site_title, font=label_font,
              fill="#b8bb26", anchor="lm")
    return image


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--font", default="JetBrainsMono-Bold.ttf",
                        help="JetBrains Mono Bold font file")
    args = parser.parse_args()
    site_title = tomllib.loads((ROOT / "config.toml").read_text(encoding="utf-8"))["title"]

    count = 0
    for source in sorted((CONTENT / "blog").rglob("*.md")):
        if source.name.split(".", 1)[0] == "_index":
            continue
        markdown = source.read_text(encoding="utf-8")
        front_matter, boundary, _ = markdown.removeprefix("+++\n").partition("\n+++\n")
        if not markdown.startswith("+++\n") or not boundary:
            raise ValueError(f"{source}: expected TOML front matter")
        metadata = tomllib.loads(front_matter)
        if metadata.get("draft"):
            continue

        target = OUTPUT / source.relative_to(CONTENT).with_name(source.name + ".png")
        target.parent.mkdir(parents=True, exist_ok=True)
        render_card(metadata["title"], site_title, args.font).save(target, optimize=True)
        count += 1

    print(f"Generated {count} social cards.")


if __name__ == "__main__":
    main()
