"""Check dependency floors without installing packages or importing the application."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]


def version(value):
    match = re.fullmatch(r"[~^]?(\d+(?:\.\d+)*)(?:\.Final|\.RELEASE)?", value)
    if not match:
        raise ValueError(f"Expected a numeric release, got {value!r}")
    return tuple(map(int, match[1].split(".")))


def pins(path, package):
    text = (ROOT / path).read_text(encoding="utf-8")
    pattern = rf"^\s*{re.escape(package)}\s*==\s*([^\s#;]+)"
    return re.findall(pattern, text, re.MULTILINE | re.IGNORECASE)


class DependencySecurity(unittest.TestCase):
    def test_lxml_req_txt(self):
        values = pins("requirements.txt", "lxml")
        self.assertTrue(values, "Missing lxml req.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("4.9.4"))

    def test_requests_req_txt(self):
        values = pins("requirements.txt", "requests")
        self.assertTrue(values, "Missing requests req.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("2.32.5"))


if __name__ == "__main__":
    unittest.main()
