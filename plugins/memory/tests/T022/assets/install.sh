#!/bin/sh
for f in zshrc vimrc gitconfig; do
  ln -sf "$PWD/$f" "$HOME/.$f"
done
