from pathlib import Path
import tempfile
import unittest
from cues import read_cues

class Cues(unittest.TestCase):
    def parse(self, text):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp)/'cues.csv'
            p.write_text('seconds,cue,action\n'+text)
            return list(read_cues(p))

    def test_timebase(self):
        rows = self.parse('0,first,\n3.25,lock,close\n59.999,last,')
        self.assertEqual(rows[1],('lock',79,156000,'close'))
        self.assertEqual([r[1] for r in rows],[1,79,1440])

    def test_invalid(self):
        for text in ['60,end,','-1,early,','bad,clock,','2,a,\n1,b,','1,x,\n2,x,']:
            with self.assertRaises(ValueError):
                self.parse(text)
