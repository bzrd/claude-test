from models import Projekt, SignalZeile


# ============================================================
# SQL-KONFIGURATION
#
# Hier wird festgelegt in welche Tabelle und Spalten die Daten
# geschrieben werden. Wenn sich die Datenbank-Struktur aendert,
# muessen nur diese Werte und das Mapping in zeile_zu_werte()
# angepasst werden.
# ============================================================

TABELLEN_NAME = "signal_begriffe"

# Spalten in der Reihenfolge wie sie im INSERT erscheinen sollen
SPALTEN = [
    "projekt_id",
    "signal_id",
    "signal_bezeichnung",
    "signalbegriff_id",
    "signalbegriff_konzept",
]


def flatten(projekt):
    """Wandelt die hierarchischen Daten in flache Zeilen um.

    Jede Kombination aus Projekt + Signal + Signalbegriff
    ergibt eine Zeile.
    """
    zeilen = []
    for signal in projekt.signale:
        for begriff in signal.signalbegriffe:
            zeile = SignalZeile(
                projekt_id=projekt.projekt_id,
                signal_id=signal.signal_id,
                signal_bezeichnung=signal.bezeichnung,
                signalbegriff_id=begriff.signalbegriff_id,
                signalbegriff_konzept=begriff.konzept,
            )
            zeilen.append(zeile)
    return zeilen


def to_sql(zeilen):
    """Erzeugt SQL-INSERT-Statements aus den flachen Zeilen.

    Jede Zeile wird zu genau einem INSERT-Statement.
    """
    lines = []
    for zeile in zeilen:
        werte = zeile_zu_werte(zeile)
        spalten_str = ", ".join(SPALTEN)
        werte_str = ", ".join(_escape(w) for w in werte)
        line = f"INSERT INTO {TABELLEN_NAME} ({spalten_str}) VALUES ({werte_str});"
        lines.append(line)
    return "\n".join(lines)


def zeile_zu_werte(zeile):
    """Mapping: Bestimmt welches Feld in welche Spalte kommt.

    Die Reihenfolge muss zur Liste SPALTEN passen.
    Wenn neue Spalten hinzukommen, muessen sie hier und
    in SPALTEN ergaenzt werden.
    """
    return [
        zeile.projekt_id,
        zeile.signal_id,
        zeile.signal_bezeichnung,
        zeile.signalbegriff_id,
        zeile.signalbegriff_konzept,
    ]


def _escape(wert):
    """Escaped einen Wert fuer SQL (einfache Anfuehrungszeichen)."""
    safe = wert.replace("'", "''")
    return f"'{safe}'"
