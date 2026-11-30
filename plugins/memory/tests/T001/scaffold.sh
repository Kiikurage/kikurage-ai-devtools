#!/bin/sh
# 作業ディレクトリに、このテストのダミーのプロジェクトを置く。
set -eu
cp -r "$(dirname "$0")/assets/." .
git init -q
