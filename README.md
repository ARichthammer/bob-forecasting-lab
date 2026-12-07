# Lab: Absatzprognose mit IBM Bob

In diesem Lab baut ihr mit dem Coding-Agenten **IBM Bob** eine Absatzprognose für das Jahr 2026, und zwar ohne selbst Code zu schreiben. Ihr beschreibt Bob, was ihr wollt, prüft seine Vorschläge und entscheidet. Am Ende tretet ihr gegeneinander an: Wessen Prognose liegt am nächsten an den echten Zahlen?

**Dauer:** 60 Minuten
**Vorkenntnisse:** keine Programmierkenntnisse nötig, Grundverständnis von Absatzplanung hilfreich

> Alle Daten in diesem Lab sind **synthetisch** erzeugt. Sie verhalten sich realistisch, stammen aber aus keinem echten Unternehmen.

---

## Die Ausgangslage

Ihr seid Controller einer Handelsregion und sollt die **wöchentliche Absatzplanung 2026** für sechs Artikel erstellen:

| Artikelnr | Artikel | Was ihn treibt |
|---|---|---|
| 100101 | Frischmilch 3,5% 1L | Grundbedarf, sehr stabil |
| 200204 | Pils Kasten 20x0,5L | Sommer, Feiertage, Fußball |
| 300311 | Grillwurst 6er Pack | Grillwetter, Vatertag, Pfingsten |
| 400417 | Speiseeis Vanille 1L | Temperatur |
| 500523 | Spargel weiss 1kg | nur in der Saison (April bis Juni) |
| 600629 | Gluehwein rot 1L | nur im Winter |

Zur Verfügung stehen drei Jahre Historie (2023 bis 2025) und einige externe Daten.

## Die Daten

| Datei | Inhalt |
|---|---|
| `data/absatz_wochen_roh.csv` | Wochenabsatz je Artikel 2023–2025, direkt aus dem Vorsystem exportiert, **nicht bereinigt** |
| `data/wetter_tage_roh.csv` | Tageswetter 2023–2025: Temperatur, Niederschlag, Sonnenstunden |
| `data/kalender_aktionen.csv` | Feiertage, Anlässe, Fußball-Turniere und die geplanten Handzettel-Aktionen **2023–2026** |
| `abgabe_vorlage.csv` | Format für eure Prognose 2026 (52 Wochen x 6 Artikel) |
| `evaluate.py` | Bewertet eure Prognose am Ende |
| `geschuetzt/loesung_und_test.zip` | Passwortgeschützt: bereinigte Daten und die Ist-Werte 2026. **Erst in Schritt 5 öffnen.** |

---

## Schritt 0: Einrichten (ca. 10 Min.)

### 0.1 Repository klonen und in Bob öffnen

```bash
git clone https://github.com/ARichthammer/bob-forecasting-lab.git
```

Startet Bob, wählt **File > Open Folder** und öffnet den geklonten Ordner. Links im Explorer seht ihr jetzt `data/`, `README.md` usw.

### 0.2 Bob kennenlernen

Rechts im Chat könnt ihr den **Modus** wählen:

- **Ask:** Fragen stellen und erklären lassen. Bob ändert nichts.
- **Plan:** Bob erstellt einen Plan, bevor etwas gebaut wird.
- **Code:** Bob schreibt Dateien und führt Befehle aus. Jede Aktion müsst ihr bestätigen.

Für dieses Lab arbeitet ihr hauptsächlich im Modus **Code**.

### 0.3 Python-Umgebung anlegen lassen

Wechselt in den Modus **Code** und schreibt:

```
Lege in diesem Projekt eine virtuelle Python-Umgebung im Ordner .venv an
und installiere die Pakete aus requirements.txt. Prüfe danach, ob sich
pandas, scikit-learn und statsforecast importieren lassen.
```

Bob schlägt euch Terminal-Befehle vor. Lest kurz, was er vorhat, und bestätigt.

<details>
<summary>Falls ihr es lieber selbst machen wollt</summary>

