# youtube-downloader

A command-line Python tool that downloads videos with [yt-dlp](https://github.com/yt-dlp/yt-dlp).

Download only content you have the rights to, and follow the terms of the service you download from.

## Features

- Accepts one or more video URLs
- Selectable output folder and yt-dlp format
- Names each file after the video title
- Exits with a non-zero status if any download fails

## Requirements

- Python 3.9 or later
- `yt-dlp` (recent releases may require a newer Python than 3.9 to stay up to date)

## Installation

```bash
git clone https://github.com/mardiansyahgunting1314/youtube-downloader.git
cd youtube-downloader
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Usage

```bash
python main.py "<video-url>"
python main.py "<url-1>" "<url-2>" --output-dir downloads --format best
```

| Argument | Description | Default |
| --- | --- | --- |
| `URL` | One or more video URLs | required |
| `--output-dir` | Folder for downloaded files | current folder |
| `--format` | yt-dlp format selector | `best` |

## Tests

```bash
python -m unittest discover -s tests
```

## Project structure

```text
main.py            # DownloadConfig, VideoDownloader and the CLI
tests/             # unit tests (no network)
requirements.txt
```

## Limitations

- `best` picks the best single format that yt-dlp selects, which may not be the highest resolution available.
- Downloads depend on yt-dlp keeping up with changes on YouTube. Upgrade it if downloads start failing, and check its documentation for any additional requirements.
