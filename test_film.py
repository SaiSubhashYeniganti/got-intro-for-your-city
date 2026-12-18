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
            result = cli('init','मुंबई',project)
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

    def test_music(self):
        import wave
        from film import check_mix, tool
        if not tool('ffmpeg'):
            self.skipTest('Needs FFmpeg')
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp)
            (project/'city.json').write_text('{}')
            source = project/'test tone.wav'
            with wave.open(str(source),'wb') as w:
                w.setparams((1,2,8000,0,'NONE','NONE'))
                w.writeframes(b'\x00\x02'*8000*61)
            cmd = [sys.executable,str(ROOT/'film.py'),'music',project,source,'--start']
            self.assertNotEqual(subprocess.run(cmd+['2'],capture_output=True).returncode,0)
            self.assertFalse((project/'mix.wav').exists())
            subprocess.run(cmd+['1'],check=True,capture_output=True)
            check_mix(project/'mix.wav',2880000)
            self.assertNotEqual(subprocess.run(cmd+['0'],capture_output=True).returncode,0)
