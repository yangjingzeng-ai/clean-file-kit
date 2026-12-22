
# CleanFileKit

A lightweight Python utility for cleaning extra
whitespace from filenames.

## Features

- Remove leading and trailing whitespace
- Replace repeated whitespace with a single space
- Preview filename changes
- No third-party dependencies
- No network access
- No real files are modified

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
- [ ] Local folder preview
- [ ] Safe batch rename with confirmation
- [ ] Filename collision detection

## Contributing

Bug reports and improvements are welcome.
Please open an issue before proposing major changes.

## License

MIT License.
