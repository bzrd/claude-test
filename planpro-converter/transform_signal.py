# ============================================================
# Transformer: Signal + Rahmen + Signalbegriff -> SQL Inserts
#
# Navigiert die Referenzkette:
#   Signal_Rahmen -> Signal    (ueber id_signal)
#   Signal_Rahmen -> Signalbegriff (ueber id_signalbegriffe)
#
# Jede Kombination ergibt eine Zeile / ein INSERT.
# ============================================================

TABELLEN_NAME = "signal_begriffe"

SPALTEN = [
    "projekt_id",
    "signal_id",
    "signal_bezeichnung",
    "rahmen_id",
    "signalbegriff_id",
    "signalbegriff_konzept",
]


def transform(modell):
    """Erzeugt SQL-Inserts aus dem PlanPro-Modell.

    Einstiegspunkt ist der Signal_Rahmen, weil er die Verbindung
    zwischen Signal und Signalbegriff kennt.
    """
    zeilen = []

    for rahmen in modell.signal_rahmen.values():
        signal = modell.signale.get(rahmen.id_signal)
        if signal is None:
            continue

        for begriff_id in rahmen.id_signalbegriffe:
            begriff = modell.signalbegriffe.get(begriff_id)
            if begriff is None:
                continue

            insert = _baue_insert(modell, signal, rahmen, begriff)
            zeilen.append(insert)

    return "\n".join(zeilen)


def _baue_insert(modell, signal, rahmen, begriff):
    """Baut ein einzelnes INSERT-Statement.

    Mapping: Welches Feld in welche Spalte.
    Reihenfolge muss zu SPALTEN passen.
    """
    werte = [
        modell.projekt_id,
        signal.identitaet,
        signal.bezeichnung,
        rahmen.identitaet,
        begriff.identitaet,
        begriff.konzept,
    ]

    spalten_str = ", ".join(SPALTEN)
    werte_str = ", ".join(_escape(w) for w in werte)
    return f"INSERT INTO {TABELLEN_NAME} ({spalten_str}) VALUES ({werte_str});"


def _escape(wert):
    """Escaped einen Wert fuer SQL."""
    safe = wert.replace("'", "''")
    return f"'{safe}'"