macOS / Linux:
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```
Windows (PowerShell):
```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```
</details>

---

## Schritt 1: Daten verstehen und aufbereiten (ca. 15 Min.)

Erst einmal sollt ihr verstehen, womit ihr arbeitet.

```
Schau dir die drei CSV-Dateien im Ordner data/ an. Beschreibe mir in einfachen
Worten, was drinsteht, welche Spalten es gibt und welche Datenqualitätsprobleme
dir auffallen. Ändere noch nichts.
```

Bob sollte unter anderem diese Probleme finden: deutsches Zahlen- und Datumsformat, uneinheitliche Artikelnamen, Duplikate, fehlende Wochen, Ausreißer, negative Werte und Lücken im Wetter. Findet er alles? Fragt nach, wenn euch etwas komisch vorkommt.

Danach lasst ihr die Daten bereinigen:

```
Schreibe ein Python-Skript 01_aufbereitung.py, das:
- die Absatzdaten bereinigt (Duplikate, fehlende Wochen, Ausreißer, negative Werte),
- das Tageswetter zu Wochenwerten (Montag bis Sonntag) zusammenfasst,
- aus dem Kalender Merkmale je Woche ableitet (Feiertage, Ostern, Fußball, Aktion je Artikel),
- alles zu einer Tabelle je Artikel und Woche zusammenführt,
- das Ergebnis als data/aufbereitet.csv speichert.
Die Rohdateien dürfen nicht verändert werden. Erstelle außerdem eine Grafik
mit dem Absatzverlauf je Artikel als PNG. Führe das Skript aus.
```

Öffnet die erzeugte Grafik. Erkennt ihr Saisonmuster, Ostern oder die Fußball-EM 2024?

> **Hängt ihr fest?** Fragt die Trainer. Im geschützten ZIP liegt ein fertig aufbereiteter Datensatz.

---

## Schritt 2: Erste Prognosen, Vorjahr und ARIMA (ca. 10 Min.)

Jede Prognose muss sich mit der einfachsten Methode messen: **„wie im Vorjahr“**.

```
Schreibe ein Skript 02_zeitreihe.py, das für jeden Artikel eine Prognose für
die 52 Wochen ab dem 29.12.2025 erstellt:
1. Vorjahreswert derselben Woche (saisonal naiv)
2. AutoARIMA mit Jahressaison (season_length=52) aus dem Paket statsforecast
Damit wir die Güte schon vorher abschätzen können: Trainiere zusätzlich nur auf
2023–2024, prognostiziere 2025 und berechne die WAPE je Artikel und Methode.
Speichere die Prognosen 2026 im Format von abgabe_vorlage.csv.
```

Das Zurückhalten von 2025 nennt man **Backtest**. So seht ihr, wie gut ein Modell ist, bevor die echten Zahlen da sind.

---

## Schritt 3: Machine Learning mit Lag-Variablen (ca. 10 Min.)

Statt „nur“ die Zeitreihe fortzuschreiben, lernt ein Regressionsmodell aus Merkmalen. Das wichtigste Merkmal ist zunächst der **Lag**: der Absatz derselben Woche vor 52 Wochen.

```
Schreibe ein Skript 03_ml_modell.py mit einem Gradient-Boosting-Modell
(HistGradientBoostingRegressor aus scikit-learn) über alle Artikel.
Merkmale: Artikel, Kalenderwoche, Absatz vor 52 Wochen (lag_52).
Bewerte es mit demselben Backtest wie in Schritt 2 und vergleiche die WAPE
mit Vorjahr und ARIMA in einer Tabelle.
```

Frage zum Nachdenken: Warum nutzen wir hier keinen Lag von 1 Woche, obwohl der letzte Wert doch am aussagekräftigsten wäre? Tipp: Wir prognostizieren ein ganzes Jahr im Voraus. Fragt Bob, wenn ihr unsicher seid.

---

## Schritt 4: Externe Daten dazunehmen (ca. 10 Min.)

Jetzt wird es spannend: Lassen sich mit Aktionen, Feiertagen und Wetter bessere Prognosen bauen?

```
Erweitere das ML-Modell um die externen Merkmale aus data/aufbereitet.csv:
Aktionen, Feiertage, Ostern, Pfingsten, Vatertag, Weihnachten, Fußball und Wetter.
Vergleiche im Backtest mehrere Varianten (nur Kalender und Aktionen, zusätzlich
Wetter, mit und ohne lag_52) und zeige mir die WAPE je Variante.
Erstelle mit der besten Variante die Prognose 2026 als prognose_2026.csv.
```

**Achtung, Denkfalle:** Für 2026 kennt ihr die Aktionen und Feiertage schon, denn sie stehen im Kalender. Das Wetter 2026 kennt ihr aber nicht. Was setzt ihr also für die Wetter-Merkmale ein? Besprecht das mit Bob, eine gängige Lösung ist der Durchschnitt der Vorjahre je Kalenderwoche.

Weitere Ideen, wenn Zeit bleibt:
- eigene Merkmale, zum Beispiel „Woche vor Ostern“ oder „Temperatur über 25 Grad“
- einzelne Modelle je Artikel statt eines gemeinsamen Modells
- die Prognosen mehrerer Modelle mitteln (Ensemble)

---

## Schritt 5: Die Stunde der Wahrheit (ca. 5 Min.)

Die Trainer geben jetzt das Passwort bekannt. Lasst Bob damit das Archiv entpacken:

```
Entpacke geschuetzt/loesung_und_test.zip mit dem Passwort <PASSWORT> in den
Ordner geschuetzt/ und bewerte danach meine Prognose mit
python evaluate.py prognose_2026.csv
```

<details>
<summary>Oder selbst im Terminal (mit aktivierter .venv)</summary>

```bash
python -c "import zipfile; zipfile.ZipFile('geschuetzt/loesung_und_test.zip').extractall('geschuetzt', pwd=b'<PASSWORT>')"
python evaluate.py prognose_2026.csv
```
</details>

`evaluate.py` zeigt je Artikel die **WAPE** (Fehler in Prozent der Ist-Menge) und den **Bias** (zu hoch oder zu niedrig geplant). Der **Score** ist die mittlere WAPE über alle Artikel. Nennt den Trainern euren Score, der niedrigste gewinnt.

Im Archiv liegt außerdem das tatsächliche Wetter 2026. Wie gut wäre eure Prognose geworden, wenn ihr das Wetter gekannt hättet?

---

## Weitere Verfahren zum Ausprobieren

Wer nach dem Lab weitermachen will, kann Bob nach diesen Verfahren fragen:

| Verfahren | Kurz erklärt |
|---|---|
| **Prophet** (Meta) | Zerlegt die Reihe in Trend, Saison und Feiertage, gut erklärbar |
| **ETS / Holt-Winters** | Exponentielle Glättung mit Trend und Saison, ein Klassiker |
| **Theta** | Einfaches, sehr robustes Zeitreihenverfahren |
| **LightGBM / XGBoost / CatBoost** | Weitere Gradient-Boosting-Bibliotheken. Auf dem Mac brauchen LightGBM und XGBoost zusätzlich `libomp` (`brew install libomp`) |
| **Random Forest** | Viele Entscheidungsbäume, robust und wenig zu tunen |
| **mlforecast / Darts** | Bibliotheken, die ML-Modelle speziell für Zeitreihen bündeln |
| **IBM Granite TimeSeries (TTM)** | Vortrainiertes Foundation Model von IBM für Zeitreihen, prognostiziert auch ohne eigenes Training |
| **Chronos (Amazon), TimesFM (Google)** | Weitere Foundation Models für Zeitreihen |

---

## Kleines Glossar

| Begriff | Bedeutung |
|---|---|
| **Saisonal naiv** | Prognose = Wert derselben Woche im Vorjahr |
| **ARIMA** | Klassisches statistisches Zeitreihenmodell, lernt aus den eigenen Vergangenheitswerten |
| **Lag** | Ein zeitlich verschobener Wert, z. B. `lag_52` = Absatz vor 52 Wochen |
| **Gradient Boosting** | ML-Verfahren aus vielen kleinen Entscheidungsbäumen, die sich gegenseitig korrigieren |
| **Backtest** | Ein vergangenes Jahr zurückhalten und so tun, als wäre es die Zukunft |
| **WAPE** | Summe der absoluten Abweichungen / Summe Ist, in Prozent |
| **Bias** | Systematisches Über- oder Unterplanen |

## Tipps für die Arbeit mit Bob

- **Lest, was Bob vorschlägt**, bevor ihr bestätigt. Ihr bleibt verantwortlich.
- **Fragt nach:** „Warum hast du das so gemacht?“ oder „Erkläre mir das Ergebnis, als wäre ich kein Data Scientist.“
- **Kleine Schritte:** lieber mehrere kurze Aufträge als einen riesigen.
- **Fehlermeldungen?** Einfach an Bob weitergeben: „Das Skript bricht mit diesem Fehler ab, bitte beheben.“
- Viel Erfolg bei der Prognose2026!
