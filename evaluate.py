"""Bewertet eine Prognose fuer 2026 gegen die Ist-Werte.

Aufruf (im Projektordner, mit aktivierter .venv):
    python evaluate.py meine_prognose.csv

Die Prognose-Datei muss das Format von abgabe_vorlage.csv haben:
    week_start, artikelnummer, artikel, prognose

Die Ist-Werte liegen in geschuetzt/test/ist_2026.csv - erst nach dem Entpacken
des ZIP-Archivs (Passwort gibt es am Ende des Labs).

Kennzahlen:
  WAPE = Summe |Ist - Prognose| / Summe Ist   (je kleiner, desto besser)
  Bias = Summe (Prognose - Ist) / Summe Ist   (> 0: zu hoch geplant, < 0: zu niedrig)
  Score = Mittelwert der WAPE ueber alle 6 Artikel
"""
import sys
from pathlib import Path

import pandas as pd

ACTUALS = Path(__file__).parent / "geschuetzt" / "test" / "ist_2026.csv"


def main():
    if len(sys.argv) != 2:
        sys.exit("Aufruf: python evaluate.py <prognose.csv>")
    if not ACTUALS.exists():
        sys.exit(f"Ist-Werte nicht gefunden: {ACTUALS}\n"
                 "Bitte zuerst geschuetzt/loesung_und_test.zip mit dem Passwort entpacken (siehe README).")

    fc = pd.read_csv(sys.argv[1], dtype={"artikelnummer": str})
    act = pd.read_csv(ACTUALS, dtype={"artikelnummer": str})

    missing = {"week_start", "artikelnummer", "prognose"} - set(fc.columns)
    if missing:
        sys.exit(f"Spalten fehlen in der Prognose: {sorted(missing)}")

    fc["prognose"] = pd.to_numeric(fc["prognose"], errors="coerce")
    df = act.merge(fc[["week_start", "artikelnummer", "prognose"]], on=["week_start", "artikelnummer"], how="left")
    n_missing = int(df["prognose"].isna().sum())
    if n_missing:
        sys.exit(f"{n_missing} von {len(df)} Prognosewerten fehlen oder sind leer. "
                 "Es werden 52 Wochen x 6 Artikel erwartet.")

    df["abs_fehler"] = (df["absatz"] - df["prognose"]).abs()
    df["fehler"] = df["prognose"] - df["absatz"]
    res = df.groupby(["artikelnummer", "artikel"]).agg(
        ist=("absatz", "sum"), prognose=("prognose", "sum"),
        abs_fehler=("abs_fehler", "sum"), fehler=("fehler", "sum"))
    res["WAPE_%"] = 100 * res["abs_fehler"] / res["ist"]
    res["Bias_%"] = 100 * res["fehler"] / res["ist"]

    print("\nErgebnis je Artikel (Testjahr 2026, 52 Wochen)\n")
    show = res.reset_index()[["artikel", "ist", "prognose", "WAPE_%", "Bias_%"]]
    print(show.to_string(index=False, float_format=lambda v: f"{v:,.1f}"))
    score = res["WAPE_%"].mean()
    print(f"\n>>> SCORE (mittlere WAPE): {score:.2f} %   <- diese Zahl fuer das Leaderboard\n")


if __name__ == "__main__":
    main()
