#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")/.."
fonts=/usr/share/fonts/liberation-sans-fonts
preview() {
  magick -size 1280x640 xc:'#141414' \
    \( tabularium-orbis.png -resize 352x352 \) -geometry +70+144 -composite \
    -font "$fonts/LiberationSans-Bold.ttf" -fill '#e1e1e1' \
    -pointsize 30 -kerning 5 -annotate +464+218 'TABULARIUM ORBIS' \
    -kerning 0 -pointsize 124 -annotate +458+355 "$1" \
    -fill '#f0c674' -draw 'rectangle 464,393 1112,399' \
    -font "$fonts/LiberationSans-Regular.ttf" -fill '#e1e1e1' \
    -pointsize 35 -annotate +464+458 "$2" -depth 8 "$1.png"
}
preview choros 'Offline reference data for Go'
preview choros-rs 'Experimental Rust library for offline data'
