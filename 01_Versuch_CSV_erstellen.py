import pandas as pd

spalten = [
    "schicht_id","mitarbeiter_id","linie_id","werk_id","schicht_art","beginn","ende",
    "rolle","erfahrung_jahre","qualifikations_level","alter","trainingsstunden_90t","ueberstundenquote_30t",
    "soll_mitarbeiterzahl","ist_mitarbeiterzahl","soll_output","maschinenverfuegbarkeit","stillstands_min",
    "materialmangel_flag","feiertag_flag","wochenende_flag","wochentag",
    "output_team","output_mitarbeiter","qualitaet_ppm_team","effizienz_prozent_team"
]

zeilen = []

for i in range(100):
    # Variablen pro Zeile (Beispielwerte)
    schicht_id = f"2025-01-15_L12_F_{i}"
    mitarbeiter_id = f"id_{i:03d}"
    linie_id = "L12"
    werk_id = "WerkA"
    schicht_art = "F"
    beginn = pd.Timestamp("2025-01-15 06:00:00")   # echtes Datum/Zeitobjekt
    ende = pd.Timestamp("2025-01-15 14:00:00")
    rolle = "Operator" if i % 2 == 0 else "Leader"
    erfahrung_jahre = i % 10
    qualifikations_level = (i % 5) + 1
    alter = 20 + (i % 30)
    trainingsstunden_90t = round(i * 0.1, 1)
    ueberstundenquote_30t = round((i % 5) * 0.05, 2)

    soll_mitarbeiterzahl = 8
    ist_mitarbeiterzahl = 7
    soll_output = 1200
    maschinenverfuegbarkeit = 0.95
    stillstands_min = i % 60
    materialmangel_flag = 0
    feiertag_flag = 0
    wochenende_flag = 0
    wochentag = (i % 7) + 1

    output_team = 1000 + i
    output_mitarbeiter = 200 + (i % 50)
    qualitaet_ppm_team = 450 + (i % 30)
    effizienz_prozent_team = 100 + (i % 10)

    zeile = [
        schicht_id, mitarbeiter_id, linie_id, werk_id, schicht_art, beginn, ende,
        rolle, erfahrung_jahre, qualifikations_level, alter, trainingsstunden_90t, ueberstundenquote_30t,
        soll_mitarbeiterzahl, ist_mitarbeiterzahl, soll_output, maschinenverfuegbarkeit, stillstands_min,
        materialmangel_flag, feiertag_flag, wochenende_flag, wochentag,
        output_team, output_mitarbeiter, qualitaet_ppm_team, effizienz_prozent_team
    ]
    zeilen.append(zeile)


df = pd.DataFrame(zeilen, columns=spalten)

datei = "schicht_daten.xlsx"
df.to_excel(datei, index=False)

print(f"Fertig: {len(df)} Zeilen in {datei} gespeichert.")
