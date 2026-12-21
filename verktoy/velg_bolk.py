"""Velg neste bolk saker til fast gjennomgang.

Bruk: python3 verktoy/velg_bolk.py [antall]
Leser nyeste arbeidsbok (Datasenterutbygginger_Norge_v*.xlsx, ark «prosjekter»)
og sjekkstatus.csv. Skriver bolk_aktuell.json med radene som skal sjekkes.

Prioritet: saker som aldri er sjekket først; deretter etter dager siden siste
sjekk, der lanserte planer, anlegg under bygging og saker med pågående eller
kjent konflikt teller dobbelt.
"""
import csv, glob, json, os, re, sys, datetime
import openpyxl

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
N = int(sys.argv[1]) if len(sys.argv) > 1 else 28
TODAY = datetime.date.today()


def nyeste_arbeidsbok():
    filer = glob.glob(os.path.join(ROOT, 'Datasenterutbygginger_Norge_v*.xlsx'))
    return max(filer, key=lambda f: int(re.search(r'_v(\d+)', f).group(1)))


def main():
    wb = openpyxl.load_workbook(nyeste_arbeidsbok(), read_only=True, data_only=True)
    rows = list(wb['prosjekter'].iter_rows(values_only=True))
    h = rows[0]
    saker = []
    for r in rows[1:]:
        d = {h[i]: ('' if r[i] is None else str(r[i])) for i in range(len(h)) if h[i]}
        if not d.get('id') or d.get('sikkerhet') == 'utgår' or d.get('duplikat_av'):
            continue
        saker.append(d)
    status = {}
    sp = os.path.join(ROOT, 'sjekkstatus.csv')
    if os.path.exists(sp):
        for s in csv.DictReader(open(sp, encoding='utf-8')):
            status[s['id']] = s.get('sist_sjekket', '')

    def score(d):
        sist = status.get(d['id']) or d.get('sist_sjekket', '')
        viktig = (d.get('populasjon') == 'Lansert plan' or d.get('kategori') == 'Under bygging'
                  or not d.get('konfliktnivå', '0').startswith('0')
                  or d.get('konflikt_pågående', '').lower() == 'ja')
        if not sist:
            return (0, 0 if viktig else 1, d['id'])
        dager = (TODAY - datetime.date.fromisoformat(sist[:10])).days
        return (1, -dager * (2 if viktig else 1), d['id'])

    saker.sort(key=score)
    felt = ['id', 'navn', 'kommune', 'fylke', 'sted', 'aktor', 'type', 'mw', 'kategori', 'status_samlet',
            'populasjon', 'konfliktnivå', 'formelle_steg', 'klager_og_konflikt', 'statnett', 'merknad', 'kilder',
            'konflikt_periode', 'konflikt_pågående', 'antall_formelle_klager', 'sist_sjekket']
    bolk = []
    for d in saker[:N]:
        x = {k: d.get(k, '') for k in felt}
        for k in ('formelle_steg', 'klager_og_konflikt', 'merknad', 'kilder'):
            if len(x[k]) > 900:
                x[k] = x[k][-900:]  # siste del er nyest
        x['sist_sjekket'] = status.get(d['id']) or d.get('sist_sjekket', '')
        x['gjennomgang'] = 'full' if score(d)[1] == 0 or d.get('populasjon') == 'Lansert plan' or d.get('kategori') == 'Under bygging' or not d.get('konfliktnivå', '0').startswith('0') else 'lett'
        bolk.append(x)
    json.dump(bolk, open(os.path.join(ROOT, 'bolk_aktuell.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(f'{len(bolk)} saker valgt av {len(saker)}:', ', '.join(b['id'] for b in bolk))


if __name__ == '__main__':
    main()
