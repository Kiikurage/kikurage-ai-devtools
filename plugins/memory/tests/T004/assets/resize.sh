#!/bin/sh
set -eu
mkdir -p out
for f in in/*.jpg; do
  magick "$f" -strip -quality 85 "out/$(basename "$f")"
done
