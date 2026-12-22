
import tempfile
import unittest
from pathlib import Path

from folder_preview import preview_folder


class TestFolderPreview(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.folder = Path(self.temp_dir.name)

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_extra_spaces(self):
        (self.folder / "hello   world.txt").touch()

        results = preview_folder(str(self.folder))

        self.assertEqual(
            results,
            [("hello   world.txt", "hello world.txt")]
        )

    def test_normal_filename(self):
        (self.folder / "photo.jpg").touch()

        results = preview_folder(str(self.folder))

        self.assertEqual(results, [])

    def test_missing_folder(self):
        missing = self.folder / "missing"

        with self.assertRaises(ValueError):
            preview_folder(str(missing))

    def test_skip_subfolders(self):
        (self.folder / "subfolder").mkdir()
        (self.folder / "subfolder" / "test   file.txt").touch()

        results = preview_folder(str(self.folder))

        self.assertEqual(results, [])

    def test_files_remain_unchanged(self):
        original = self.folder / "my   document.pdf"
        original.write_text("Sample content", encoding="utf-8")

        preview_folder(str(self.folder))

        self.assertTrue(original.exists())
        self.assertEqual(
            original.read_text(encoding="utf-8"),
            "Sample content"
        )


if __name__ == "__main__":
    unittest.main()
