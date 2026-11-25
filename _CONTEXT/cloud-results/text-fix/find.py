"""python3 find.py <substring> [more...]: print bank cards whose question contains all substrings (case-insensitive)."""
import json, glob, os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
subs = [s.lower() for s in sys.argv[1:]]
for f in sorted(glob.glob(os.path.join(ROOT, 'bank', '*.json'))):
    for c in json.load(open(f, encoding='utf-8')):
        if all(s in c['q'].lower() for s in subs):
            print('##', c['id'], c['status'], c['answer'], {k: v for k, v in (c.get('choices') or {}).items()}, c.get('answerText', '')[:80])
