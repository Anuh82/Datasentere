# Datasentere

Database over alle etablerte datasentre og alle lanserte datasenterplaner i Norge, med koding av formelle steg, status og konfliktnivå. Brukes i D-ICE LAB (WP7) og LANDSCAPE, NORCE.

- `Datasenterutbygginger_Norge_vNN.xlsx` – arbeidsboka. Arket `avgjørelser_vNN` samler saker som venter på avgjørelse; arket `prosjekter` er hoveddataene.
- `INSTRUKS.md` – kodeskjema og arbeidsgang for den ukentlige automatiske gjennomgangen.
- `OPPDAGELSE.md` – arbeidsgang for det månedlige søket etter nye saker.
- `sjekkstatus.csv` – når hver sak sist ble søkt på.
- `forslag/` – endringsforslag fra hver gjennomgang. Forslagene innarbeides manuelt i en ny versjon av arbeidsboka.
- `verktoy/` – skript som velger neste bolk og oppdaterer sjekkstatus.

Kjøringene endrer aldri arbeidsboka.
