import importlib.util
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("svc_review", ROOT / "scripts" / "review_selectors.py")
reviewer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(reviewer)


class SelectorTests(unittest.TestCase):
    def test_fixture(self):
        doc = json.loads((ROOT / "fixtures" / "snapshot.json").read_text())
        results = reviewer.review(doc)
        self.assertEqual(results[0], ("demo", "frontend", "MATCH", 1))
        self.assertEqual(results[1], ("demo", "worker", "NO_MATCHING_PODS", 0))

    def test_namespace_scoping(self):
        data = [{"kind":"Service","metadata":{"name":"x","namespace":"a"},"spec":{"selector":{"app":"x"}}},
                {"kind":"Pod","metadata":{"namespace":"b","labels":{"app":"x"}}}]
        self.assertEqual(reviewer.review(data)[0][2], "NO_MATCHING_PODS")

    def test_multiple_labels(self):
        data = [{"kind":"Service","metadata":{"name":"x"},"spec":{"selector":{"app":"x","tier":"api"}}},
                {"kind":"Pod","metadata":{"labels":{"app":"x","tier":"web"}}}]
        self.assertEqual(reviewer.review(data)[0][3], 0)

    def test_no_selector(self):
        self.assertEqual(reviewer.review([{"kind":"Service","metadata":{"name":"manual"},"spec":{}}])[0][2], "NO_SELECTOR")

    def test_invalid(self):
        with self.assertRaises(ValueError):
            reviewer.review({"items":{}})


if __name__ == "__main__":
    unittest.main()
