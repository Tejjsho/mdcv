import pathlib
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]


def cli(*args):
    return subprocess.run([sys.executable, str(ROOT / "mdcv"), *map(str, args)],
                          capture_output=True, text=True)


class CliTests(unittest.TestCase):
    def test_list_themes(self):
        result = cli("themes")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.split(), ["minimal", "modern", "studio", "swiss"])

    def test_bad_theme(self):
        result = cli("build", ROOT / "input/cv.md", "-t", "nonexistent-theme")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Unknown theme", result.stderr)

    def test_missing_input(self):
        result = cli("build", ROOT / "not-here.md")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Not a Markdown file", result.stderr)

    def test_duplicate_names(self):
        source = ROOT / "input/cv.md"
        result = cli("build", source, source)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("same PDF filename", result.stderr)

    @unittest.skipUnless(shutil.which("pandoc") and shutil.which("weasyprint"), "PDF tools missing")
    def test_build_all_themes(self):
        with tempfile.TemporaryDirectory() as tmp:
            for theme in ("minimal", "modern", "swiss"):
                dest = pathlib.Path(tmp) / theme
                result = cli("build", ROOT / "input/cv.md", ROOT / "input/letter.md",
                             "-t", theme, "-o", dest)
                self.assertEqual(result.returncode, 0, result.stderr)
                for name in ("cv.pdf", "letter.pdf"):
                    self.assertTrue((dest / name).read_bytes().startswith(b"%PDF-"))
                result = cli("build", ROOT / "input/cv.md", "-o", dest)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn("Output exists", result.stderr)

    @unittest.skipUnless(shutil.which("pandoc") and shutil.which("weasyprint"), "PDF tools missing")
    def test_custom_theme_and_force(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = pathlib.Path(tmp)
            source = folder / "svenska cv.md"
            source.write_text("# Åsa Öberg\n\nKontaktuppgifter\n\n## Erfarenhet\n\nÄr en student.\n", encoding="utf-8")
            theme = folder / "my theme.css"
            theme.write_text(":root { --accent: #008080; }", encoding="utf-8")
            args = ("build", source, "-t", theme, "-o", folder / "out", "--lang", "sv")
            self.assertEqual(cli(*args).returncode, 0)
            self.assertEqual(cli(*args, "--force").returncode, 0)
            self.assertTrue((folder / "out/svenska cv.pdf").read_bytes().startswith(b"%PDF-"))


if __name__ == "__main__":
    unittest.main()
