"""Polish generated 3D contribution SVGs to match GitHub light/dark canvas."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[2] / "profile-3d-contrib"

DARK_STYLE = """* { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; }
.fill-fg { fill: #e6edf3; }
.stroke-fg { stroke: #e6edf3; }
.fill-bg { fill: transparent; }
.stroke-bg { stroke: #0d1117; }
.fill-strong { fill: #58a6ff; }
.fill-weak { fill: #8b949e; }
.stroke-weak { stroke: #30363d; }
.radar {
stroke-width: 2px;
stroke: #58a6ff;
fill: #58a6ff;
fill-opacity: 0.22;
}
.cont-top-0 { fill: #1f2630; }
.cont-left-0 { fill: #181e27; }
.cont-right-0 { fill: #131820; }
.cont-top-1 { fill: #1f6feb; }
.cont-left-1 { fill: #195bc2; }
.cont-right-1 { fill: #144a9e; }
.cont-top-2 { fill: #388bfd; }
.cont-left-2 { fill: #2b74d6; }
.cont-right-2 { fill: #225fb3; }
.cont-top-3 { fill: #58a6ff; }
.cont-left-3 { fill: #448ae0; }
.cont-right-3 { fill: #3570bd; }
.cont-top-4 { fill: #79c0ff; }
.cont-left-4 { fill: #5da3e6; }
.cont-right-4 { fill: #4787c7; }"""

LIGHT_STYLE = """* { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; }
.fill-fg { fill: #1f2328; }
.stroke-fg { stroke: #1f2328; }
.fill-bg { fill: transparent; }
.stroke-bg { stroke: #ffffff; }
.fill-strong { fill: #0969da; }
.fill-weak { fill: #57606a; }
.stroke-weak { stroke: #d0d7de; }
.radar {
stroke-width: 2px;
stroke: #0969da;
fill: #0969da;
fill-opacity: 0.18;
}
.cont-top-0 { fill: #eaeef2; }
.cont-left-0 { fill: #d8dee4; }
.cont-right-0 { fill: #c8d1da; }
.cont-top-1 { fill: #80ccff; }
.cont-left-1 { fill: #66b3e6; }
.cont-right-1 { fill: #5099cc; }
.cont-top-2 { fill: #388bfd; }
.cont-left-2 { fill: #2b74d6; }
.cont-right-2 { fill: #225fb3; }
.cont-top-3 { fill: #0969da; }
.cont-left-3 { fill: #0757b8; }
.cont-right-3 { fill: #054696; }
.cont-top-4 { fill: #0550ae; }
.cont-left-4 { fill: #044191; }
.cont-right-4 { fill: #033373; }"""


def polish_svg(path: Path, style_body: str) -> None:
    if not path.exists():
        return
    content = path.read_text(encoding="utf-8")
    updated = re.sub(
        r"<style>.*?</style>",
        f"<style>{style_body}</style>",
        content,
        count=1,
        flags=re.DOTALL,
    )
    updated = re.sub(
        r'(<text[^>]*dominant-baseline="auto"\s+)x="3\.12"',
        r'\1x="7.5"',
        updated,
    )
    path.write_text(updated, encoding="utf-8")


if __name__ == "__main__":
    polish_svg(ROOT / "profile-night-view.svg", DARK_STYLE)
    polish_svg(ROOT / "profile-green.svg", LIGHT_STYLE)
