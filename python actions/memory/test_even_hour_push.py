import datetime as dt
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import even_hour_push as ehp  # noqa: E402


class ComposePageTests(unittest.TestCase):
    def test_note_appears_under_heading(self):
        page = ehp.compose_page("Testing the memory run.", dt.datetime(2026, 12, 10, 16, 38),
                                ["- Experiment processes running: 0"], "2026-12-10 16:40")
        self.assertIn("## What Claude is doing now\n\nTesting the memory run.\n", page)
        self.assertIn("Note last edited: 2026-12-10 16:38.", page)

    def test_empty_note_gives_placeholder_and_never(self):
        page = ehp.compose_page("  \n", None, [], "2026-12-10 16:40")
        self.assertIn("(Claude has not written a note yet.)", page)
        self.assertIn("Note last edited: never.", page)

    def test_page_ends_with_one_newline(self):
        page = ehp.compose_page("note", None, ["- line", ""], "2026-12-10 16:40")
        self.assertTrue(page.endswith("\n"))
        self.assertFalse(page.endswith("\n\n"))


if __name__ == "__main__":
    unittest.main()
