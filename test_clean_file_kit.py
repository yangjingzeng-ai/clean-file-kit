
import unittest

from clean_file_kit import clean_filename


class TestCleanFilename(unittest.TestCase):

    def test_extra_spaces(self):
        result = clean_filename("hello   world.txt")
        self.assertEqual(result, "hello world.txt")

    def test_leading_trailing_spaces(self):
        result = clean_filename("  document.pdf  ")
        self.assertEqual(result, "document.pdf")

    def test_normal_filename(self):
        result = clean_filename("photo.jpg")
        self.assertEqual(result, "photo.jpg")

    def test_multiple_spaces(self):
        result = clean_filename("my   final   report.docx")
        self.assertEqual(result, "my final report.docx")

    def test_empty_filename(self):
        result = clean_filename("")
        self.assertEqual(result, "")


if __name__ == "__main__":
    unittest.main()
