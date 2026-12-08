import tempfile
import unittest
from pathlib import Path

from switchboard import frontmatter

BODY = "name: a\ndescription: d\n"


class ReadFrontmatterTests(unittest.TestCase):
    def read(self, raw: bytes):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "SKILL.md"
            p.write_bytes(raw)
            return frontmatter.read(p)

    def test_plain_crlf_and_eof(self):
        want = {"name": "a", "description": "d"}
        self.assertEqual(self.read(f"---\n{BODY}---\nbody".encode()), want)
        self.assertEqual(self.read(f"---\r\n{BODY}---\r\nbody".replace("\n", "\r\n").encode()), want)
        self.assertEqual(self.read(f"---\n{BODY}---".encode()), want)

    def test_utf8_bom_is_ignored(self):
        # Windows editors (Notepad) save UTF-8 with a BOM; the skill must still be found.
        want = {"name": "a", "description": "d"}
        self.assertEqual(self.read(b"\xef\xbb\xbf" + f"---\n{BODY}---\nbody".encode()), want)
        self.assertEqual(self.read(b"\xef\xbb\xbf" + f"---\n{BODY}---\nbody".replace("\n", "\r\n").encode()), want)

    def test_no_frontmatter_or_unclosed_or_binary_is_none(self):
        self.assertIsNone(self.read(b"just text\n"))
        self.assertIsNone(self.read(b"---\nname: a\n"))
        self.assertIsNone(self.read(b"\x00\xff\xfe---\n\x80\x81"))


if __name__ == "__main__":
    unittest.main()
