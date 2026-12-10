"""Unit tests for standalone single-file HTML5 export."""

from pathlib import Path
import tempfile
import unittest

from saudade.elicitation import elicit_and_compile, get_preset_input
from saudade.exporter import export_standalone_html
from saudade.models import HappyPlaceKind, MemoryInput


class ExporterTests(unittest.TestCase):
    def test_export_standalone_html_embeds_spec_and_inlines_assets(self) -> None:
        memory = get_preset_input("mermaid")
        spec = elicit_and_compile(memory)

        with tempfile.TemporaryDirectory() as tmpdir:
            out_file = Path(tmpdir) / "index.html"
            html = export_standalone_html(spec, out_file)

            self.assertTrue(out_file.exists())
            self.assertIn("window.__SAUDADE_WORLD_SPEC__", html)
            self.assertIn("Coral Tide Kingdom", html)
            self.assertNotIn('href="./styles.css"', html)
            self.assertNotIn('src="./app.js"', html)

    def test_export_escapes_closing_script_tags_in_story(self) -> None:
        memory = MemoryInput(
            place_name="Safe Tag Spot",
            kind=HappyPlaceKind.PERSONAL_UNMAPPED,
            story="A sunny bench </script> in the afternoon garden.",
        )
        spec = elicit_and_compile(memory)
        html = export_standalone_html(spec)
        self.assertIn("<\\/script>", html)


if __name__ == "__main__":
    unittest.main()
