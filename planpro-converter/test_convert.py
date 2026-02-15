"""Einfacher Test: Laedt example.xml und gibt die SQL-Inserts aus."""

from planpro.loader import lade_planpro
from transform_signal import transform


def main():
    with open("example.xml", "r", encoding="utf-8") as f:
        xml_text = f.read()

    modell = lade_planpro(xml_text)

    print(f"Projekt: {modell.projekt_id}")
    print(f"Signale: {len(modell.signale)}")
    for sid, signal in modell.signale.items():
        print(f"  {sid}: {signal.bezeichnung}")

    print(f"Signal_Rahmen: {len(modell.signal_rahmen)}")
    for rid, rahmen in modell.signal_rahmen.items():
        print(f"  {rid}")
        print(f"    -> Signal: {rahmen.id_signal}")
        print(f"    -> Begriffe: {rahmen.id_signalbegriffe}")

    print(f"Signalbegriffe: {len(modell.signalbegriffe)}")
    for bid, begriff in modell.signalbegriffe.items():
        print(f"  {bid}: {begriff.konzept}")

    print()
    print("--- SQL-Inserts ---")
    sql_text = transform(modell)
    print(sql_text)


if __name__ == "__main__":
    main()
