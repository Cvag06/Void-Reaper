#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"

data="${XDG_DATA_HOME:-$HOME/.local/share}"

# Install Plasma Theme

mkdir -p "$data/plasma/desktoptheme" "$data/color-schemes"

cp -a plasma/desktoptheme/Void-Reaper "$data/plasma/desktoptheme/"
cp color-schemes/VoidReaper.colors "$data/color-schemes/"

echo "Installed Void Reaper Plasma theme"

# Install Window Decorations

AURORAE_DIR="$data/aurorae/themes"

mkdir -p "$AURORAE_DIR"

cp -a aurorae/themes/Void-Reaper "$AURORAE_DIR/"

echo "Installed Void Reaper window decorations"

# Build and Install Icon Pack

ICON_DIR="$data/icons"

mkdir -p "$ICON_DIR"

python3 icons/build-icons.py

cp -a icons/Void-Reaper "$ICON_DIR/"

# Apply Icon Pack

kwriteconfig6 --file kdeglobals \
    --group Icons \
    --key Theme Void-Reaper

echo "Installed Void Reaper icon pack"

# Install Discord Tray Override

if command -v flatpak >/dev/null 2>&1 &&
    flatpak info com.discordapp.Discord >/dev/null 2>&1; then

    python3 icons/discord/recolor.py

    DISCORD_SOURCE="$(flatpak info --show-location com.discordapp.Discord)"
    OVERLAY="$data/void-reaper/discord-app"

    mkdir -p "$OVERLAY"
    mkdir -p "$data/applications"

    chmod -R u+w "$OVERLAY"
    rm -rf "$OVERLAY"

    mkdir -p "$OVERLAY"

    cp -a --reflink=auto "$DISCORD_SOURCE/files/." "$OVERLAY/"

    TRAY_DIR="$OVERLAY/discord/modules/discord_desktop_core/app/images/systemtray/linux"

    chmod u+w "$TRAY_DIR"

    cp --remove-destination icons/discord/generated/*.png "$TRAY_DIR/"

    printf '%s\n' \
        '[Desktop Entry]' \
        'Name=Discord' \
        'Comment=Discord' \
        "Exec=flatpak run --app-path=\"$OVERLAY\" com.discordapp.Discord %U" \
        'Icon=com.discordapp.Discord' \
        'Type=Application' \
        'Terminal=false' \
        'Categories=Network;InstantMessaging;' \
        'StartupWMClass=discord' \
        'MimeType=x-scheme-handler/discord;' \
        > "$data/applications/com.discordapp.Discord.desktop"

    echo "Installed Void Reaper Discord tray override, Please restart discord to apply"

fi

# Refresh KDE Cache

kbuildsycoca6 --noincremental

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

# Restart Plasma Shell Service

systemctl --user reset-failed plasma-plasmashell.service
systemctl --user restart plasma-plasmashell.service

echo "Restarted Plasma Shell Service"

# Installation Complete

echo ""
echo "========================================"
echo "  Void Reaper installed successfully"
echo "========================================"
echo ""