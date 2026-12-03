#!/usr/bin/env python3
import os
import re
import shutil
import tempfile

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

DATA = Path(
    os.environ.get("XDG_DATA_HOME", Path.home() / ".local/share")
)

SOURCE = DATA / "icons/YAMIS"
TARGET = ROOT / "icons/Void-Reaper"




PALETTE = {
    "#d8dee9": "#B580FF",
    "#d1d1d1": "#B580FF",
    "#9c4444": "#8424F5",
    "#666666": "#7950B3",
    "#999999": "#A875E8",
    "#f5f7fa": "#DCC2FF",  
}

COLOUR_PATTERN = re.compile(r"#[0-9a-fA-F]{6}(?![0-9a-fA-F])")


def replace_colour(match):
    colour = match.group(0)

    return PALETTE.get(colour.lower(), colour)


def recolour_icons(theme_dir):
    count = 0

    for icon in theme_dir.rglob("*.svg"):

        if icon.is_symlink() or not icon.is_file():
            continue

        original = icon.read_text(encoding="utf-8")

        updated = COLOUR_PATTERN.sub(
            
            replace_colour,
            original
        )
        updated = updated.replace(
            'id="current-color-scheme"',
            'id="void-reaper-color-scheme"'
        )

        updated = updated.replace(
            "id='current-color-scheme'",
            "id='void-reaper-color-scheme'"
        )
        

        if updated != original:
            icon.write_text(updated, encoding="utf-8")
            count += 1

    return count


def update_metadata(theme_dir):
    index = theme_dir / "index.theme"
    content = index.read_text(encoding="utf-8")

    content = re.sub(
        r"^Name=.*$",
        "Name=Void Reaper Icons",
        content,
        count=1,
        flags=re.M
    )

    content = re.sub(
        r"^Comment=.*$",
        "Comment=Void Reaper recolour of YAMIS by dirn",
        content,
        count=1,
        flags=re.M
    )

    content = re.sub(
        r"^Inherits=(.*)$",
        remove_cosmic,
        content,
        count=1,
        flags=re.M
    )

    content = re.sub(
    r"^FollowsColorScheme=.*$",
    "FollowsColorScheme=false",
    content,
    count=1,
    flags=re.M
)

    index.write_text(content, encoding="utf-8")


def remove_cosmic(match):
    themes = match.group(1).split(",")

    inherited_themes = [
        theme for theme in themes
        if theme.strip() != "Cosmic"
    ]

    return "Inherits=" + ",".join(inherited_themes)

def remove_cache(theme_dir):
    cache = theme_dir / "icon-theme.cache"

    if cache.exists() or cache.is_symlink():
        cache.unlink()

def save_theme(theme_dir):

    if TARGET.is_symlink():
        raise SystemExit(
            f"Refusing to replace symlink: {TARGET}"
        )

    if TARGET.exists():
        shutil.rmtree(TARGET)

    theme_dir.rename(TARGET)

def main():

    if not (SOURCE / "index.theme").is_file():
        raise SystemExit(f"YAMIS not found: {SOURCE}")

    TARGET.parent.mkdir(parents=True, exist_ok=True)

    print("Building Void Reaper icon theme...")

    with tempfile.TemporaryDirectory(dir=TARGET.parent) as temp:

        theme_dir = Path(temp) / "theme"

        print("Copying YAMIS icons...")

        shutil.copytree(
            SOURCE,
            theme_dir,
            symlinks=True
        )

        print("Applying Void Reaper colour palette...")
        count = recolour_icons(theme_dir)

        update_metadata(theme_dir)
        remove_cache(theme_dir)
        save_theme(theme_dir)

    print(f"Recoloured {count} SVG files")
    print(f"Icon theme saved to: {TARGET}")
    print("Void Reaper icon build complete")


if __name__ == "__main__":
    main()
