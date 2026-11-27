#!/usr/bin/env bash
# Clone the upstream sources the generator reads into $1 (default ./.sources).
set -euo pipefail
DEST="${1:-.sources}"
mkdir -p "$DEST"; cd "$DEST"
for b in forever live classic_era classic_anniversary classic; do
  rm -rf "ui_$b" "bir_$b"
  git clone -q --depth 1 -b "$b" https://github.com/Gethe/wow-ui-source "ui_$b"   # ~40 MB each
  (cd "ui_$b" && git log -1 --format=%s > .build)
  git clone -q --depth 1 -b "$b" https://github.com/Ketho/BlizzardInterfaceResources "bir_$b"
done
rm -rf vscode-wow-api
git clone -q --depth 1 https://github.com/Ketho/vscode-wow-api vscode-wow-api
rm -rf fz
git clone -q --depth 1 https://github.com/FuzzyStatic/blizzard fz   # Battle.net endpoint list
echo "sources ready in $DEST"
