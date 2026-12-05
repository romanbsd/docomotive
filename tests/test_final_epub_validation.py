"""Validate the final artifact and keep checker failures distinct from findings."""

from io import BytesIO
from pathlib import Path
import json
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from lxml import etree
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from build import opf_metadata
from common import file_digest, write_epub
from figure_cleanup import repack_png
from pipeline import run_ace
from regression import check_acceptance
from render_text import notes_html


class FinalEpubTests(unittest.TestCase):
    def test_repack_preserves_dimensions_alpha_pixels_and_physical_resolution(self):
        image = Image.new("RGBA", (80, 70), (3, 7, 23, 180))
        image.paste((51, 80, 110, 240), (9, 10, 39, 50))
        stream = BytesIO()
        image.save(stream, format="PNG", compress_level=0, dpi=(300, 300))
        original = stream.getvalue()
        candidate = repack_png(original)
        self.assertLess(len(candidate), len(original))
        with Image.open(BytesIO(candidate)) as decoded:
            self.assertEqual(decoded.size, image.size)
            self.assertEqual(decoded.convert("RGBA").tobytes(), image.tobytes())
            self.assertAlmostEqual(decoded.info["dpi"][0], 300, places=1)

    def test_metadata_describes_visual_content_without_claiming_text_equivalence(self):
        book = dict(
            title="Book",
            author="Author",
            language="en",
            publisher="Press",
            date="2000",
            isbn="0062506358",
        )
        raw = opf_metadata(book, {}, "example", has_artwork=True, has_page_list=True)
        meta = etree.fromstring(raw.encode())
        pairs = [
            (m.attrib.get("property"), m.text) for m in meta if "property" in m.attrib
        ]
        self.assertIn(("schema:accessModeSufficient", "textual,visual"), pairs)
        self.assertNotIn(("schema:accessModeSufficient", "textual"), pairs)
        self.assertIn(("pageBreakSource", "urn:isbn:9780062506351"), pairs)

    def test_ace_binds_findings_to_current_epub_hash(self):
        with TemporaryDirectory() as path:
            output = Path(path)
            epub = output / "book.epub"
            epub.write_bytes(b"epub under review")
            report = {
                "earl:result": {"earl:outcome": "fail"},
                "assertions": [
                    {
                        "assertions": [
                            {
                                "earl:result": {"earl:outcome": "fail"},
                                "earl:test": {"dct:title": "example-rule"},
                            }
                        ]
                    }
                ],
            }

            def ace(command, **kwargs):
                target = Path(command[command.index("-o") + 1])
                (target / "report.json").write_text(json.dumps(report))
                return subprocess.CompletedProcess(command, 2)

            with patch("pipeline.subprocess.run", side_effect=ace):
                summary = run_ace(epub, output, "ace")
            self.assertEqual(summary["status"], "findings")
            self.assertEqual(summary["epub_sha256"], file_digest(epub))
            self.assertEqual(summary["rules"], {"example-rule": 1})
            self.assertTrue((output / summary["report"]).is_file())
            with patch(
                "pipeline.subprocess.run",
                return_value=subprocess.CompletedProcess([], 1),
            ):
                with self.assertRaisesRegex(RuntimeError, "exited with status 1"):
                    run_ace(epub, output, "ace")
            failed = json.loads((output / "ace-validation.json").read_text())
            self.assertEqual(failed["status"], "error")
            self.assertNotIn("violations", failed)

    def test_acceptance_checks_rendered_markup(self):
        with TemporaryDirectory() as path:
            epub = Path(path) / "book.epub"
            write_epub(
                epub,
                {
                    "OEBPS/section.xhtml": b'<html xmlns="http://www.w3.org/1999/xhtml"><blockquote/></html>'
                },
            )
            assertion = dict(
                member="OEBPS/section.xhtml", xpath="//h:blockquote", count=1
            )
            self.assertEqual(check_acceptance(epub, [assertion]), 1)
            with self.assertRaisesRegex(ValueError, "expected 2, found 1"):
                check_acceptance(epub, [dict(assertion, count=2)])

    def test_page_note_landmarks_have_distinct_source_labels(self):
        notes = [
            dict(id=f"note-{n}", root_page=n, sources=[{"page": n}], text="Note.")
            for n in (12, 14)
        ]
        markup = notes_html(notes, {"language": "en", "printed_page_offset": -8})
        section = etree.fromstring(
            (
                '<body xmlns:epub="http://www.idpf.org/2007/ops">' + markup + "</body>"
            ).encode()
        )[0]
        self.assertEqual(section.attrib["role"], "doc-endnotes")
        self.assertEqual(
            [aside.attrib["aria-label"] for aside in section.iter("aside")],
            ["Original page 4", "Original page 6"],
        )
