import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from film import ROOT, version

class Workflow(unittest.TestCase):
    def test_review(self):
        with tempfile.TemporaryDirectory() as temp:
            project = Path(temp)/'test city'
            def cli(*args):
                return subprocess.run([sys.executable, str(ROOT/'film.py'), *args],
                                      cwd=temp, capture_output=True, text=True)
            result = cli('init','मुंबई',project,'--music','got')
            self.assertEqual(result.returncode,0,result.stderr)
            brief = (project/'BRIEF.md').read_text(encoding='utf-8')
            self.assertIn('मुंबई',brief)
            self.assertIn('user-supplied',brief)
            self.assertNotEqual(cli('init','Other',project).returncode,0)
            self.assertIn('Full preview required',cli('final',project,'--approved','fake').stderr)
            self.assertIn('Frame range',cli('preview',project,'--frames','0','10').stderr)
            initial = version(project)
            (project/'REVIEW.md').write_text('feedback')
            self.assertEqual(initial,version(project))
            (project/'build.py').write_text('changed')
            self.assertNotEqual(initial,version(project))

    def test_route(self):
        import json
        from route import draw
        with tempfile.TemporaryDirectory() as temp:
            project = Path(temp)
            (project/'city.json').write_text(json.dumps({'city':'A & B'}))
            (project/'stops.json').write_text(json.dumps([
                {'name':'Gate <1>', 'lat':10, 'lon':20},
                {'name':'Lake', 'lat':10.5, 'lon':20.2, 'handoff':'Reflection'}]))
            html = draw(project).read_text(encoding='utf-8')
            self.assertEqual(html.count('<circle'),2)
            self.assertIn('Gate &lt;1&gt;',html)
            self.assertIn('Reflection',html)
