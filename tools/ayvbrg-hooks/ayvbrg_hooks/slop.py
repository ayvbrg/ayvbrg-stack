"`slop-check [FILE|-]`: score prose with slopometer and exit 1 when it crosses the thresholds the `slop` hook uses."

import argparse, json, shutil, subprocess, sys
from pathlib import Path

__all__ = ['main', 'score', 'rows']

WORST, DENSITY, MIN_WORDS, TOP = 12, 20, 40, 8


def score(text):
    "slopometer's JSON result for `text`; the CLI keeps its language model warm between calls"
    exe = shutil.which('slopometer', path=Path(sys.executable).parent) or 'slopometer'
    r = subprocess.run([exe, '--json', '--min-words', '0'], input=text, capture_output=True, text=True, timeout=120, check=True, encoding='utf-8')
    return json.loads(r.stdout)[0]

def flagged(res): return res['worst'] is not None and (res['worst'] >= WORST or res['density'] >= DENSITY)

def _row(f):
    tell = f" (tell {f['tell']})" if f['tell'] is not None else ''
    fix = f", try {f['suggestion']!r}" if f.get('suggestion') else ''
    return f"[{f['weight']}] {f['rule']}{tell}: {f['text']!r}{fix}"

def rows(res, top=TOP): return '\n'.join(_row(f) for f in res['findings'][:top])


def main(argv=None):
    ap = argparse.ArgumentParser(prog='slop-check', description=__doc__)
    ap.add_argument('file', nargs='?', default='-', help='Markdown file to score; `-` or nothing reads stdin')
    args = ap.parse_args(argv)
    text = sys.stdin.read() if args.file == '-' else Path(args.file).read_text()
    if len(text.split()) < MIN_WORDS:
        print(f'too short to score: {len(text.split())} words, {MIN_WORDS} needed')
        return 0
    res = score(text)
    print(f"density {res['density']} (limit {DENSITY}), worst {res['worst']} (limit {WORST}), {res['words']} words")
    if res['findings']: print(rows(res, top=None))
    return int(flagged(res))
