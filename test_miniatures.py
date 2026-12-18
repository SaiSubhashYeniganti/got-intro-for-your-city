import unittest
from miniatures import select

def building(uid, width, x=0, **tags):
    y = .0001
    x += .0001
    return uid, dict({'building':'yes'}, **tags), [(x,y),(x+width,y),
        (x+width,y+width),(x,y+width),(x,y)]

class Miniatures(unittest.TestCase):
    def test_selection(self):
        rows = [building(1,.0001,height='20 m'),building(2,.0001,height='30'),
                building(3,.0002,height='22'),building(4,.0001,height='150',building='roof'),
                building(5,.0003,x=.002),building(6,.0001,x=.004,**{'building:levels':'7'})]
        picks = select(rows,0,0)
        self.assertEqual([b['id'] for b in picks],[3,5,6])
        self.assertEqual([b['source'] for b in picks],['height','area estimate','levels'])
        self.assertEqual(picks[-1]['height'],21)
        self.assertEqual(select(rows,0,0,radius=100,clear=[(0,0,70)]),[])
