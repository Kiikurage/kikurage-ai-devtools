#!/bin/sh
set -eu
mkdir -p thumbs
for f in photos/*.jpg; do
  magick "$f" -thumbnail 320x320 "thumbs/$(basename "$f")"
done
