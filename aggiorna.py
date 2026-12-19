"""Scarica le chiusure da Euronext (MOT / EuroTLX) e crea un file JSON per titolo,
leggibile da Portfolio Performance. Usa solo la libreria standard di Python."""
import csv
import json
import sys
import time
import urllib.request
from datetime import datetime
from pathlib import Path

BASE = Path(__file__).resolve().parent
URL = "https://live.euronext.com/en/ajax/AwlHistoricalPrice/getFullDownloadAjax/{}?format=csv"


def scarica(codice):
    """Restituisce {data ISO: chiusura}. Riprova fino a 3 volte."""
    errore = None
    for tentativo in range(3):
        if tentativo:
            time.sleep(20)
        try:
            req = urllib.request.Request(URL.format(codice), headers={"User-Agent": "quotazioni-pp (uso personale)"})
            with urllib.request.urlopen(req, timeout=40) as r:
                righe = r.read().decode("utf-8-sig").splitlines()
            inizio = next(i for i, x in enumerate(righe) if x.startswith("Date;"))
            prezzi = {}
            for riga in csv.DictReader(righe[inizio:], delimiter=";"):
                try:
                    giorno = datetime.strptime(riga["Date"], "%d/%m/%Y").date().isoformat()
                    chiusura = float(riga["Close"])
                except (TypeError, ValueError):
                    continue
                if chiusura > 0:
                    prezzi[giorno] = chiusura
            if prezzi:
                return prezzi
            errore = "nessun prezzo nella risposta"
        except Exception as e:  # rete, formato cambiato, ecc.
            errore = repr(e)
    raise RuntimeError(errore)


def main():
    (BASE / "json").mkdir(exist_ok=True)
    errori = 0
    with open(BASE / "titoli.csv", encoding="utf-8-sig", newline="") as f:
        titoli = list(csv.DictReader(f, delimiter=";"))
    for t in titoli:
        isin, codice = t["isin_pp"].strip(), t["codice_euronext"].strip()
        file = BASE / "json" / f"{isin}.json"
        # Euronext fornisce circa 2 anni: i prezzi piu' vecchi gia' salvati restano.
        prezzi = {x["date"]: x["close"] for x in json.loads(file.read_text())} if file.exists() else {}
        try:
            prezzi.update(scarica(codice))
        except RuntimeError as e:
            errori += 1
            print(f"ERRORE {isin} ({codice}): {e}")
            continue
        dati = [{"date": d, "close": prezzi[d]} for d in sorted(prezzi)]
        file.write_text("[\n" + ",\n".join(json.dumps(x) for x in dati) + "\n]\n")
        print(f"OK {isin}: {len(dati)} prezzi, ultimo {dati[-1]['date']} = {dati[-1]['close']}")
        time.sleep(2)
    return 1 if errori else 0


if __name__ == "__main__":
    sys.exit(main())
