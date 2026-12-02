
from pathlib import Path
import json

Project_Root = Path(__file__).resolve().parent
Theme_Root = Project_Root / "plasma/desktoptheme/Void-Reaper"
Color_Schemes = Project_Root / "color-schemes"


Void_Black = "#06060D"
Abyss = "#0B0918"
Dark_Violet = "#17102B"
Hover_Color = "#29154A"
Violet_Border = "#39216B"
Reaper_Purple = "#8424F5"
Electric_Violet = "#A855FF"
Ghost_Lavender = "#CFC0F5"
Ghost_White = "#F4F0FF"



for directory in ["widgets", "dialogs"]:
    (Theme_Root / directory).mkdir(
        parents=True,
        exist_ok=True
    )

Color_Schemes.mkdir(parents=True, exist_ok=True)


metadata = {
    "KPlugin": {
        "Id": "Void-Reaper",
        "Name": "Void Reaper",
        "Version": "0.1.0",
        "Description": "Void Reaper KDE Plasma Theme",
        "License": "MIT"
    }
}

(Theme_Root / "metadata.json").write_text(
    json.dumps(metadata, indent=4),
    encoding="utf-8"
)

plasma_config = """[Settings]
FallbackTheme=breeze-dark
"""

(Theme_Root / "plasmarc").write_text(
    plasma_config,
    encoding="utf-8"
)

def hex_to_rgb(color):
    """Convert a HEX colour into KDE's RGB format."""

    color = color.lstrip("#")

    red = int(color[0:2], 16)
    green = int(color[2:4], 16)
    blue = int(color[4:6], 16)

    return f"{red},{green},{blue}"


color_groups = {
    "Window": Abyss,
    "View": Void_Black,
    "Button": Dark_Violet,
    "Tooltip": Abyss,
    "Selection": Reaper_Purple,
    "Complementary": Abyss
}

color_scheme = """[General]
Name=Void Reaper
"""

for group, background in color_groups.items():

    color_scheme += f"""
[Colors:{group}]
BackgroundNormal={hex_to_rgb(background)}
BackgroundAlternate={hex_to_rgb(Dark_Violet)}
ForegroundNormal={hex_to_rgb(Ghost_White)}
ForegroundInactive={hex_to_rgb(Ghost_Lavender)}
DecorationFocus={hex_to_rgb(Electric_Violet)}
DecorationHover={hex_to_rgb(Reaper_Purple)}
ForegroundLink={hex_to_rgb(Electric_Violet)}
"""

(Theme_Root / "colors").write_text(
    color_scheme,
    encoding="utf-8"
)


(Color_Schemes / "VoidReaper.colors").write_text(
    color_scheme,
    encoding="utf-8"
)


def create_frame(prefix, index, background, border):

    prefix = f"{prefix}-" if prefix else ""
    offset = index * 40

    svg = [
        f'<g transform="translate({offset} 0)" '
        f'fill="{background}">'
    ]

    svg.append(f"""
        <rect
            id="{prefix}center"
            x="8"
            y="8"
            width="16"
            height="16"
        />
    """)


    edges = [
        ("top",    8,  0, 16,  8, "M8 .5H24"),
        ("bottom", 8, 24, 16,  8, "M8 31.5H24"),
        ("left",   0,  8,  8, 16, "M.5 8V24"),
        ("right", 24,  8,  8, 16, "M31.5 8V24")
    ]

    for name, x, y, width, height, path in edges:

        svg.append(f"""
        <g id="{prefix}{name}">
            <rect
                x="{x}"
                y="{y}"
                width="{width}"
                height="{height}"
            />

            <path
                d="{path}"
                fill="none"
                stroke="{border}"
            />
        </g>
        """)

    corners = [
        (
            "topleft",
            "M0 8Q0 0 8 0V8Z",
            "M.5 8Q.5 .5 8 .5"
        ),
        (
            "topright",
            "M24 0Q32 0 32 8H24Z",
            "M24 .5Q31.5 .5 31.5 8"
        ),
        (
            "bottomleft",
            "M0 24Q0 32 8 32V24Z",
            "M.5 24Q.5 31.5 8 31.5"
        ),
        (
            "bottomright",
            "M24 24H32Q32 32 24 32Z",
            "M31.5 24Q31.5 31.5 24 31.5"
        )
    ]

    for name, shape, outline in corners:

        svg.append(f"""
        <g id="{prefix}{name}">
            <path d="{shape}" />

            <path
                d="{outline}"
                fill="none"
                stroke="{border}"
            />
        </g>
        """)

    svg.append("</g>")

    return "\n".join(svg)


def create_svg(name, states):

    frames = []

    for index, state in enumerate(states):

        prefix, background, border = state

        frames.append(
            create_frame(
                prefix,
                index,
                background,
                border
            )
        )

    body = "\n".join(frames)
    width = len(states) * 40

    svg = f"""<?xml version="1.0" encoding="UTF-8"?>
<svg
    xmlns="http://www.w3.org/2000/svg"
    width="{width}"
    height="40"
    viewBox="0 0 {width} 40"
>
    {body}
</svg>
"""

    output = Theme_Root / f"{name}.svg"

    output.write_text(svg, encoding="utf-8")

    print(f"[OK] Generated {name}.svg")


background_assets = [
    "widgets/panel-background",
    "widgets/background",
    "widgets/tooltip",
    "dialogs/background"
]

for asset in background_assets:

    create_svg(
        asset,
        [
            ("", Abyss, Violet_Border)
        ]
    )


create_svg(
    "widgets/button",
    [
        ("normal", Dark_Violet, Violet_Border),
        ("hover", Hover_Color, Electric_Violet),
        ("pressed", Reaper_Purple, Electric_Violet),
        ("focus", Dark_Violet, Electric_Violet)
    ]
)


create_svg(
    "widgets/tasks",
    [
        ("normal", Abyss, Violet_Border),
        ("hover", Hover_Color, Reaper_Purple),
        ("focus", Hover_Color, Electric_Violet),
        ("minimized", Abyss, Violet_Border),
        ("attention", Violet_Border, Electric_Violet)
    ]
)


create_svg(
    "widgets/lineedit",
    [
        ("base", Void_Black, Violet_Border),
        ("focus", Void_Black, Electric_Violet),
        ("hover", Void_Black, Reaper_Purple)
    ]
)


print()
print("========================================")
print(" Void Reaper - Build Complete")
print("========================================")
print()
print(f"Theme directory: {Theme_Root}")
print(f"Colour schemes:  {Color_Schemes}")
