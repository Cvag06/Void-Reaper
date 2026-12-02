#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"

# Install Plasma Theme

data="${XDG_DATA_HOME:-$HOME/.local/share}"
mkdir -p "$data/plasma/desktoptheme" "$data/color-schemes"
cp -a plasma/desktoptheme/Void-Reaper "$data/plasma/desktoptheme/"
cp color-schemes/VoidReaper.colors "$data/color-schemes/"
echo 'Installed. Select Void Reaper in System Settings.'

# Install Window Decorations

AURORAE_DIR="$HOME/.local/share/aurorae/themes"

mkdir -p "$AURORAE_DIR"

cp -a aurorae/themes/Void-Reaper "$AURORAE_DIR/"

echo "Installed Void Reaper window decorations"