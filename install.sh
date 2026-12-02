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

# Install Fastfetch Configuration

FASTFETCH_DIR="${XDG_CONFIG_HOME:-$HOME/.config}/fastfetch"

mkdir -p "$FASTFETCH_DIR"

# Back up existing configuration
if [[ -f "$FASTFETCH_DIR/config.jsonc" ]]; then
    cp -a "$FASTFETCH_DIR/config.jsonc" \
        "$FASTFETCH_DIR/config.jsonc.backup"
fi

cp -a fastfetch/config.jsonc "$FASTFETCH_DIR/"
cp -a fastfetch/reaper.txt "$FASTFETCH_DIR/"

echo "Installed Void Reaper Fastfetch configuration"