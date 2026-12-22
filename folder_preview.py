
from pathlib import Path
import argparse

from clean_file_kit import clean_filename


def preview_folder(folder_path: str) -> list[tuple[str, str]]:
    """Preview filename changes without modifying files."""
    folder = Path(folder_path).expanduser()

    if not folder.is_dir():
        raise ValueError("The specified folder does not exist.")

    results = []

    for item in sorted(folder.iterdir()):
        if not item.is_file() or item.is_symlink():
            continue

        original = item.name
        cleaned = clean_filename(original)

        if original != cleaned:
            results.append((original, cleaned))

    return results


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Preview filename cleanup in a folder."
    )
    parser.add_argument(
        "folder",
        help="Path to a folder you want to preview."
    )

    args = parser.parse_args()

    try:
        results = preview_folder(args.folder)
    except (ValueError, OSError) as error:
        parser.error(str(error))

    if not results:
        print("No filenames need cleaning.")
        return

    print("CleanFileKit - Folder Preview")
    print("-" * 40)

    for original, cleaned in results:
        print(f"Before: {original}")
        print(f"After:  {cleaned}")
        print()

    print(f"Total: {len(results)} filename(s)")
    print("Preview only. No files were modified.")


if __name__ == "__main__":
    main()
