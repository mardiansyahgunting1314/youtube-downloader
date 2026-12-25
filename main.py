"""Download videos with yt-dlp from the command line."""
from __future__ import annotations

import argparse
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Optional, Sequence


@dataclass(frozen=True)
class DownloadConfig:
    """Settings shared by every download."""

    output_dir: Path = Path(".")
    format: str = "best"
    filename_template: str = "%(title)s.%(ext)s"


class VideoDownloader:
    """Download videos according to a DownloadConfig."""

    def __init__(self, config: DownloadConfig) -> None:
        self.config = config

    def options(self) -> dict:
        """Return the options passed to yt-dlp."""
        return {
            "format": self.config.format,
            "paths": {"home": str(self.config.output_dir)},
            "outtmpl": self.config.filename_template,
        }

    def download(self, url: str) -> bool:
        """Download one URL and report whether it succeeded."""
        try:
            import yt_dlp

            print(f"Download from {url}")
            with yt_dlp.YoutubeDL(self.options()) as ydl:
                if ydl.download([url]) != 0:
                    print("\nError: download failed", file=sys.stderr)
                    return False
        except Exception as exc:
            print(f"\nError {exc}", file=sys.stderr)
            return False
        print("\nSuccess!")
        return True


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Download videos with yt-dlp.")
    parser.add_argument("urls", nargs="+", metavar="URL", help="video URL")
    parser.add_argument("--output-dir", type=Path, default=Path("."),
                        help="folder for downloaded files (default: current folder)")
    parser.add_argument("--format", default="best",
                        help="yt-dlp format selector (default: best)")
    return parser


def main(argv: Optional[Sequence[str]] = None) -> int:
    args = build_parser().parse_args(argv)
    downloader = VideoDownloader(DownloadConfig(args.output_dir, args.format))
    results = [downloader.download(url) for url in args.urls]
    return 0 if all(results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
