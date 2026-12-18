"""City film project runner. Blender executes the reviewed local build.py."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
FPS, COUNT = 24, 1440

def tool(name):
    return shutil.which(os.environ.get(name.upper(), name))

def digest(path):
    h = hashlib.sha256()
    with path.open('rb') as stream:
        for chunk in iter(lambda: stream.read(1048576), b''):
            h.update(chunk)
    return h.hexdigest()

def version(project):
    inputs = {}
    for path in sorted(project.rglob('*')):
        rel = path.relative_to(project)
        if path.name == '.DS_Store' or rel.parts[0] == 'output' or '__pycache__' in rel.parts or rel.as_posix() == 'REVIEW.md':
            continue
        if path.is_symlink():
            raise SystemExit('Copy linked inputs into the project before previewing.')
        if path.is_file():
            inputs[rel.as_posix()] = digest(path)
    return hashlib.sha256(json.dumps([inputs, digest(ROOT/'film.py')], sort_keys=True).encode()).hexdigest()

def init(args):
    project = args.folder.resolve()
    city = args.city.strip()
    brief = subprocess.check_output([sys.executable, '-X', 'utf8', str(ROOT/'city.py'), city, '--music', args.music])
    if project.exists():
        raise SystemExit('Project already exists. Resume from REVIEW.md or choose a new folder.')
    project.mkdir(parents=True)
    (project/'BRIEF.md').write_bytes(brief)
    (project/'stops.json').write_text('[]\n')
    (project/'REVIEW.md').write_text('# Human approvals and revisions\n\nAwaiting landmark selection.\n')
    (project/'SOURCES.md').write_text('# References, attributions and asset permissions\n')
    (project/'city.json').write_text(json.dumps(dict(city=city, music=args.music), indent=2))
    for name in ('STORYBOARD.md','PRACTICES.md','miniatures.py'):
        shutil.copyfile(ROOT/name, project/name)
    shutil.copyfile(ROOT/'template.py', project/'build.py')
    print(project, '— read BRIEF.md and propose the route for human approval.')

def render(args):
    project = args.folder.resolve()
    final = args.action == 'final'
    start, end = args.frames
    if not 1 <= start <= end <= COUNT:
        raise SystemExit('Frame range must lie within 1..1440.')
    if not (project/'build.py').is_file():
        raise SystemExit('Missing project build.py')
    out = project/'output'
    proof = out/'preview.json'
    key = version(project)
    if final:
        if not proof.exists():
            raise SystemExit('Full preview required.')
        approved = json.loads(proof.read_text())
        if approved['inputs'] != key or args.approved != approved['id'] or digest(out/approved['file']) != approved['video']:
            raise SystemExit('Changed inputs or wrong preview. Request approval on a fresh full preview.')
    if not all(tool(n) for n in ['blender','ffmpeg']):
        raise SystemExit('Run film.py doctor. Set BLENDER and FFMPEG to executable paths.')
    excerpt = (start,end) != (1,COUNT) and (project/'excerpt.wav').is_file()
    audio = project/('excerpt.wav' if excerpt else 'mix.wav')
    if not audio.exists():
        raise SystemExit('Supply the complete 60-second mix.wav before rendering.')
    import wave
    with wave.open(str(audio)) as w:
        if w.getnchannels()!=2 or w.getframerate()!=48000 or w.getnframes()!=((end-start+1)*2000 if excerpt else 60*48000):
            raise SystemExit(f'Expected 48 kHz stereo PCM WAV with {(end-start+1)*2000 if excerpt else 2880000} sample frames in {audio.name}.')
    if 'Calibration only.' in (project/'build.py').read_text(encoding='utf-8') and end-start >= 24:
        raise SystemExit('Replace the calibration function before rendering more than one second.')
    out.mkdir(exist_ok=True)
    label = 'master' if final else f'preview-{start}-{end}'
    with tempfile.TemporaryDirectory(dir=out) as tmp:
        tmp = Path(tmp)
        subprocess.run([tool('blender'), '-b', '--factory-startup','--python-exit-code','1','-P',
                        str(project/'build.py'),'--',str(tmp),str(start),str(end), 'final' if final else 'preview'],
                       cwd=project,check=True)
        if any(not (tmp/f'{i:04d}.png').is_file() for i in range(start,end+1)):
            raise SystemExit('Incomplete frame sequence.')
        video = tmp/'film.mp4'
        subprocess.run([tool('ffmpeg'),'-loglevel','error','-framerate',str(FPS),'-start_number',str(start),
                        '-i',str(tmp/'%04d.png'),'-ss',str(0 if excerpt else (start-1)/FPS),'-i',str(audio),
                        '-t',str((end-start+1)/FPS),'-c:v','libx264','-crf','16','-pix_fmt','yuv420p',
                        '-c:a','aac','-b:a','256k','-movflags','+faststart',str(video)],check=True)
        if version(project) != key:
            raise SystemExit('Project changed during render. Rebuild from stable inputs.')
        checksum = digest(video)
        ident = hashlib.sha256((key+checksum).encode()).hexdigest()[:16]
        dest = out/f'{label}-{ident}.mp4'
        video.replace(dest)
        (tmp/'scene.blend').replace(dest.with_suffix('.blend'))
        print(dest)
        if not final and (start,end)==(1,COUNT):
            proof.write_text(json.dumps(dict(inputs=key,video=checksum,file=dest.name,id=ident)))
            print('Full preview ID', ident, '— wait for human review.')

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='action',required=True)
    sub.add_parser('doctor')
    demo = sub.add_parser('demo')
    demo.add_argument('folder',type=Path,nargs='?',default=Path('local/charminar'))
    p = sub.add_parser('init')
    p.add_argument('city')
    p.add_argument('folder',type=Path)
    p.add_argument('--music', choices=['original','got'],default='original')
    for action in ('preview','final'):
        p = sub.add_parser(action)
        p.add_argument('folder',type=Path)
        p.set_defaults(frames=(1,COUNT))
        if action=='preview':
            p.add_argument('--frames',type=int,nargs=2)
        else:
            p.add_argument('--approved',required=True)
    args=parser.parse_args()
    if args.action=='doctor':
        ok = sys.version_info >= (3,9)
        print('Python',sys.version.split()[0])
        for name,flag,marker in [('blender','--version','Blender 5.'),('ffmpeg','-encoders',' libx264 ')]:
            path = tool(name)
            try:
                result = subprocess.run([path,flag], capture_output=True, timeout=25) if path else None
                found = result and result.returncode==0 and marker.encode() in result.stdout
            except (OSError,subprocess.TimeoutExpired):
                found = False
            print(name, path or 'missing', 'OK' if found else 'need '+marker.strip())
            ok = ok and bool(found)
        sys.exit(0 if ok else 1)
    elif args.action=='demo':
        if not tool('blender'):
            raise SystemExit('Blender missing. Set BLENDER to its executable path.')
        if args.folder.exists():
            raise SystemExit('Choose a fresh folder, e.g. python3 film.py demo local/study2')
        subprocess.run([tool('blender'),'-b','--factory-startup','--python-exit-code','1','-P',
                        str(ROOT/'examples/hyderabad/demo.py'),'--',str(args.folder.resolve())],check=True)
        print('Open',args.folder/'Charminar.blend','and play frames 1–144.')
    elif args.action=='init':
        init(args)
    else:
        render(args)
