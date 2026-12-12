"""Offline tests for python/common.py. They use a fake Apify client: no token, no cost."""
import os
import sys
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "python"))
import common  # noqa: E402


class FakeDataset:
    def __init__(self, items):
        self.items = items

    def iterate_items(self):
        return iter(self.items)


class FakeActor:
    def __init__(self, run):
        self.run = run
        self.kwargs = None

    def call(self, **kwargs):
        self.kwargs = kwargs
        return self.run


class FakeClient:
    def __init__(self, run, items):
        self.actor_obj = FakeActor(run)
        self.items = items

    def actor(self, _name):
        return self.actor_obj

    def dataset(self, _id):
        return FakeDataset(self.items)


class SplitRowsTest(unittest.TestCase):
    def test_split(self):
        rows = [
            {"status": "ok", "videoId": "a"},
            {"status": "blocked_or_network", "retryable": True},
            {"status": "no_captions"},
            {"error": "COMMENTS_TURNED_OFF"},
            {"title": "video row without status"},
        ]
        good, retry, errors = common.split_rows(rows)
        self.assertEqual(len(good), 2)
        self.assertEqual(len(retry), 1)
        self.assertEqual(len(errors), 2)


class RunActorTest(unittest.TestCase):
    def test_client_v2_dict_run(self):
        client = FakeClient({"status": "SUCCEEDED", "defaultDatasetId": "d1"}, [{"x": 1}])
        with mock.patch.object(common, "get_client", return_value=client):
            rows = common.run_actor("a/b", {"k": 1}, max_cost_usd=2)
        self.assertEqual(rows, [{"x": 1}])
        self.assertEqual(str(client.actor_obj.kwargs["max_total_charge_usd"]), "2")

    def test_client_v3_object_run(self):
        run = SimpleNamespace(status="SUCCEEDED", default_dataset_id="d1")
        client = FakeClient(run, [{"y": 2}])
        with mock.patch.object(common, "get_client", return_value=client):
            rows = common.run_actor("a/b", {"k": 1})
        self.assertEqual(rows, [{"y": 2}])
        self.assertNotIn("max_total_charge_usd", client.actor_obj.kwargs)


class PromoTest(unittest.TestCase):
    def test_promo_prints_once_with_utm_and_can_be_hidden(self):
        import io
        from contextlib import redirect_stdout

        buf = io.StringIO()
        with mock.patch.dict(os.environ, {}, clear=True), redirect_stdout(buf):
            common.promo("codespace/youtube-scraper")
        out = buf.getvalue()
        self.assertIn("utm_source=github", out)
        self.assertIn("NO_PROMO=1", out)

        buf = io.StringIO()
        with mock.patch.dict(os.environ, {"NO_PROMO": "1"}), redirect_stdout(buf):
            common.promo("codespace/youtube-scraper")
        self.assertEqual(buf.getvalue(), "")


class TokenTest(unittest.TestCase):
    def test_missing_token_exits(self):
        with mock.patch.dict(os.environ, {}, clear=True), mock.patch.object(common, "_load_dotenv"):
            with self.assertRaises(SystemExit):
                common.get_client()


if __name__ == "__main__":
    unittest.main()
