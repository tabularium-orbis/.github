# Brand assets

Start with the [brand book](brand-book.pdf). It covers the mark, colours, type and imagery.

| File | Use |
| --- | --- |
| `tabularium-orbis.png` / `.svg` | Organisation avatar (Bruma Dark tile) |
| `tabularium-orbis-light.*` | Light tile (Bruma Light) |
| `tabularium-orbis-transparent-on-dark.*` | No background, for dark surfaces |
| `tabularium-orbis-transparent-on-light.*` | No background, for light surfaces |
| `brand-book.pdf` | Brand book, 12 pages |
| `tabularium-orbis-brand.fig` | Editable source for the book, social previews and banners. Open it in [OpenPencil](https://openpencil.dev). |
| `social-preview.png` | Organisation social preview (1280×640) |
| `social-preview.svg` | Outlined lockup artwork, without the globe |
| `choros.png` / `choros-rs.png` / `choros-py.png` | GitHub social previews for Go, Rust and Python (1280×640) |
| `banners/*-dark.png` / `*-light.png` | README banners, 1280×400 at 2× |
| `cards/*-dark.png` / `*-light.png` | Library cards for the organisation profile, 640×400 at 2× |
| `favicon.svg` / `favicon-light.svg` | Compact dark and light tiles with PNGs at 16, 32 and 48 px |

![Tabularium Orbis — The world's record office](social-preview.png)

## Layout and sizing

Preserve the optical alignment in the banner. The ring runs from the top of TABULARIUM
to the bottom of the gold rule. Keep the tagline below that span. Scale the whole
composition uniformly so the gap between the ring and wordmark stays intact.

Use the ring thickness as a spacing unit. Leave at least two units around the
visible artwork, including the tagline. The avatar and banner already include
this space. Compact icons use tighter margins for legibility.

Recommended display sizes

| Width | Artwork |
| --- | --- |
| 16–48 px | Compact tile |
| Above 48 px | Standard avatar or transparent monogram |
| 800 px and wider | Full banner when the tagline needs to be readable |

For narrow layouts, pair the monogram with the name and tagline in live text.
Choose the transparent variant by the surface behind it. Keep the gold bar
and stem inside the outer circle and preserve the tilt.

## Colour and typography

Colours come from [Bruma](https://github.com/cesarsl/bruma): `#141414`, `#e1e1e1`, `#f0c674`
(dark) and `#f4f4f4`, `#1d1f21`, `#95670f` (light).

The mark is an orbital T monogram with the T clipped to the outer circle. The lockup uses the supplied outlined wordmark and tagline artwork. `source/banner.svg` is its canonical source.

Use Inter Semi Bold for the uppercase name and Inter Regular for supporting text
when setting live type. Use Hack for codes, code samples, file names and
measurements. The lockup enlarges the original tagline by 12.5%
while keeping its left edge and baseline fixed.

## Code globe

The imagery is an Earth seen from above the equator, tilted 23.4° like the mark. Its
labels are ISO 3166-1 alpha-2 codes. `source/globe.py` draws it, and
`source/coordinates.csv` places each code at the country's most central time zone city
from the public-domain IANA `zone.tab`.

| Library | Centre | Highlight |
| --- | --- | --- |
| Go | 55°W | BR |
| Rust | 15°E | NG |
| Python | 120°E | PH |

```sh
python3 source/globe.py -55 BR > globe.svg
```

## Export

In `tabularium-orbis-brand.fig`, export the "Brand book" frames as one PDF, the
`social/*` frames as PNG at 1×, and the `banner/*` and `card/*` frames as PNG at 2×. Install Inter
and Hack first.

The mark, lockup and icons come from scripts.

Run from the brand directory. If you replace the Figma export, update the tagline
path selector in `source/banner.py` to match the new outline.

```sh
python3 source/final.py
python3 source/banner.py
for name in tabularium-orbis*.svg; do
  magick -background none "$name" "${name%.svg}.png"
done
for name in favicon favicon-light; do
  for size in 16 32 48; do
    magick -background none "$name.svg" -resize "${size}x${size}" "$name-$size.png"
  done
done
```
