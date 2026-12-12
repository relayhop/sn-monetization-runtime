import unittest
from sn_bounty_parser import parse_bounty_line

class TestSnBountyParser(unittest.TestCase):
    def setUp(self):
        self.sample_line = (
            "1629405\tStacker_Sports\t3\t903\t2100\t14\t7.7\t1448206\t3127\t"
            "OPEN_BOUNTY,SIGNAL,SELF_POST_OPP\t"
            "🏈 Sunday Leaders Bounty • 2,100 sats"
        )

    def test_basic_parsing(self):
        data = parse_bounty_line(self.sample_line)
        self.assertEqual(data["id"], "1629405")
        self.assertEqual(data["user"], "Stacker_Sports")
        self.assertEqual(data["amount"], 2100)
        self.assertListEqual(data["tags"], ["OPEN_BOUNTY", "SIGNAL", "SELF_POST_OPP"])
        self.assertEqual(data["title"], "🏈 Sunday Leaders Bounty")
        self.assertEqual(data["parsed_amount"], 2100)

    def test_missing_fields(self):
        # Remove the title column – parser should raise
        bad_line = "1629405\tStacker_Sports\t3\t903\t2100\t14\t7.7\t1448206\t3127\tOPEN_BOUNTY"
        with self.assertRaises(ValueError):
            parse_bounty_line(bad_line)

    def test_empty_line(self):
        with self.assertRaises(ValueError):
            parse_bounty_line("")

if __name__ == "__main__":
    unittest.main()
