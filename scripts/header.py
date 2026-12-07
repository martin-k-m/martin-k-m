"""Build the profile header: header/header-dark.svg and header/header-light.svg.

A quiet animated banner. Two light fields drift behind the text, three orbits turn on the right, and the text
fades in once. Every animation is SMIL inside the SVG, so it plays where GitHub shows the image, and every element
is drawn at its resting state first, so the banner reads the same where animation does not run.

Run: python3 scripts/header.py
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "header"
W, H = 1200, 400
FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Inter', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, 'SF Mono', 'JetBrains Mono', Menlo, Consolas, monospace"

THEMES = {
    "dark": dict(bg="#0A0D14", text="#F4F6FB", sub="#A7B1C2", faint="#6B778A", grid="#FFFFFF", grid_op="0.05",
                 orbit="#FFFFFF", orbit_op="0.16", blue="#4285F4", violet="#7C5CFF", blob_op="0.55", dot="#FFFFFF"),
    "light": dict(bg="#F7F8FB", text="#0B1220", sub="#47546A", faint="#7A8699", grid="#0B1220", grid_op="0.06",
                  orbit="#0B1220", orbit_op="0.14", blue="#4285F4", violet="#7C5CFF", blob_op="0.22", dot="#0B1220"),
}


def fade(begin, dur="0.9s"):
    return f'<animate attributeName="opacity" values="0;1" dur="{dur}" begin="{begin}" fill="freeze"/>'


def build(t):
    cx, cy = 935, 200
    orbits = [(170, 62, -18, 11), (122, 44, 24, 17), (80, 30, -40, 25)]
    orbit_svg = ""
    for i, (rx, ry, rot, dur) in enumerate(orbits):
        path = (f"M {cx - rx} {cy} a {rx} {ry} 0 1 0 {2 * rx} 0 a {rx} {ry} 0 1 0 {-2 * rx} 0")
        orbit_svg += (
            f'<g transform="rotate({rot} {cx} {cy})">'
            f'<path id="o{i}" d="{path}" fill="none" stroke="{t["orbit"]}" stroke-opacity="{t["orbit_op"]}" stroke-width="1"/>'
            f'<circle r="{4 - i * 0.6:.1f}" fill="{t["blue"] if i != 1 else t["violet"]}">'
            f'<animateMotion dur="{dur}s" repeatCount="indefinite" rotate="auto"><mpath href="#o{i}"/></animateMotion>'
            f'</circle></g>'
        )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="t d">
<title id="t">Martin Muskov</title>
<desc id="d">Member of Technical Staff at Quarter and CTO at Achilles. Electrical engineering at UC Santa Cruz. Builds systems software: a programming language, storage engines, consensus, and open tools for money.</desc>
<defs>
  <clipPath id="r"><rect width="{W}" height="{H}" rx="18"/></clipPath>
  <radialGradient id="gb"><stop offset="0" stop-color="{t["blue"]}" stop-opacity="{t["blob_op"]}"/><stop offset="1" stop-color="{t["blue"]}" stop-opacity="0"/></radialGradient>
  <radialGradient id="gv"><stop offset="0" stop-color="{t["violet"]}" stop-opacity="{t["blob_op"]}"/><stop offset="1" stop-color="{t["violet"]}" stop-opacity="0"/></radialGradient>
  <radialGradient id="core"><stop offset="0" stop-color="{t["blue"]}" stop-opacity="0.9"/><stop offset="1" stop-color="{t["blue"]}" stop-opacity="0"/></radialGradient>
  <pattern id="dots" width="24" height="24" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r="1" fill="{t["grid"]}" fill-opacity="{t["grid_op"]}"/></pattern>
</defs>
<g clip-path="url(#r)">
  <rect width="{W}" height="{H}" fill="{t["bg"]}"/>
  <rect width="{W}" height="{H}" fill="url(#dots)"/>
  <circle cx="980" cy="120" r="300" fill="url(#gb)">
    <animate attributeName="cx" values="980;900;1010;980" dur="22s" repeatCount="indefinite"/>
    <animate attributeName="cy" values="120;180;90;120" dur="22s" repeatCount="indefinite"/>
  </circle>
  <circle cx="760" cy="360" r="260" fill="url(#gv)">
    <animate attributeName="cx" values="760;840;700;760" dur="28s" repeatCount="indefinite"/>
    <animate attributeName="cy" values="360;300;380;360" dur="28s" repeatCount="indefinite"/>
  </circle>
  {orbit_svg}
  <circle cx="{cx}" cy="{cy}" r="34" fill="url(#core)">
    <animate attributeName="r" values="30;38;30" dur="6s" repeatCount="indefinite"/>
  </circle>
  <circle cx="{cx}" cy="{cy}" r="5" fill="{t["dot"]}"/>
  <g opacity="1">{fade("0.1s")}
    <text x="72" y="96" font-family="{MONO}" font-size="15" letter-spacing="2.4" fill="{t["faint"]}">SYSTEMS · DATA · MONEY</text>
  </g>
  <g opacity="1">{fade("0.25s")}
    <text x="68" y="182" font-family="{FONT}" font-size="76" font-weight="700" letter-spacing="-2.4" fill="{t["text"]}">Martin Muskov</text>
  </g>
  <rect x="72" y="206" width="132" height="3" rx="1.5" fill="{t["blue"]}">
    <animate attributeName="width" values="0;132" dur="1.1s" begin="0.5s" fill="freeze"/>
  </rect>
  <g opacity="1">{fade("0.6s")}
    <text x="72" y="256" font-family="{FONT}" font-size="24" font-weight="600" fill="{t["text"]}">Member of Technical Staff at Quarter  ·  CTO at Achilles</text>
  </g>
  <g opacity="1">{fade("0.85s")}
    <text x="72" y="298" font-family="{FONT}" font-size="19" fill="{t["sub"]}">Electrical engineering at UC Santa Cruz. I build systems software:</text>
    <text x="72" y="326" font-family="{FONT}" font-size="19" fill="{t["sub"]}">a programming language, storage engines, consensus, and open tools for money.</text>
  </g>
</g>
</svg>
'''


def main():
    OUT.mkdir(exist_ok=True)
    for name, t in THEMES.items():
        (OUT / f"header-{name}.svg").write_text(build(t))
        print("wrote", OUT / f"header-{name}.svg")


if __name__ == "__main__":
    main()
