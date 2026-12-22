
import unittest

from collision_detector import detect_collisions


class TestCollisionDetector(unittest.TestCase):

    def test_no_collisions(self):
        filenames = [
            "photo.jpg",
            "report.pdf",
            "notes.txt",
        ]

        self.assertEqual(detect_collisions(filenames), {})

    def test_collision_after_cleanup(self):
        filenames = [
            "hello   world.txt",
            "hello world.txt",
        ]

        self.assertEqual(
            detect_collisions(filenames),
            {
                "hello world.txt": [
                    "hello   world.txt",
                    "hello world.txt",
                ]
            },
        )

    def test_multiple_collision_groups(self):
        filenames = [
            "hello   world.txt",
            "hello world.txt",
            "report   final.pdf",
            "report final.pdf",
        ]

        result = detect_collisions(filenames)

        self.assertEqual(len(result), 2)
        self.assertIn("hello world.txt", result)
        self.assertIn("report final.pdf", result)

    def test_three_files_same_target(self):
        filenames = [
            "a  b.txt",
            "a   b.txt",
            "a b.txt",
        ]

        result = detect_collisions(filenames)

        self.assertEqual(len(result["a b.txt"]), 3)

    def test_empty_list(self):
        self.assertEqual(detect_collisions([]), {})

    def test_original_input_unchanged(self):
        filenames = [
            "photo  001.jpg",
            "photo 001.jpg",
        ]

        original = filenames.copy()

        detect_collisions(filenames)

        self.assertEqual(filenames, original)


if __name__ == "__main__":
    unittest.main()
