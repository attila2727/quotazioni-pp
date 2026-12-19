# Quotazioni per Portfolio Performance

Ogni giorno lavorativo scarica da Euronext le chiusure dei titoli elencati in `titoli.csv`
e le salva in `json/<ISIN>.json`.

## Installazione (una volta sola)
1. Su github.com crea un repository **pubblico** chiamato `quotazioni-pp`.
2. Nella pagina del repository: *Add file > Upload files*. Trascina dentro tutto il contenuto
   di questa cartella, compresa `.github`, e premi *Commit changes*.
   Se `.github` non viene caricata: *Add file > Create new file*, nome
   `.github/workflows/aggiorna.yml`, e incolla il contenuto del file.
3. Scheda *Actions* > *Aggiorna quotazioni* > *Run workflow*. Deve finire con la spunta verde.

## In Portfolio Performance
Modifica titolo > Quotazioni storiche, uguale per tutti i titoli:
- Fornitore: `JSON`
- URL del Feed: `https://raw.githubusercontent.com/attila2727/quotazioni-pp/main/json/{ISIN}.json`
- Percorso a data: `$[*].date`
- Percorso a chiusura: `$[*].close`

`{ISIN}` va lasciato scritto cosi': lo sostituisce il programma con l'ISIN del titolo.

## Aggiungere un titolo
Aggiungi una riga a `titoli.csv`: ISIN usato in Portfolio Performance; ISIN-MERCATO; nome.
Il mercato e' `MOTX` per il MOT, `ETLX` per EuroTLX. Se hai un BTP con l'ISIN speciale del
collocamento, nella seconda colonna metti l'ISIN scambiato sul mercato.
