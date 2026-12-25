# Fast gjennomgang av datasentersaker i Norge

Dette repoet inneholder en forskningsdatabase over alle etablerte datasentre og alle lanserte datasenterplaner i Norge (D-ICE LAB / LANDSCAPE, NORCE, Andreas Nordang Uhre). En fast oppgave går gjennom en bolk saker hver uke og leter etter ny informasjon. Kjøringen **endrer aldri arbeidsboka**; den legger forslag i `forslag/`, som gjennomgås og innarbeides manuelt.

## Filer
- `Datasenterutbygginger_Norge_vNN.xlsx` – arbeidsboka (ark `prosjekter`). Nyeste versjon brukes.
- `sjekkstatus.csv` – når hver sak sist ble søkt på (oppdateres av kjøringen).
- `forslag/ÅÅÅÅ-MM-DD.json` – endringsforslag fra hver kjøring.
- `forslag/ÅÅÅÅ-MM-DD_nye.json` – mulige nye saker fra hver kjøring.
- `verktoy/velg_bolk.py`, `verktoy/oppdater_status.py` – hjelpeskript.

## Slik går en kjøring
1. `python3 verktoy/velg_bolk.py` → skriver `bolk_aktuell.json` (bolken er tilpasset et budsjett på ca. 140 søk).
2. Gå gjennom sakene i `bolk_aktuell.json` selv, én for én (ikke deleger til underagenter: søkekvoten er felles). Budsjett ca. 140–150 nettsøk totalt.
   - `gjennomgang: full`: 3–6 søk. `lett`: 1–2 søk.
   - Søk på norsk med navn, sted, kommune og aktør. Bruk kommunens egne sider (møtebøker, planinnsyn), lokalaviser (ingresser), NVE, Statsforvalteren, regjeringen.no.
   - eInnsyn.no og arealplaner.no blokkerer automatisk henting – ikke bruk tid på dem.
3. Skriv `forslag/<dagens dato>.json` (format under). Lagre fila underveis (minst etter hver 5. sak).
4. `python3 verktoy/oppdater_status.py forslag/<dagens dato>.json`
5. Slett `bolk_aktuell.json`, commit og push til `main` med melding «Datasentre: fast gjennomgang <dato> (N saker)».

## Hva du ser etter
Endret status (vedtatt, avslått, trukket, satt på vent, gjenopptatt, byggestart, i drift, nedlagt), nye formelle steg med dato (planinitiativ, oppstart, offentlig ettersyn, vedtak, rammetillatelse, dispensasjon, NVE-konsesjon, utslippstillatelse), ny utbygger/eier/MW/sted, klager, innsigelser, lovlighetskontroll, Statsforvalterens opphevelser, politiske stoppvedtak, protester.

## Konfliktnivå (høyeste nivå saken noen gang har nådd)
0 Ingen kjent konflikt · 1 Kritikk, motstand eller politisk friksjon · 2 Formell klage eller rettslig skritt · 3 Regional/statlig innsigelse eller inngripen (inkl. Statsforvalteren opphever vedtak) · 4 Stanset (av kommune/stat, eller av utbygger med henvisning til lokal motstand). Planer stanset av NVE, marked eller pris uten kjent motstand kodes IKKE 4.

## Kildekrav
- Hvert forslag: kilde-URL og dato for hendelsen.
- `sikkerhet`: «sikker» (offentlig dokument eller to uavhengige medier), «sannsynlig» (ett troverdig medium), «mulig» (bare Baxtel, naboradar, datacentermap, aggregatorer, AI-sammendrag).
- Korte egne formuleringer (maks ca. 40 ord). Ikke kopier tekst.
- Ikke foreslå det som allerede står i raden.

## Format for `forslag/<dato>.json`
En liste med én post per sak i bolken:
```json
{
 "id": "D03", "sokt": true, "ny_info": true,
 "forslag": [
  {"felt": "status_samlet|kategori|formelle_steg|klager_og_konflikt|konfliktnivå|aktor|mw|sted|merknad|annet",
   "ny_verdi": "kort tekst; for formelle_steg/klager: «ÅÅÅÅ-MM-DD: hva»",
   "kilde_url": "https://...", "kilde_dato": "ÅÅÅÅ-MM-DD", "sikkerhet": "sikker|sannsynlig|mulig",
   "begrunnelse": "kort"}
 ],
 "konflikt_periode": "2024–2025", "konflikt_pagaende": "ja|nei|ukjent", "antall_formelle_klager": 0,
 "kommentar": "valgfritt"
}
```
`sokt` = true bare hvis saken faktisk ble søkt på (ikke hvis søkekvoten tok slutt før du kom dit). Konfliktvariablene fylles for saker med nivå ≥1.

## Mulige nye saker
Legg datasenterprosjekter i Norge som ikke finnes i arbeidsboka (sjekk navn, sted og aktør mot alle rader) i `forslag/<dato>_nye.json` med navn, kommune, aktør, kort beskrivelse, kilde_url, dato og sikkerhet.

Les også tidligere `forslag/*_nye.json` og `forslag/*_oppdagelse.json`. Ikke meld samme sak som ny på nytt. Er det søkebudsjett igjen etter bolken, følg opp kandidater som ikke står i arbeidsboka (1–3 søk hver), og skriv ny informasjon i dagens `_nye.json` under samme navn.
