
#!/usr/bin/env python3

from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parent

SOURCE = (
    ROOT.parent / "Void-Reaper/status/scalable"
)

TARGET = ROOT / "generated"
TARGET.mkdir(parents=True, exist_ok=True)

ICONS = {
    "discord-tray.svg": "tray.png",
    "discord-tray-unread.svg": "tray-unread.png",
    "discord-tray-muted.svg": "tray-muted.png",
    "discord-tray-deafened.svg": "tray-deafened.png",
    "discord-tray-speaking.svg": "tray-speaking.png",
    "discord-tray-connected.svg": "tray-connected.png",
}

for svg, png in ICONS.items():
    subprocess.run(
        [
            "rsvg-convert",
            "--width=24",
            "--height=24",
            "--output", str(TARGET / png),
            str(SOURCE / svg),
        ],
        check=True,
    )

    print(f"Generated: {png}")

print("Void Reaper Discord tray icons generated.")