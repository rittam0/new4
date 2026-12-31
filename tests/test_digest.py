import unittest
from digest import summarize


class DigestTests(unittest.TestCase):
    def test_counts(self):
        report = summarize([
            '{"service":"api","level":"error"}',
            '{"service":"api","level":"INFO"}',
            '{"service":"worker","level":"error"}',
        ])
        self.assertEqual(report["valid"], 3)
        self.assertEqual(report["services"], {"api": 2, "worker": 1})
        self.assertEqual(report["levels"], {"ERROR": 2, "INFO": 1})

    def test_bad_records(self):
        report = summarize(["bad", "[]", '{"service":"api"}', ""])
        self.assertEqual(report["malformed"], 3)
        self.assertEqual(report["valid"], 0)

    def test_empty(self):
        self.assertEqual(summarize([])["services"], {})


if __name__ == "__main__":
    unittest.main()
