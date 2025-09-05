import time
import pandas as pd
from datetime import datetime


# Startzeit erfassen
start_time = time.time()

# Aktuelles Datum und Uhrzeit im gewünschten Format (z.B. 'YYYY-MM-DD_HH-MM-SS')
timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

# Dateiname mit Timestamp
file_name = f"{timestamp}_Schicht_MA_Produktivität.csv"

df_insel = pd.read_csv("Inselzuordnung.csv", sep=";", header=0)

for jahr in range(2024, 2025):

    # CSV-Dateien laden mit der ersten Zeile als Header
    df_schicht = pd.read_csv(f"Schichtbesetzung_{jahr}.csv", sep=";", header=0)
    df_prod = pd.read_csv(f"Produktivitaeten_{jahr}.csv", sep=";", header=0)

    # Schichtbesetzung (Index für Anlagennr und Schicht_Start)
    schicht_spalten = df_schicht.columns.tolist()
    index_anlagennr_schicht = schicht_spalten.index('ANLAGENNR')  # Spalte "Anlagennr"
    index_datum_schicht = schicht_spalten.index('SCHICHT_START')  # Spalte "Schicht_Start"
    index_pruefer = schicht_spalten.index('PRUEFER')  # Spalte "PRUEFER"
    mitarbeiter_indices = [schicht_spalten.index(f'PERSONAL_{i}') for i in range(2, 13)] 

    # Inselzuordnung (Index für SAP-Senke und Anlagennr)
    insel_spalten = df_insel.columns.tolist()
    index_sap_senke = insel_spalten.index('SAP-Senke')  # Spalte "SAP-Senke"
    index_anlagennr_insel = insel_spalten.index('Anlagennummer')  # Spalte "Anlagennummer"

    # Produktivität (Index für Zeit und SAP-Senke)
    prod_spalten = df_prod.columns.tolist()
    index_datum_prod = prod_spalten.index('Zeit')  # Spalte "Zeit"
    index_sap_prod = prod_spalten.index('Organisation mit Hierarchie/Nummer')  # Spalte "Organisation mit Hierarchie/Nummer"

    # Entferne führende Nullen einmal für die Anlagennummer in `df_insel` (vor der Schleife)
    df_insel.iloc[:, index_anlagennr_insel] = df_insel.iloc[:, index_anlagennr_insel].astype(str).str.lstrip('0')

    # Ergebnisliste
    rows = []

    # Iteriere durch die Schichtbesetzung
    for _, zeile in df_schicht.iterrows():
        # Entferne führende Nullen von der Anlagennummer der Schichtbesetzung
        anlagennr = str(zeile.iloc[index_anlagennr_schicht]).lstrip('0')  # ANLAGENNR ohne führende Nullen
        datum = zeile.iloc[index_datum_schicht]  # SCHICHT_START
        
        # Debugging-Ausgabe für Anlagennr und Datum
        #print(f"Überprüfe Zeile: Anlagennr = {anlagennr}, Datum = {datum}")
        
        # Jetzt den Vergleich durchführen
        insel_zeile = df_insel[df_insel.iloc[:, index_anlagennr_insel] == anlagennr]

        if insel_zeile.empty:
            #print(f"Keine SAP-Senke gefunden für Anlagennr {anlagennr}")
            continue
        sap_senke = str(insel_zeile.iloc[0, index_sap_senke])  # SAP-Senke
        
        
        # Debugging-Ausgabe für SAP-Senke
        #print(f"Gefundene SAP-Senke: {sap_senke_with_I}")
        
        # Produktivität suchen mit Debugging-Prints
        # Produktivität suchen mit korrektem Datumsformat
        # Produktivität suchen mit korrekt formatierten Daten
        prod_zeilen = df_prod[
            (df_prod.iloc[:, index_sap_prod].str.contains(sap_senke)) &  # SAP-Senke abgleichen
            (pd.to_datetime(df_prod.iloc[:, index_datum_prod], format='%d.%m.%Y').dt.date == pd.to_datetime(datum, format='%d.%m.%Y %H:%M').date())  # Datum abgleichen (ohne Zeit)
        ]
        
        # Debugging-Ausgabe für Produktivität
        #print(f"Gefundene Produktivität für {sap_senke_with_I} und Datum {datum}: {len(prod_zeilen)} Zeilen gefunden.")
        
        # Mitarbeiterliste sammeln (PRUEFER, PERSONAL_1 bis PERSONAL_12)
        mitarbeiter = []
        # Füge PRUEFER hinzu
        pruefer = zeile.iloc[index_pruefer]  # PRUEFER-Spalte direkt ansprechen
        if pd.notna(pruefer) and pruefer != "":
            mitarbeiter.append(pruefer)
        
        # Füge PERSONAL_1 bis PERSONAL_12 hinzu
        for spalte in mitarbeiter_indices:
            ma = zeile.iloc[spalte]  # Mitarbeiter-Spalten direkt ansprechen
            if pd.notna(ma) and ma != "":
                mitarbeiter.append(ma)
        
        # Überprüfen, ob nachfolgende Zellen leer sind (doppelte leere Zellen)
        for ma in mitarbeiter:
            for _, prod in prod_zeilen.iterrows():
                # Alle Produktivitäts-Spalten aus der Produktivitätstabelle hinzufügen
                row = {
                    "Datum": pd.to_datetime(datum, format='%d.%m.%Y %H:%M').date(),
                    "Mitarbeiter": int(ma),
                    "SAP-Senke": sap_senke
                }
                for spalte in prod_spalten[3:]:  # Spalten ab Index 3 (Produktivität)
                    row[spalte] = prod[spalte]  # Füge den entsprechenden Produktivitätswert hinzu
                rows.append(row)

# Ergebnis speichern
df_out = pd.DataFrame(rows)

# Ergebnis speichern, falls Zeilen gefunden wurden
if not df_out.empty:
    df_out = df_out.drop_duplicates()
    df_out.to_csv(file_name, sep=";", index=False)
else:
    print("Keine Daten zum Speichern gefunden.")

# Debugging-Ausgabe für die endgültige Anzahl der Ergebnisse
print(f"Gefundene Zeilen insgesamt: {len(df_out)}")

# Endzeit erfassen
end_time = time.time()

# Laufzeit berechnen
execution_time = end_time - start_time

# Ausgabe der Laufzeit
print(f"Das Programm hat {execution_time:.2f} Sekunden benötigt.")
