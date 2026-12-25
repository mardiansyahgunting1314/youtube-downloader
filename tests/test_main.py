import sys
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from main import DownloadConfig, VideoDownloader, main  # noqa: E402


def fake_yt_dlp(return_code=0, error=None):
    module = mock.MagicMock()
    ydl = module.YoutubeDL.return_value.__enter__.return_value
    ydl.download.return_value = return_code
    ydl.download.side_effect = error
    return module


class VideoDownloaderTest(unittest.TestCase):
    def test_options_follow_config(self):
        options = VideoDownloader(DownloadConfig(Path("out"), "worst")).options()
        self.assertEqual(options["format"], "worst")
        self.assertEqual(options["paths"], {"home": "out"})

    def test_success(self):
        with mock.patch.dict(sys.modules, {"yt_dlp": fake_yt_dlp()}):
            self.assertEqual(main(["https://example.invalid/v"]), 0)

    def test_failure_returns_non_zero(self):
        for module in (fake_yt_dlp(return_code=1), fake_yt_dlp(error=RuntimeError("x"))):
            with mock.patch.dict(sys.modules, {"yt_dlp": module}):
                self.assertEqual(main(["https://example.invalid/v"]), 1)

    def test_url_is_required(self):
        with self.assertRaises(SystemExit):
            main([])


if __name__ == "__main__":
    unittest.main()
