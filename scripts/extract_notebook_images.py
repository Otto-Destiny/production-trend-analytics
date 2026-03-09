#!/usr/bin/env python
"""Export PNG images from executed Jupyter notebook outputs.

Supports:
- Embedded `image/png` outputs (for example Matplotlib inline figures)
- Plotly outputs stored as `application/vnd.plotly.v1+json`
"""

from __future__ import annotations

import argparse
import base64
import json
import sys
from pathlib import Path
from typing import Any

import plotly.graph_objects as go


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Extract PNG images from Jupyter notebook outputs."
    )
    parser.add_argument(
        "notebook",
        type=Path,
        help="Path to the .ipynb file",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("images"),
        help="Output directory for PNG files (default: images)",
    )
    parser.add_argument(
        "--scale",
        type=float,
        default=2.0,
        help="Image scale for Plotly export (default: 2.0)",
    )
    parser.add_argument(
        "--width",
        type=int,
        default=1200,
        help="Fallback width for Plotly export (default: 1200)",
    )
    parser.add_argument(
        "--height",
        type=int,
        default=700,
        help="Fallback height for Plotly export (default: 700)",
    )
    return parser.parse_args()


def _as_text(value: Any) -> str:
    if isinstance(value, list):
        return "".join(value)
    return str(value)


def extract_images(
    notebook_path: Path,
    output_dir: Path,
    scale: float = 2.0,
    fallback_width: int = 1200,
    fallback_height: int = 700,
) -> tuple[int, int]:
    notebook = json.loads(notebook_path.read_text(encoding="utf-8"))
    output_dir.mkdir(parents=True, exist_ok=True)

    saved_count = 0
    error_count = 0

    for cell_idx, cell in enumerate(notebook.get("cells", [])):
        if cell.get("cell_type") != "code":
            continue

        for out_idx, output in enumerate(cell.get("outputs", [])):
            data = output.get("data", {}) if isinstance(output, dict) else {}
            if not data:
                continue

            if "image/png" in data:
                try:
                    image_b64 = _as_text(data["image/png"])
                    image_bytes = base64.b64decode(image_b64)
                    filename = (
                        f"cell_{cell_idx:03d}_output_{out_idx:02d}_matplotlib.png"
                    )
                    (output_dir / filename).write_bytes(image_bytes)
                    saved_count += 1
                except Exception as exc:
                    error_count += 1
                    print(
                        f"[ERROR] cell {cell_idx}, output {out_idx}, image/png: {exc}",
                        file=sys.stderr,
                    )

            if "application/vnd.plotly.v1+json" in data:
                try:
                    fig_json = data["application/vnd.plotly.v1+json"]
                    fig = go.Figure(fig_json, skip_invalid=True)

                    width = (
                        int(fig.layout.width)
                        if getattr(fig.layout, "width", None)
                        else fallback_width
                    )
                    height = (
                        int(fig.layout.height)
                        if getattr(fig.layout, "height", None)
                        else fallback_height
                    )

                    filename = f"cell_{cell_idx:03d}_output_{out_idx:02d}_plotly.png"
                    fig.write_image(
                        str(output_dir / filename),
                        format="png",
                        width=width,
                        height=height,
                        scale=scale,
                    )
                    saved_count += 1
                except Exception as exc:
                    error_count += 1
                    print(
                        f"[ERROR] cell {cell_idx}, output {out_idx}, plotly: {exc}",
                        file=sys.stderr,
                    )

    return saved_count, error_count


def main() -> int:
    args = parse_args()
    if not args.notebook.exists():
        print(f"[ERROR] Notebook not found: {args.notebook}", file=sys.stderr)
        return 2

    saved, errors = extract_images(
        notebook_path=args.notebook,
        output_dir=args.output,
        scale=args.scale,
        fallback_width=args.width,
        fallback_height=args.height,
    )

    print(f"Saved PNG files: {saved}")
    print(f"Export errors: {errors}")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
