# Månedlig søk etter nye datasentersaker

Den ukentlige gjennomgangen oppdaterer saker vi kjenner. Dette månedlige søket leter etter saker som **ikke** står i arbeidsboka. Det endrer aldri arbeidsboka.

## Avgrensning
Datasentre og datasenterplaner i Norge: egne bygg eller anlegg på minst ca. 1 MW, eller enhver sak som har vært gjenstand for en offentlig prosess (politisk sak, planinitiativ eller plan, byggesak, dispensasjon, NVE-konsesjon, utslippstillatelse, Statnett-reservasjon). Ta også med tidlige saker som bare er omtalt i medier (henvendelser, opsjoner på tomt, nei-vedtak).

## Før du søker
Les arkene `prosjekter` (kolonnene id, navn, kommune, sted, aktor, statnett) i nyeste `Datasenterutbygginger_Norge_vNN.xlsx`, slik at du kan sjekke hvert funn mot alle rader (navn, sted, kommune og aktør; samme tomt kan ha flere selskapsnavn).

Sjekk også funn mot tidligere `forslag/*_nye.json` og `forslag/*_oppdagelse.json`. Søk i tillegg på «energipark», «hydrogen» og «kraftkrevende industri», og på tidligere selskapsnavn.

## Kilder (gå gjennom alle, budsjett ca. 140 søk)
1. **Statnett**: tabeller over reservert kapasitet, kø og tilbaketrukne saker for forbruk (statnett.no). Se etter kunder/stasjoner som ikke finnes i `statnett`-kolonnen.
2. **NVE**: konsesjonssaker med «datasenter» i navn eller beskrivelse (nve.no/konsesjon). Nye saker siden forrige måned.
3. **Statsforvalterne**: høringer og vedtak om utslippstillatelse for datasentre (alle embeter).
4. **Nkom**: registeret over datasenteroperatører (CSV på nkom.no). Nye operatører eller adresser.
5. **Aggregatorer**: datacenternorway.no (prosjekter), baxtel.com (Norge), naboradar.no/datasentre, datacentermap.com/norway.
6. **Nyheter siste 5–6 uker**: søk på «datasenter» kombinert med «kommunestyret», «planinitiativ», «reguleringsplan», «tomt», «nei til», «klage», «innsigelse», og med hvert fylke. Også datacenterdynamics.com og datacenter-forum.com (Norge).
7. **Myndigheter og rapporter**: regjeringen.no (KDD-tolkninger, Stortingsspørsmål om datasentre), stortinget.no (skriftlige spørsmål), Teknologirådet, Nordavind DC Sites.

## Output
`forslag/<dagens dato>_oppdagelse.json`: en liste der hvert funn har
`navn, kommune, fylke, sted, aktor, mw, beskrivelse (maks 40 ord, egne ord), kilde_url, kilde_dato, sikkerhet (sikker|sannsynlig|mulig), mulig_samme_som (id eller tom), kildetype (statnett|nve|statsforvalter|nkom|aggregator|medier|myndighet)`.
Ta også med funn som trolig er duplikater, men sett `mulig_samme_som` – det er nyttig for kildetellingen.

Commit og push til `main` med melding «Datasentre: månedlig søk etter nye saker <dato> (N funn)».
