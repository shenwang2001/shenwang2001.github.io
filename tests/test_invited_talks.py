import unittest
from html.parser import HTMLParser
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class VisibleTextParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.text_parts = []
        self.comments = []

    def handle_data(self, data):
        self.text_parts.append(data)

    def handle_comment(self, data):
        self.comments.append(data)


class InvitedTalksTests(unittest.TestCase):
    def test_invited_talks_section_is_commented_out_and_preserved_in_source(self):
        about = (ROOT / "_pages" / "about.md").read_text(encoding="utf-8")
        parser = VisibleTextParser()
        parser.feed(about)

        visible = "".join(parser.text_parts)
        self.assertNotIn("# Invited Talks", visible)
        self.assertNotIn("Dalian University of Technology", visible)
        self.assertNotIn("2026.07", visible)
        self.assertNotIn(
            "Beyond Perception: Spatial Intelligence from Multimodal Propagation Signals",
            visible,
        )

        # Ensure surrounding sections remain visible
        self.assertIn("# Honors and Awards", visible)
        self.assertIn("# Professional Services", visible)
        self.assertIn("# Teaching Experience", visible)

        # Ensure Invited Talks content is preserved in an HTML comment
        invited_comments = [c for c in parser.comments if "# Invited Talks" in c]
        self.assertEqual(len(invited_comments), 1)
        comment = invited_comments[0]
        self.assertIn("Harbin Institute of Technology", comment)
        self.assertIn("Dalian University of Technology", comment)
        self.assertEqual(comment.count("2026.07"), 2)
        self.assertNotIn("--", comment)


if __name__ == "__main__":
    unittest.main()
