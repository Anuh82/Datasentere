"""Velg neste bolk saker til fast gjennomgang, ut fra et søkebudsjett.

Bruk: python3 verktoy/velg_bolk.py [søkebudsjett]   (standard 140)
Full gjennomgang regnes som 5 søk, lett sjekk som 2. Bolken fylles opp til
budsjettet er brukt, i prioritert rekkefølge.
Leser nyeste arbeidsbok (Datasenterutbygginger_Norge_v*.xlsx, ark «prosjekter»)
og sjekkstatus.csv. Skriver bolk_aktuell.json.

Prioritet: saker som aldri er sjekket først (viktige før andre); deretter etter
dager siden siste sjekk, der lanserte planer, anlegg under bygging og saker med
kjent eller pågående konflikt teller dobbelt. Etablerte anlegg uten konflikt
får lett sjekk og tas tidligst 180 dager etter forrige sjekk.
"""
import csv, glob, json, os, re, sys, datetime
import openpyxl

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BUDSJETT = int(sys.argv[1]) if len(sys.argv) > 1 else 140
KOST = {'full': 5, 'lett': 2}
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

    def viktig(d):
        return (d.get('populasjon') == 'Lansert plan' or d.get('kategori') == 'Under bygging'
                or not d.get('konfliktnivå', '0').startswith('0')
                or d.get('konflikt_pågående', '').lower() == 'ja')

    kandidater = []
    for d in saker:
        sist = status.get(d['id']) or d.get('sist_sjekket', '')
        v = viktig(d)
        if not sist:
            key = (0, 0 if v else 1, d['id'])
        else:
            dager = (TODAY - datetime.date.fromisoformat(sist[:10])).days
            if not v and dager < 180:
                continue
            if dager < 7:
                continue
            key = (1, -dager * (2 if v else 1), d['id'])
        kandidater.append((key, d, 'full' if v else 'lett', sist))
    kandidater.sort(key=lambda k: k[0])

    felt = ['id', 'navn', 'kommune', 'fylke', 'sted', 'aktor', 'type', 'mw', 'kategori', 'status_samlet',
            'populasjon', 'konfliktnivå', 'formelle_steg', 'klager_og_konflikt', 'statnett', 'merknad', 'kilder',
            'konflikt_periode', 'konflikt_pågående', 'antall_formelle_klager']
    bolk, brukt = [], 0
    for key, d, g, sist in kandidater:
        if brukt + KOST[g] > BUDSJETT:
            continue
        x = {k: d.get(k, '') for k in felt}
        for k in ('formelle_steg', 'klager_og_konflikt', 'merknad', 'kilder'):
            if len(x[k]) > 900:
                x[k] = x[k][-900:]  # siste del er nyest
        x['sist_sjekket'] = sist
        x['gjennomgang'] = g
        bolk.append(x)
        brukt += KOST[g]
    json.dump(bolk, open(os.path.join(ROOT, 'bolk_aktuell.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(f'{len(bolk)} saker valgt ({sum(b["gjennomgang"]=="full" for b in bolk)} full, '
          f'{sum(b["gjennomgang"]=="lett" for b in bolk)} lett; ca. {brukt} søk) av {len(kandidater)} aktuelle:',
          ', '.join(b['id'] for b in bolk))


if __name__ == '__main__':
    main()
