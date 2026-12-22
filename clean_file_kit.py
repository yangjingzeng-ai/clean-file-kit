
import re


def clean_filename(filename: str) -> str:
    """Remove extra spaces from a filename."""
    filename = filename.strip()
    filename = re.sub(r"\s+", " ", filename)
    return filename


def preview_renames(filenames: list[str]) -> None:
    """Preview filename changes without modifying files."""
    print("CleanFileKit - Rename Preview")
    print("-" * 40)

    for original in filenames:
        cleaned = clean_filename(original)
        print(f"Before: {original!r}")
        print(f"After:  {cleaned!r}")
        print()


if __name__ == "__main__":
    sample_files = [
        "hello   world.txt",
        "  my document.pdf  ",
        "photo    001.jpg",
        "report  final   version.docx",
    ]

    preview_renames(sample_files)
