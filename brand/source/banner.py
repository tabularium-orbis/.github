"""Enlarge the outlined tagline around its left edge and baseline."""
from pathlib import Path


HERE = Path(__file__).resolve().parent
SOURCE = HERE / "banner.svg"
OUTPUT = HERE.parent / "social-preview.svg"


if __name__ == "__main__":
    svg = SOURCE.read_text()
    anchor = '<path d="M510.014 436.368'
    if svg.count(anchor) != 1:
        raise ValueError("Locate the tagline in the updated Figma export")
    transform = 'translate(510 450) scale(1.125) translate(-510 -450)'
    OUTPUT.write_text(svg.replace(anchor, anchor.replace('<path ', f'<path transform="{transform}" ')))
