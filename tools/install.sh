#!/bin/sh
# Install OperationPostern into the Hearts of Iron IV user mod folder.
# Usage: sh tools/install.sh [destination-mod-folder]
set -eu

SCRIPT_DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
ROOT_DIR=$(dirname -- "$SCRIPT_DIR")

if [ "${1:-}" != "" ]; then
    DEST="$1"
else
    DEST="${HOI4_USER_DIR:-$HOME/Documents/Paradox Interactive/Hearts of Iron IV}/mod"
fi

if [ ! -d "$ROOT_DIR/OperationPostern" ]; then
    echo "ERROR: OperationPostern/ folder not found next to tools/ (run from the unpacked delivery root)." >&2
    exit 1
fi

mkdir -p "$DEST"
rm -rf "$DEST/OperationPostern"
cp -R "$ROOT_DIR/OperationPostern" "$DEST/OperationPostern"
if [ -f "$ROOT_DIR/OperationPostern.mod" ]; then
    cp "$ROOT_DIR/OperationPostern.mod" "$DEST/OperationPostern.mod"
fi

echo "Installed:"
echo "  $DEST/OperationPostern/"
echo "  $DEST/OperationPostern.mod"
echo "Enable 'Operation Postern' in the Hearts of Iron IV launcher, then start a 1936 game."
