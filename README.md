
# CleanFileKit

A lightweight Python utility for cleaning extra
whitespace from filenames.

## Features

- Preview filename cleanup in a local folder
- Scan only top-level regular files
- Skip subfolders and symbolic links
- Never modify files during preview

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
- [ ] Filename collision detection

## Contributing

Bug reports and improvements are welcome.
Please open an issue before proposing major changes.

## License

MIT License.
