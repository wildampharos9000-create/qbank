"""Find the flagged cards from OPEN.md in bank/*.json. Prints id or the problem per label."""
import json, glob, os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
cards = {}
for f in glob.glob(os.path.join(ROOT, 'bank', '*.json')):
    for c in json.load(open(f, encoding='utf-8')):
        cards[c['id']] = c
sheets = sorted({(c['group'], c['sheet']) for c in cards.values()})
LABELS = [
 ('PIPE Bank', ['778','3274','2058','842','592','1158','1980','399','391','1370','1429']),
 ('Ref Prob', ['99']), ('PIPE PPE', ['6']), ('AERC Day Exams 2', ['107']),
 ('IBONG PIPE', ['464','24','264','932','349','66','76','73','101','8']),
 ('MDSP IBONG', ['308','860','861']), ('MDSL ATM Bank', ['207','14']),
 ('PIPE 2HVAC 1', ['16','17','18']), ('card', ['1656']),
 ('MESL Day Problems', ['486','834','462','463','474','485','489','115','68','69']),
 ('IBONG', ['1030','1073','1219','1330','1139','1394','1072','1218','1329']),
 ('MD Problems 3', ['322','371','372','373','374']),
 ('ALCO Problem Sets', ['22','68']), ('Feb 2022 Board Exam', ['51']),
 ('AERC Handouts PIPE', ['10']), ('PIPE ALCO Book', ['258']), ('AERC Problem Sets', ['305']),
]
for lab, nos in LABELS:
    cand = [s for s in sheets if s[1] == lab] or [s for s in sheets if s[1].startswith(lab) or lab in s[1]]
    for no in nos:
        hits = ['%s|%s|%s' % (g, s, no) for g, s in cand if '%s|%s|%s' % (g, s, no) in cards]
        tag = 'OK ' if len(hits) == 1 else ('AMB' if hits else 'NONE')
        print(tag, lab, no, '->', '; '.join(hits) or [s[1] for s in cand])
