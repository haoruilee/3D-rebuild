#!/usr/bin/env python3
"""Generate a self-contained offline HTML A/B wipe slider for matched-camera visual review."""

from __future__ import annotations

import argparse
import base64
import html
import mimetypes
import pathlib


def encode_data_uri(path: pathlib.Path) -> str:
    mime, _ = mimetypes.guess_type(str(path))
    mime = mime or "image/png"
    b64 = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:{mime};base64,{b64}"


def build_html(before_uri: str, after_uri: str, title: str, before_label: str, after_label: str) -> str:
    esc_title = html.escape(title)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1"/>
<title>{esc_title}</title>
<style>
  body {{ margin: 0; background: #090d16; color: #f8fafc; font-family: system-ui, sans-serif; display: flex; flex-direction: column; align-items: center; min-height: 100vh; padding: 24px; box-sizing: border-box; }}
  h1 {{ font-size: 18px; margin: 0 0 14px; font-weight: 600; }}
  .stage {{ position: relative; max-width: 1280px; width: 100%; overflow: hidden; border-radius: 10px; border: 1px solid #334155; user-select: none; background: #020617; }}
  .stage img {{ display: block; width: 100%; height: auto; pointer-events: none; }}
  .overlay {{ position: absolute; inset: 0; width: 50%; overflow: hidden; border-right: 2px solid #f59e0b; }}
  .badge {{ position: absolute; top: 12px; padding: 4px 10px; border-radius: 6px; background: rgba(2,6,23,0.82); font-size: 12px; letter-spacing: 0.03em; }}
  .badge.left {{ left: 12px; color: #fde68a; }}
  .badge.right {{ right: 12px; color: #bae6fd; }}
  input[type=range] {{ width: min(640px, 92vw); margin-top: 16px; accent-color: #f59e0b; cursor: ew-resize; }}
</style>
</head>
<body>
  <h1>{esc_title}</h1>
  <div class="stage" id="stage">
    <img src="{after_uri}" alt="After"/>
    <div class="overlay" id="overlay">
      <img src="{before_uri}" id="beforeImg" alt="Before"/>
    </div>
    <span class="badge left">{html.escape(before_label)}</span>
    <span class="badge right">{html.escape(after_label)}</span>
  </div>
  <input type="range" id="slider" min="0" max="100" value="50" aria-label="Comparison wipe"/>
  <script>
    const stage = document.getElementById('stage');
    const overlay = document.getElementById('overlay');
    const beforeImg = document.getElementById('beforeImg');
    const slider = document.getElementById('slider');
    function syncWidth() {{ beforeImg.style.width = stage.clientWidth + 'px'; }}
    window.addEventListener('resize', syncWidth);
    window.addEventListener('load', syncWidth);
    slider.addEventListener('input', (e) => {{ overlay.style.width = e.target.value + '%'; }});
    syncWidth();
  </script>
</body>
</html>
"""


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--before", required=True, help="Reference / before image path")
    parser.add_argument("--after", required=True, help="Rendered / after image path")
    parser.add_argument("--title", default="Matched-Camera A/B Inspection")
    parser.add_argument("--before-label", default="Reference / Before")
    parser.add_argument("--after-label", default="3D Reconstruction / After")
    parser.add_argument("--out", required=True, help="Output self-contained .html file")
    args = parser.parse_args()

    before_uri = encode_data_uri(pathlib.Path(args.before))
    after_uri = encode_data_uri(pathlib.Path(args.after))
    doc = build_html(before_uri, after_uri, args.title, args.before_label, args.after_label)

    out_path = pathlib.Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(doc, encoding="utf-8")
    print(f"Generated offline A/B comparison page at {out_path}")


if __name__ == "__main__":
    main()
