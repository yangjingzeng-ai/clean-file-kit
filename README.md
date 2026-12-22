
# CleanFileKit

A lightweight Python utility for cleaning extra
whitespace from filenames.

## Features

- Preview filename cleanup in a local folder
- Scan only top-level regular files
- Skip subfolders and symbolic links
- Never modify files during preview
- Detect filename collisions after whitespace cleanup
- Preview collision warnings without modifying files
- Integrated folder preview and filename collision detection
- Display collision warnings before any renaming
- Analyze top-level regular files without modifying them

## Requirements

- Python 3.9 or newer

## Quick Start

Clone the repository:

```bash
git clone https://github.com/yangjingzeng-ai/clean-file-kit.git
cd clean-file-kit
```

Run the example:

```bash
python clean_file_kit.py
```

## Example

Input:
```text
hello   world.txt
  my document.pdf
photo    001.jpg
```

Output:
```text
hello world.txt
my document.pdf
photo 001.jpg
```

## Folder Preview (v0.2.0)

Preview filename changes in a local folder.

Run:

```bash
python folder_preview.py "./sample_folder"
```

Replace `./sample_folder` with a folder you
created for testing.

Example output:

```text
CleanFileKit - Folder Preview
----------------------------------------
Before: hello   world.txt
After:  hello world.txt

Total: 1 filename(s)
Preview only. No files were modified.
```

The tool only scans regular files in the
specified folder's top level.

It does not scan subfolders, rename files,
read file contents, or upload data.

For safety, use a dedicated test folder
containing only fictional sample files.

## Filename Collision Detection (v0.3.0)

CleanFileKit can detect filename collisions
before any actual renaming takes place.

Run the demonstration:

```bash
python collision_detector.py
```

Example:

```text
WARNING: Filename collisions detected!
----------------------------------------
Target filename: hello world.txt
  - hello   world.txt
  - hello world.txt

Target filename: report final.pdf
  - report   final.pdf
  - report final.pdf

Preview only. No files were modified.
```

The detector works with filename strings only.
It does not scan folders or rename files.

Current limitations:
- Exact string comparison only.
- Case-insensitive filesystem rules are not yet supported.
- Unicode normalization is not yet supported.
- Folder preview and collision detection are
  currently separate utilities.

## Integrated Folder Analysis (v0.4.0)

CleanFileKit now combines folder preview and
filename collision detection.

### Features

- Preview cleaned filenames in a local folder.
- Detect collisions after whitespace cleanup.
- Show warnings for conflicting target names.
- Skip subfolders and symbolic links.
- Keep original files unchanged.

### Usage

Run the integrated preview:

```bash
python folder_preview.py "./sample_folder"
```

Replace `./sample_folder` with a dedicated
test folder containing fictional sample files.

### Testing

- 22 automated unit tests passed.
- GitHub Actions continuous integration enabled.
- Tests use temporary directories and fictional data.

### Safety

- Preview only; no files are renamed or deleted.
- File contents are not read during analysis.
- No data is uploaded.
- No network connection is required.

### Limitations

- Collision detection uses exact string comparison.
- Case-insensitive filesystem rules are not yet supported.
- Unicode normalization is not yet supported.
- No actual batch renaming is performed.

## Run Tests

```bash
python -m unittest discover -v
```

Tests also run automatically through GitHub Actions.

## Safety

CleanFileKit currently operates on sample strings
only. It does not scan folders, rename actual files,
upload data, or connect to external services.

## Roadmap

- [x] Filename whitespace cleaning
- [x] Preview mode
- [x] Unit tests
- [x] GitHub Actions
- [x] Local folder preview
- [ ] Safe batch rename with confirmation
- [x] Filename collision detection

## Contributing

Bug reports and improvements are welcome.
Please open an issue before proposing major changes.

## License

MIT License.
