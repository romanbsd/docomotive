"""Printed figure-list references resolve to the corresponding image anchors."""

from copy import deepcopy
from io import BytesIO
from pathlib import Path
import sys
import unittest

from lxml import etree
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from figure_cleanup import paperwhite_png_bytes
from figures import link_figure_list
from render_text import block_html


class FigureListLinksTests(unittest.TestCase):
    def setUp(self):
        self.book = {
            "figure_list_pages": [4],
            "printed_page_offset": -10,
            "page_labels": {"30": "21", "31": "22"},
        }
        self.text = {
            "kind": "verse",
            "text": "1, 2, and 3 Examples 18, 19\n4 A long title from 1950\nwith a continuation 21, 22",
            "sources": [{"page": 4}],
            "page_breaks": [],
        }

        def figure(name, number, source_page):
            return {
                "kind": "figure",
                "figure_id": name,
                "image": name + ".png",
                "alt": "Source illustration",
                "list_numbers": [number],
                "source_page": source_page,
                "page_breaks": [],
            }

        self.art = [
            figure("fig-a", 1, 28),
            figure("fig-b", 2, 28),
            figure("fig-c", 3, 29),
            figure("fig-d1", 4, 30),
            figure("fig-d2", 4, 31),
        ]
        self.model = [
            {"chapter": 1, "blocks": [self.text]},
            {"chapter": 2, "blocks": self.art},
        ]

    def test_grouped_and_multipage_entries_link_to_exact_images(self):
        link_figure_list(self.model, self.book)
        doc = etree.fromstring(
            block_html(self.text, self.book, set(), [], "chapter-01.xhtml").encode()
        )
        self.assertEqual(
            [(a.text, a.get("href")) for a in doc.iter("a")],
            [
                ("1", "chapter-02.xhtml#fig-a"),
                ("2", "chapter-02.xhtml#fig-b"),
                ("3", "chapter-02.xhtml#fig-c"),
                ("18", "chapter-02.xhtml#fig-a"),
                ("19", "chapter-02.xhtml#fig-c"),
                ("4 A long title from 1950", "chapter-02.xhtml#fig-d1"),
                ("21", "chapter-02.xhtml#fig-d1"),
                ("22", "chapter-02.xhtml#fig-d2"),
            ],
        )
        self.assertEqual([a.attrib.get("role") for a in doc.iter("a")], [None] * 8)
        for figure in self.art:
            self.assertIn(
                f'<figure id="{figure["figure_id"]}">',
                block_html(figure, self.book, set(), [], "chapter-02.xhtml"),
            )

    def test_mismatched_printed_reference_is_rejected(self):
        self.text["text"] = self.text["text"].replace("21, 22", "21, 23")
        with self.assertRaisesRegex(ValueError, "Unverified figure-list entry"):
            link_figure_list(self.model, self.book)

    def test_disabled_list_leaves_model_unchanged(self):
        original = deepcopy(self.model)
        link_figure_list(self.model, {})
        self.assertEqual(self.model, original)

    def test_paperwhite_gray_levels_preserve_size_and_tones(self):
        ramp = Image.linear_gradient("L")
        packed = paperwhite_png_bytes(ramp)
        self.assertEqual(packed[24], 4)
        with Image.open(BytesIO(packed)) as result:
            self.assertEqual(result.size, ramp.size)
            decoded = result.convert("L")
            self.assertEqual(len(decoded.getcolors()), 16)
            self.assertLessEqual(
                max(
                    abs(a - b)
                    for a, b in zip(
                        ramp.get_flattened_data(), decoded.get_flattened_data()
                    )
                ),
                8,
            )
