"""Marker saker som sjekket etter en kjøring.

Bruk: python3 verktoy/oppdater_status.py forslag/ÅÅÅÅ-MM-DD.json
Saker der «sokt» er true i forslagsfila får dagens dato i sjekkstatus.csv.
"""
import csv, json, os, sys, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sp = os.path.join(ROOT, 'sjekkstatus.csv')
today = datetime.date.today().isoformat()
status = {}
if os.path.exists(sp):
    for s in csv.DictReader(open(sp, encoding='utf-8')):
        status[s['id']] = s['sist_sjekket']
n = 0
for x in json.load(open(sys.argv[1], encoding='utf-8')):
    if x.get('sokt'):
        status[x['id']] = today
        n += 1
with open(sp, 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f)
    w.writerow(['id', 'sist_sjekket'])
    for k in sorted(status):
        w.writerow([k, status[k]])
print(f'{n} saker markert som sjekket {today}')
