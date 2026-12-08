"""Draws the app icon and logo (no external assets, so they can be regenerated)."""

from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent.parent
ICON = HERE / "scansnack_ix100" / "icon.png"
LOGO = HERE / "scansnack_ix100" / "logo.png"

NAVY = (24, 38, 62)
WHITE = (250, 250, 248)
PAPER = (255, 255, 255)
INK = (198, 205, 214)
GREEN = (52, 199, 122)
ORANGE = (247, 163, 57)
FONT = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"


def page(draw: ImageDraw.ImageDraw, x: int, y: int, w: int, h: int, scale: int) -> None:
    """A sheet with text lines and a green scan beam."""
    draw.rounded_rectangle((x, y, x + w, y + h), radius=6 * scale, fill=PAPER)
    for n in range(4):
        top = y + (18 + n * 15) * scale
        right = x + w - (14 + (n % 2) * 10) * scale
        draw.rounded_rectangle(
            (x + 14 * scale, top, right, top + 5 * scale),
            radius=3 * scale,
            fill=INK,
        )
    beam = y + h - 22 * scale
    draw.rounded_rectangle((x + 8 * scale, beam, x + w - 8 * scale, beam + 5 * scale), radius=3 * scale, fill=GREEN)
    draw.polygon(
        [
            (x + w - 16 * scale, y - 8 * scale),
            (x + w + 4 * scale, y - 8 * scale),
            (x + w + 4 * scale, y + 14 * scale),
        ],
        fill=ORANGE,
    )


def make_icon() -> None:
    scale = 4
    size = 128 * scale
    im = Image.new("RGB", (size, size), NAVY)
    draw = ImageDraw.Draw(im)
    page(draw, 30 * scale, 18 * scale, 60 * scale, 84 * scale, scale)
    im.resize((128, 128), Image.Resampling.LANCZOS).save(ICON)


def make_logo() -> None:
    scale = 4
    im = Image.new("RGB", (250 * scale, 100 * scale), NAVY)
    draw = ImageDraw.Draw(im)
    page(draw, 20 * scale, 16 * scale, 46 * scale, 66 * scale, scale)
    title = ImageFont.truetype(FONT, 30 * scale)
    subtitle = ImageFont.truetype(FONT, 17 * scale)
    draw.text((82 * scale, 26 * scale), "ScanSnack", font=title, fill=WHITE)
    draw.text((84 * scale, 60 * scale), "iX100", font=subtitle, fill=GREEN)
    im.resize((250, 100), Image.Resampling.LANCZOS).save(LOGO)


if __name__ == "__main__":
    make_icon()
    make_logo()
    print(f"wrote {ICON} and {LOGO}")
