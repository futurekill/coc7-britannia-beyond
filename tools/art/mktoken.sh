#!/bin/sh
# usage: mktoken.sh in.png out.webp  -> 400px round token with a bronze ring, transparent outside
in="$1"; out="$2"; t=$(mktemp -d)
magick "$in" -resize 400x400^ -gravity center -extent 400x400 "$t/a.png"
magick -size 400x400 xc:none -fill white -draw "circle 200,200 200,8" "$t/m.png"
magick "$t/a.png" "$t/m.png" -alpha off -compose CopyOpacity -composite "$t/c.png"
magick "$t/c.png" \( -size 400x400 xc:none -fill none -stroke '#2C1810' -strokewidth 14 -draw "circle 200,200 200,9" \
  -stroke '#C4A035' -strokewidth 8 -draw "circle 200,200 200,9" -stroke '#7a5a1c' -strokewidth 2 -draw "circle 200,200 200,14" \) \
  -compose over -composite -define webp:alpha-quality=100 -quality 88 "$out"
rm -rf "$t"
