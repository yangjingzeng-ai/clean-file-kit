
"""Safe filename preview with collision detection."""

import argparse
from pathlib import Path

from clean_file_kit import clean_filename
from collision_detector import detect_collisions


def list_filenames(folder_path: str) -> list[str]:
    """List regular filenames without opening file contents."""
    folder = Path(folder_path).expanduser()

    if not folder.is_dir():
        raise ValueError("The specified folder does not exist.")

    names = []

    for item in folder.iterdir():
        if item.is_symlink() or not item.is_file():
            continue
        names.append(item.name)

    return sorted(names)


def preview_folder(folder_path: str) -> list[tuple[str, str]]:
    """Preserve the original preview API."""
    results = []

    for original in list_filenames(folder_path):
        cleaned = clean_filename(original)

        if original != cleaned:
            results.append((original, cleaned))

    return results


def analyze_folder(folder_path: str) -> dict:
    """Analyze filename changes and possible collisions."""
    filenames = list_filenames(folder_path)
    collisions = detect_collisions(filenames)

    changes = []

    for original in filenames:
        cleaned = clean_filename(original)

        if original == cleaned:
            continue

        changes.append({
            "original": original,
            "cleaned": cleaned,
            "collision": cleaned in collisions,
        })

    return {
        "changes": changes,
        "collisions": collisions,
        "scanned_files": len(filenames),
    }


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Preview filename cleanup and collisions."
    )
    parser.add_argument(
        "folder",
        help="Folder to analyze (top-level files only)."
    )
    args = parser.parse_args()

    try:
        report = analyze_folder(args.folder)
    except (ValueError, OSError) as error:
        parser.error(str(error))

    print("CleanFileKit - Safe Folder Preview")
    print("-" * 40)
    print(f"Files scanned: {report['scanned_files']}")

    if not report["changes"]:
        print("No filenames need cleaning.")
    else:
        for change in report["changes"]:
            status = (
                "COLLISION"
                if change["collision"]
                else "PREVIEW"
            )

            print(f"[{status}] {change['original']}")
            print(f"  -> {change['cleaned']}")

    if report["collisions"]:
        print("\nWARNING: Filename collisions detected!")

        for target, originals in sorted(
            report["collisions"].items()
        ):
            print(f"Target: {target}")
            for original in originals:
                print(f"  - {original}")
    else:
        print("\nNo filename collisions detected.")

    print("\nPreview only. No files were modified.")


if __name__ == "__main__":
    main()
