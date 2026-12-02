"""Standard-library tests for the repository hygiene checks."""

from __future__ import annotations

import importlib.util
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch


SCRIPT_DIR = Path(__file__).resolve().parent


def load(name: str, filename: str):
    spec = importlib.util.spec_from_file_location(name, SCRIPT_DIR / filename)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


PAGES = load("check_pages", "check-pages.py")
NAVIGATION = load("check_readme_navigation", "check-readme-navigation.py")
NUMBERS = load("check_numbers_kept", "check-numbers-kept.py")


class FixtureRepository(unittest.TestCase):
    def setUp(self):
        self.root = Path(self.enterContext(tempfile.TemporaryDirectory()))
        self.git("init", "-q")

    def git(self, *args):
        subprocess.run(["git", *args], cwd=self.root, check=True, capture_output=True)

    def write(self, path, text):
        target = self.root / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
        self.git("add", "--", path)


class PageRules(FixtureRepository):
    def assert_page(self, path: str, text: str, should_pass: bool):
        self.write(path, text)
        errors = PAGES.check(self.root)
        self.assertEqual(not errors, should_pass, "\n".join(errors))
        self.git("rm", "-f", "--", path)

    def test_code_labels(self):
        self.assert_page("README.md", "A P1 result.\n", False)
        self.assert_page("README.md", "A Property 1 result.\n", True)

    def test_launch_stamp(self):
        self.assert_page("README.md", "LAUNCH OK\n", False)
        self.assert_page("README.md", "The launch check passed.\n", True)

    def test_dated_addendum_heading(self):
        self.assert_page("README.md", "## Addendum - 2026-11-24\n", False)
        self.assert_page("README.md", "## Results\nUpdated on 2026-11-24.\n", True)

    def test_version_filename(self):
        self.assert_page("notes-v2.md", "## Notes\n", False)
        self.assert_page("notes.md", "## Notes\n", True)

    def test_long_code_block(self):
        long = "```text\n" + "\n".join(f"line {n}" for n in range(31)) + "\n```\n"
        short = "```text\n" + "\n".join(f"line {n}" for n in range(30)) + "\n```\n"
        self.assert_page("README.md", long, False)
        self.assert_page("README.md", short, True)

    def test_current_status_word_limit_and_date(self):
        self.assert_page("documentation/current-status.md", "word " * 401, False)
        good = "Current status\n2026-11-24\n" + "word " * 397
        self.assert_page("documentation/current-status.md", good, True)
        self.assert_page("documentation/current-status.md", "Status\nNo date\n", False)

    def test_report_result_heading(self):
        self.assert_page("research/reports/example/README.md", "## Methods\n", False)
        self.assert_page("research/reports/example/README.md", "## Result\nPass.\n", True)
        self.assert_page("research/reports/README.md", "## Reports by topic\n", True)

    def test_exact_page_exception(self):
        snapshot = "research/reports/example/source/README.md"
        self.write(".github/scripts/allowed-exceptions.txt", f"{snapshot} # Frozen source inventory\n")
        self.assert_page(snapshot, "## Source files\n", True)
        self.assert_page("research/reports/example/README.md", "## Source files\n", False)


class NavigationRules(FixtureRepository):
    def check_pages(self, pages: dict[str, str]):
        for path, content in pages.items():
            self.write(path, content)
        with patch.object(NAVIGATION, "DIRECTORY_MAPS", {"README.md"}):
            return NAVIGATION.check(self.root)[0]

    def test_missing_link(self):
        errors = self.check_pages({"README.md": "[missing](missing.md)\n"})
        self.assertTrue(any("untracked link target missing.md" in error for error in errors))

    def test_missing_heading(self):
        errors = self.check_pages(
            {"README.md": "[page](page.md#gone)\n", "page.md": "# Present\n"}
        )
        self.assertTrue(any("missing heading page.md#gone" in error for error in errors))

    def test_directory_map_and_reachability(self):
        errors = self.check_pages(
            {
                "README.md": "<!-- directory-map -->\n<!-- /directory-map -->\n",
                "docs/page.md": "# Page\n",
            }
        )
        self.assertTrue(any("directory map is missing docs/" in error for error in errors))
        self.assertTrue(any("docs/page.md is not linked" in error for error in errors))

    def test_good_links_map_and_reachability(self):
        errors = self.check_pages(
            {
                "README.md": (
                    "<!-- directory-map -->\n[docs/](docs/)\n"
                    "[page](docs/page.md#page)\n<!-- /directory-map -->\n"
                ),
                "docs/page.md": "# Page\n",
            }
        )
        self.assertEqual(errors, [])


class NumberRetention(FixtureRepository):

    def test_grouped_number_next_to_word_is_read_whole(self):
        self.assertEqual(NUMBERS.NUMBER.findall("Recovery took4,776.95 seconds."), ["4,776.95"])

    def test_number_is_removed_or_retained(self):
        self.write("research/report.md", "Measured accuracy was 0.71 (26%). Audited 2,000/14,161 records. Recovery took4,776.95 seconds.\n")
        self.git("-c", "user.name=Fixture", "-c", "user.email=fixture@example.com", "-c", "commit.gpgsign=false", "commit", "-qm", "Baseline")
        self.write("research/report.md", "An unrelated accuracy was 0.712 (126%) on 2,001/14,161 records.\n")
        with patch.object(NUMBERS, "ROOT", self.root), patch(
            "sys.argv", ["check-numbers-kept.py", "--base", "HEAD"]
        ):
            self.assertEqual(NUMBERS.main(), 1)
            self.write("documentation/history.md", "The earlier result was 0.71 and 26%. Audited 2,000/14,161 records. Recovery took 4,776.95 seconds.\n")
            self.assertEqual(NUMBERS.main(), 0)


if __name__ == "__main__":
    unittest.main()
