"""Offline test for python/14_weekly_channel_report.py. No token, no network, no cost."""
import importlib.util
import sys
import unittest
from pathlib import Path

PY = Path(__file__).resolve().parent.parent / "python"
sys.path.insert(0, str(PY))
spec = importlib.util.spec_from_file_location("weekly", PY / "14_weekly_channel_report.py")
weekly = importlib.util.module_from_spec(spec)
spec.loader.exec_module(weekly)


class BuildReportTest(unittest.TestCase):
    def test_report(self):
        videos = [
            {"id": "a", "title": "Small | one", "url": "https://y/a", "viewCount": 10, "likes": 1},
            {"id": "b", "title": "Big", "url": "https://y/b", "viewCount": 1000, "likes": 50},
        ]
        comments = [{"videoId": "b"}, {"videoId": "b"}, {"videoId": "a"}]
        md = weekly.build_report("@demo", videos, comments)
        self.assertIn("Videos in the last 7 days: **2**", md)
        self.assertIn("New comments in the last 7 days: **3**", md)
        self.assertIn("**1,010**", md)
        self.assertLess(md.index("Big"), md.index("Small / one"))
        self.assertIn("| 2 |", md)

    def test_empty(self):
        md = weekly.build_report("@demo", [], [])
        self.assertIn("No videos in the last 7 days.", md)


if __name__ == "__main__":
    unittest.main()
