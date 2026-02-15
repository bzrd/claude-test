"""Einfacher Test: Laedt example.xml und gibt die SQL-Inserts aus."""

from xml_loader import lade_planpro
from sql_transformer import flatten, to_sql


def main():
    with open("example.xml", "r", encoding="utf-8") as f:
        xml_text = f.read()

    projekt = lade_planpro(xml_text)

    print(f"Projekt: {projekt.projekt_id}")
    print(f"Anzahl Signale: {len(projekt.signale)}")
    for signal in projekt.signale:
        print(f"  Signal: {signal.signal_id} ({signal.bezeichnung})")
        print(f"    Signalbegriffe: {len(signal.signalbegriffe)}")
        for sb in signal.signalbegriffe:
            print(f"      {sb.signalbegriff_id} -> {sb.konzept}")

    print()
    print("--- SQL-Inserts ---")
    zeilen = flatten(projekt)
    sql_text = to_sql(zeilen)
    print(sql_text)


if __name__ == "__main__":
    main()
