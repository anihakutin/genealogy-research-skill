import sys
from pathlib import Path
import tempfile
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1] / "genealogy-research/scripts"))
from press_search import scan


class PressTest(unittest.TestCase):
    def check_text(self, data):
        with tempfile.TemporaryDirectory() as tmp:
            f = Path(tmp) / 'paper.txt'
            f.write_bytes(data)
            return scan(f, ['Łącka', 'Nordfeld'])

    def test_controls(self):
        for data,status in [(b'<html>Nordfeld</html>', 'unexpected_format'),
                            (b'  ', 'no_text'), (b'\xff','unreadable'),
                            (b'Nordfelder Nord-\f feld','no_text_match')]:
            self.assertEqual(self.check_text(data)['status'], status)

    def test_cue_not_conclusion(self):
        r = self.check_text('LACKA\fOther\nNord-\nfeld\nSecond'.encode())
        self.assertEqual([(x['block'], x['line']) for x in r['hits']], [(1,1), (2,2)])
        self.assertFalse(r['reviewed'])
        self.assertEqual(r['hits'][1]['context'], ['Other','Nord-', 'feld','Second'])
