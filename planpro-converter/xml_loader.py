import xml.etree.ElementTree as ET
from models import Projekt, Signal, Signalbegriff


# ============================================================
# XML-PFADE
#
# Hier werden alle XPath-Ausdruecke definiert, die bestimmen
# wo im PlanPro-XML die einzelnen Daten zu finden sind.
#
# Wenn sich die PlanPro-Version oder die Struktur aendert,
# muessen nur diese Pfade angepasst werden.
#
# Namespaces werden beim Laden automatisch entfernt, deshalb
# koennen die Pfade ohne Namespace-Praefixe geschrieben werden.
# ============================================================

# Pfad zum Projekt-Identifier
PFAD_PROJEKT_ID = ".//Planung_Gruppe/Fuehrende_Oertlichkeit/Wert"

# Pfad zu allen Signal-Elementen
PFAD_SIGNALE = ".//Container/Signal"

# Pfade innerhalb eines Signal-Elements
PFAD_SIGNAL_ID = "Identitaet/Wert"
PFAD_SIGNAL_BEZEICHNUNG = "Bezeichnung/Bezeichnung_Tabelle/Wert"

# Pfad zu allen Signal_Signalbegriff-Elementen
# (In PlanPro sind das separate Objekte im Container,
#  die ueber ID_Signal auf ein Signal verweisen)
PFAD_SIGNALBEGRIFFE = ".//Container/Signal_Signalbegriff"

# Pfade innerhalb eines Signal_Signalbegriff-Elements
PFAD_SIGNALBEGRIFF_ID = "Identitaet/Wert"
PFAD_SIGNALBEGRIFF_ID_SIGNAL = "ID_Signal/Wert"
PFAD_SIGNALBEGRIFF_KONZEPT = "Signalbegriff_ID/Symbol/Wert"


def lade_planpro(xml_text):
    """Laedt PlanPro-XML und gibt ein Projekt-Objekt zurueck."""
    root = ET.fromstring(xml_text)
    _strip_namespaces(root)

    projekt_id = _finde_text(root, PFAD_PROJEKT_ID, "unbekannt")

    # Alle Signale einlesen
    signale = {}
    for signal_elem in root.findall(PFAD_SIGNALE):
        signal = _parse_signal(signal_elem)
        signale[signal.signal_id] = signal

    # Alle Signalbegriffe einlesen und den passenden Signalen zuordnen
    for sb_elem in root.findall(PFAD_SIGNALBEGRIFFE):
        signalbegriff = _parse_signalbegriff(sb_elem)
        signal_ref = _finde_text(sb_elem, PFAD_SIGNALBEGRIFF_ID_SIGNAL)
        if signal_ref in signale:
            signale[signal_ref].signalbegriffe.append(signalbegriff)

    return Projekt(
        projekt_id=projekt_id,
        signale=list(signale.values()),
    )


def _parse_signal(elem):
    """Parst ein einzelnes Signal-Element."""
    return Signal(
        signal_id=_finde_text(elem, PFAD_SIGNAL_ID),
        bezeichnung=_finde_text(elem, PFAD_SIGNAL_BEZEICHNUNG),
        signalbegriffe=[],
    )


def _parse_signalbegriff(elem):
    """Parst ein einzelnes Signal_Signalbegriff-Element."""
    return Signalbegriff(
        signalbegriff_id=_finde_text(elem, PFAD_SIGNALBEGRIFF_ID),
        konzept=_finde_text(elem, PFAD_SIGNALBEGRIFF_KONZEPT),
    )


def _finde_text(elem, pfad, default=""):
    """Findet den Text eines Elements anhand eines XPath-Pfads."""
    found = elem.find(pfad)
    if found is not None and found.text:
        return found.text.strip()
    return default


def _strip_namespaces(root):
    """Entfernt alle XML-Namespaces fuer einfachere XPath-Abfragen.

    PlanPro-XML nutzt Namespaces, die sich je nach Version aendern.
    Durch das Entfernen koennen die XPath-Pfade einfach ohne
    Namespace-Praefixe geschrieben werden.
    """
    for elem in root.iter():
        if "}" in elem.tag:
            elem.tag = elem.tag.split("}", 1)[1]
        new_attrib = {}
        for key, value in elem.attrib.items():
            if "}" in key:
                key = key.split("}", 1)[1]
            new_attrib[key] = value
        elem.attrib = new_attrib
