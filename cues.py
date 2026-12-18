"""Translate hand-marked mix accents to local Blender frames and audio samples."""
import csv
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
import sys

def read_cues(path):
    seen = set()
    previous = -1
    with Path(path).open(encoding='utf-8-sig', newline='') as source:
        for i, row in enumerate(csv.DictReader(source), 2):
            try:
                t = Decimal(row['seconds'])
                name = row['cue'].strip()
                if not (t.is_finite() and 0 <= t < 60 and t >= previous and name and name not in seen):
                    raise ValueError()
            except (ValueError, KeyError, TypeError, AttributeError, ArithmeticError):
                raise ValueError(f'Line {i}: supply ordered seconds in [0,60) and unique cue names.') from None
            seen.add(name)
            previous = t
            sample = min(2879999, int((t*48000).to_integral_value(rounding=ROUND_HALF_UP)))
            frame = min(1440, 1 + (sample+1000)//2000)
            yield name, frame, sample, (row.get('action') or '').strip()

if __name__ == '__main__':
    rows = list(read_cues(Path(sys.argv[1])/'cues.csv'))
    if not rows:
        raise SystemExit('Add musical accents to cues.csv first. See AUDIO.md.')
    writer = csv.writer(sys.stdout)
    writer.writerow(['cue','blender_frame','audio_sample','action'])
    writer.writerows(rows)
