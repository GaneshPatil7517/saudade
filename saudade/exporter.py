"""Standalone single-file HTML5 game exporter for GitHub Pages deployment."""

from __future__ import annotations

import json
from pathlib import Path

from saudade.models import WorldSpec

WEB_DIR = Path(__file__).resolve().parent.parent / "web"


def export_standalone_html(
    spec: WorldSpec,
    out_path: Path | str | None = None,
    *,
    web_dir: Path | None = None,
) -> str:
    """Bundle a verified WorldSpec with the HTML5 Canvas runtime into one standalone HTML file."""
    source_dir = web_dir if web_dir is not None else WEB_DIR
    html_template = (source_dir / "index.html").read_text(encoding="utf-8")
    css_text = (source_dir / "styles.css").read_text(encoding="utf-8")
    js_text = (source_dir / "app.js").read_text(encoding="utf-8")

    # Escape '</' inside JSON so an embedded string cannot terminate a <script> block.
    safe_json = json.dumps(spec.to_dict(), indent=2).replace("</", "<\\/")

    bundled = html_template.replace(
        '<link rel="stylesheet" href="./styles.css" />',
        f"<style>\n{css_text}\n  </style>",
    ).replace(
        '<script type="module" src="./app.js"></script>',
        (
            f"<script>\nwindow.__SAUDADE_WORLD_SPEC__ = {safe_json};\n</script>\n"
            f'  <script type="module">\n{js_text}\n  </script>'
        ),
    )

    if out_path is not None:
        target = Path(out_path)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(bundled, encoding="utf-8")

    return bundled
