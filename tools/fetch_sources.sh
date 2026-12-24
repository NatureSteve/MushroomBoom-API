#!/usr/bin/env bash
# Clone the upstream sources the generator reads into $1 (default ./.sources).
# Extra arguments replace the default branches, e.g. test builds: fetch_sources.sh /tmp/ptr forever_ptr ptr2
set -euo pipefail
DEST="${1:-.sources}"
mkdir -p "$DEST"; cd "$DEST"
shift || true
[ $# -gt 0 ] || set -- forever live classic_era classic_anniversary classic
for b in "$@"; do
  rm -rf "ui_$b" "bir_$b"
  git clone -q --depth 1 -b "$b" https://github.com/Gethe/wow-ui-source "ui_$b"   # ~40 MB each
  (cd "ui_$b" && git log -1 --format=%s > .build)
  git clone -q --depth 1 -b "$b" https://github.com/Ketho/BlizzardInterfaceResources "bir_$b"
done
rm -rf vscode-wow-api
git clone -q --depth 1 https://github.com/Ketho/vscode-wow-api vscode-wow-api
echo "sources ready in $DEST"
