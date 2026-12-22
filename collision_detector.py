
"""Detect filename collisions after whitespace cleanup."""

from collections import defaultdict
from pathlib import Path

from clean_file_kit import clean_filename


def detect_collisions(filenames):
    """Return groups of names that become identical after cleanup."""
    groups = defaultdict(list)

    for filename in filenames:
        cleaned = clean_filename(filename)
        groups[cleaned].append(filename)

    return {
        cleaned: originals
        for cleaned, originals in groups.items()
        if len(originals) > 1
    }


def preview_collisions(filenames):
    """Display collisions without changing any files."""
    collisions = detect_collisions(filenames)

    if not collisions:
        print("No filename collisions detected.")
        return

    print("WARNING: Filename collisions detected!")
    print("-" * 40)

    for cleaned, originals in sorted(collisions.items()):
        print(f"Target filename: {cleaned}")

        for original in originals:
            print(f"  - {original}")

        print()

    print("Preview only. No files were modified.")


if __name__ == "__main__":
    sample_files = [
        "hello   world.txt",
        "hello world.txt",
        "photo  001.jpg",
        "report   final.pdf",
        "report final.pdf",
    ]

    preview_collisions(sample_files)
