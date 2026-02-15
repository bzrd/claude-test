from dataclasses import dataclass, field


# ============================================================
# PlanPro-Datenobjekte
#
# Jedes Objekt entspricht einem Element im PlanPro-Container.
# Referenzen auf andere Objekte werden als ID (String) gespeichert,
# nicht als Objektverweis. Die Aufloesung passiert beim Zugriff
# ueber das PlanProModell.
#
# Neue Objekttypen: Dataclass hier anlegen, dann als Dict
# in PlanProModell ergaenzen.
# ============================================================


@dataclass
class Signal:
    identitaet: str = ""
    bezeichnung: str = ""


@dataclass
class SignalRahmen:
    identitaet: str = ""
    id_signal: str = ""                                  # -> Signal.identitaet
    id_signalbegriffe: list = field(default_factory=list) # -> [Signalbegriff.identitaet]


@dataclass
class Signalbegriff:
    identitaet: str = ""
    konzept: str = ""


@dataclass
class PlanProModell:
    """Alle geladenen PlanPro-Objekte.

    Jeder Objekttyp ist ein Dict: identitaet -> Objekt.
    Funktioniert wie eine einfache In-Memory-Datenbank.
    Referenzen zwischen Objekten werden ueber die Dicts aufgeloest.

    Beispiel:
        signal = modell.signale[rahmen.id_signal]
    """
    projekt_id: str = ""
    signale: dict = field(default_factory=dict)
    signal_rahmen: dict = field(default_factory=dict)
    signalbegriffe: dict = field(default_factory=dict)
