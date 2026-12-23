import importlib.util
import io
import json
import unittest
from pathlib import Path
from unittest import mock

_spec = importlib.util.spec_from_file_location(
    "sync", Path(__file__).resolve().parent.parent / "scripts" / "sync.py")
sync = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(sync)


def fake_urlopen(payload: bytes):
    def _open(req, timeout=None):
        return io.BytesIO(payload)
    return _open


class TestFetchSecurity(unittest.TestCase):
    def fetch_with(self, payload: bytes):
        with mock.patch.object(sync.urllib.request, "urlopen",
                               fake_urlopen(payload)):
            return sync.fetch("https://example.invalid/api")

    def test_accepts_list_of_objects(self):
        self.assertEqual(self.fetch_with(b'[{"name": "x"}]'), [{"name": "x"}])
        self.assertEqual(self.fetch_with(b"[]"), [])

    def test_rejects_oversized_response(self):
        big = b"[" + b" " * sync.MAX_RESPONSE_BYTES + b"]"
        with self.assertRaisesRegex(ValueError, "exceeds"):
            self.fetch_with(big)

    def test_rejects_non_list_and_non_object_items(self):
        for payload in (b'{"name": "x"}', b'["x"]', b'"x"', b"42"):
            with self.subTest(payload=payload):
                with self.assertRaisesRegex(ValueError, "list of objects"):
                    self.fetch_with(payload)

    def test_rejects_invalid_json_cleanly(self):
        with self.assertRaisesRegex(ValueError, "not valid JSON"):
            self.fetch_with(b"<html>not json</html>")

    def test_cap_is_5mb(self):
        self.assertEqual(sync.MAX_RESPONSE_BYTES, 5 * 1024 * 1024)
        # A payload just under the cap still parses.
        item = {"name": "x" * 1000}
        payload = json.dumps([item] * 100).encode()
        self.assertLess(len(payload), sync.MAX_RESPONSE_BYTES)
        self.assertEqual(len(self.fetch_with(payload)), 100)


if __name__ == "__main__":
    unittest.main()
