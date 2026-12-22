
import tempfile
import unittest
from pathlib import Path

from folder_preview import analyze_folder


class TestFolderAnalysis(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.folder = Path(self.temp_dir.name)

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_empty_folder(self):
        report = analyze_folder(str(self.folder))

        self.assertEqual(report["scanned_files"], 0)
        self.assertEqual(report["changes"], [])
        self.assertEqual(report["collisions"], {})

    def test_normal_filename(self):
        (self.folder / "photo.jpg").touch()

        report = analyze_folder(str(self.folder))

        self.assertEqual(report["scanned_files"], 1)
        self.assertEqual(report["changes"], [])
        self.assertEqual(report["collisions"], {})

    def test_cleanup_without_collision(self):
        (self.folder / "photo  001.jpg").touch()

        report = analyze_folder(str(self.folder))

        self.assertEqual(
            report["changes"],
            [{
                "original": "photo  001.jpg",
                "cleaned": "photo 001.jpg",
                "collision": False,
            }],
        )

    def test_collision_with_existing_name(self):
        (self.folder / "hello   world.txt").touch()
        (self.folder / "hello world.txt").touch()

        report = analyze_folder(str(self.folder))

        self.assertEqual(
            report["collisions"]["hello world.txt"],
            ["hello   world.txt", "hello world.txt"],
        )
        self.assertTrue(report["changes"][0]["collision"])

    def test_multiple_collision_groups(self):
        for name in [
            "a  b.txt",
            "a b.txt",
            "report   final.pdf",
            "report final.pdf",
        ]:
            (self.folder / name).touch()

        report = analyze_folder(str(self.folder))

        self.assertEqual(len(report["collisions"]), 2)

    def test_files_remain_unchanged(self):
        file_path = self.folder / "sample  file.txt"
        file_path.write_text(
            "Fictional test content",
            encoding="utf-8",
        )

        analyze_folder(str(self.folder))

        self.assertTrue(file_path.exists())
        self.assertEqual(
            file_path.read_text(encoding="utf-8"),
            "Fictional test content",
        )


if __name__ == "__main__":
    unittest.main()
