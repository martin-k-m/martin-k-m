"""Build header/trace-light.svg and header/trace-dark.svg from header/uart-name.json.

The file holds the tx line of a UART transmitter sending "MARTIN MUSKOV", sampled once per
clock in Icarus Verilog, with the bytes decoded back from that line.

Run: python3 scripts/trace.py
"""
import json
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "header"
MONO = "ui-monospace, 'SF Mono', 'JetBrains Mono', Menlo, Consolas, monospace"
THEMES = {
    "light": dict(text="#191919", dim="#62666d", line="#0d5bde"),
    "dark": dict(text="#f0f3f6", dim="#9198a1", line="#82adff"),
}
STEP, H = 2, 122


def path(line, high=36, low=76):
    y = lambda c: high if c == "1" else low
    d = [f"M0 {y(line[0])}"]
    for i in range(1, len(line) + 1):
        d.append(f"H{i * STEP}")
        if i < len(line) and line[i] != line[i - 1]:
            d.append(f"V{y(line[i])}")
    return "".join(d)


def build(data, t):
    width = len(data["line"]) * STEP
    frame = data["clocksPerBit"] * STEP * 10
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {H}" width="{width}" height="{H}" '
        f'font-family="{MONO}" text-anchor="middle">',
        "<style>.s{stroke-dasharray:1;animation:d 2.4s cubic-bezier(.45,0,.2,1) both}"
        "@keyframes d{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}"
        "@media (prefers-reduced-motion:reduce){.s{animation:none}}</style>",
    ]
    for f in data["frames"]:
        x = f["at"] * STEP + frame / 2
        if f["char"] == " ":
            parts.append(f'<text x="{x}" y="20" font-size="11" fill="{t["dim"]}">space</text>')
        else:
            parts.append(f'<text x="{x}" y="20" font-size="19" font-weight="700" fill="{t["text"]}">{f["char"]}</text>')
        parts.append(f'<text x="{x}" y="108" font-size="11" fill="{t["dim"]}">0x{f["byte"]:02X}</text>')
    parts.append(f'<path class="s" pathLength="1" fill="none" stroke="{t["line"]}" stroke-width="2.25" d="{path(data["line"])}"/>')
    parts.append("</svg>\n")
    return "".join(parts)


def main():
    data = json.loads((OUT / "uart-name.json").read_text())
    for name, theme in THEMES.items():
        (OUT / f"trace-{name}.svg").write_text(build(data, theme), encoding="utf-8")


if __name__ == "__main__":
    main()
