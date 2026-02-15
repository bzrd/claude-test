from dataclasses import dataclass, field


@dataclass
class Signalbegriff:
    """Ein Signalbegriff eines Signals."""
    signalbegriff_id: str = ""
    konzept: str = ""  # z.B. "Hp0", "Ks1", "Zs1"


@dataclass
class Signal:
    """Ein Signal mit seinen Signalbegriffen."""
    signal_id: str = ""
    bezeichnung: str = ""
    signalbegriffe: list = field(default_factory=list)


@dataclass
class Projekt:
    """Ein PlanPro-Projekt mit seinen Signalen."""
    projekt_id: str = ""
    signale: list = field(default_factory=list)


@dataclass
class SignalZeile:
    """Eine flache, denormalisierte Zeile fuer SQL-Inserts.

    Compound Key: projekt_id + signal_id + signalbegriff_id
    Ein Projekt hat viele Signale. Ein Signal hat viele Signalbegriffe.
    """
    projekt_id: str = ""
    signal_id: str = ""
    signal_bezeichnung: str = ""
    signalbegriff_id: str = ""
    signalbegriff_konzept: str = ""
