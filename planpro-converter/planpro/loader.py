import xml.etree.ElementTree as ET
from planpro.models import PlanProModell, Signal, SignalRahmen, Signalbegriff


# ============================================================
# XML-PFADE
#
# Alle XPath-Ausdruecke, gruppiert nach Objekttyp.
# Bei neuer PlanPro-Version oder anderer XML-Struktur
# nur diese Pfade anpassen.
#
# Namespaces werden beim Laden automatisch entfernt.
# ============================================================

# --- Projekt ---
PFAD_PROJEKT_ID = ".//Planung_Gruppe/Fuehrende_Oertlichkeit/Wert"

# --- Signal ---
PFAD_SIGNALE = ".//Container/Signal"
PFAD_SIGNAL_ID = "Identitaet/Wert"
PFAD_SIGNAL_BEZEICHNUNG = "Bezeichnung/Bezeichnung_Tabelle/Wert"

# --- Signal_Rahmen ---
PFAD_SIGNAL_RAHMEN = ".//Container/Signal_Rahmen"
PFAD_RAHMEN_ID = "Identitaet/Wert"
PFAD_RAHMEN_ID_SIGNAL = "ID_Signal/Wert"
PFAD_RAHMEN_ID_SIGNALBEGRIFFE = "ID_Signalbegriff/Wert"

# --- Signal_Signalbegriff ---
PFAD_SIGNALBEGRIFFE = ".//Container/Signal_Signalbegriff"
PFAD_SIGNALBEGRIFF_ID = "Identitaet/Wert"
PFAD_SIGNALBEGRIFF_KONZEPT = "Signalbegriff_ID/Symbol/Wert"


# ============================================================
# Laden
# ============================================================

def lade_planpro(xml_text):
    """Laedt PlanPro-XML und gibt ein PlanProModell zurueck."""
    root = ET.fromstring(xml_text)
    _strip_namespaces(root)

    return PlanProModell(
        projekt_id=_finde_text(root, PFAD_PROJEKT_ID, "unbekannt"),
        signale=_lade_signale(root),
        signal_rahmen=_lade_signal_rahmen(root),
        signalbegriffe=_lade_signalbegriffe(root),
    )


def _lade_signale(root):
    ergebnis = {}
    for elem in root.findall(PFAD_SIGNALE):
        obj = Signal(
            identitaet=_finde_text(elem, PFAD_SIGNAL_ID),
            bezeichnung=_finde_text(elem, PFAD_SIGNAL_BEZEICHNUNG),
        )
        ergebnis[obj.identitaet] = obj
    return ergebnis


def _lade_signal_rahmen(root):
    ergebnis = {}
    for elem in root.findall(PFAD_SIGNAL_RAHMEN):
        obj = SignalRahmen(
            identitaet=_finde_text(elem, PFAD_RAHMEN_ID),
            id_signal=_finde_text(elem, PFAD_RAHMEN_ID_SIGNAL),
            id_signalbegriffe=_finde_alle_texte(elem, PFAD_RAHMEN_ID_SIGNALBEGRIFFE),
        )
        ergebnis[obj.identitaet] = obj
    return ergebnis


def _lade_signalbegriffe(root):
    ergebnis = {}
    for elem in root.findall(PFAD_SIGNALBEGRIFFE):
        obj = Signalbegriff(
            identitaet=_finde_text(elem, PFAD_SIGNALBEGRIFF_ID),
            konzept=_finde_text(elem, PFAD_SIGNALBEGRIFF_KONZEPT),
        )
        ergebnis[obj.identitaet] = obj
    return ergebnis


# ============================================================
# Hilfsfunktionen
# ============================================================

def _finde_text(elem, pfad, default=""):
    """Findet den Text eines einzelnen Elements."""
    found = elem.find(pfad)
    if found is not None and found.text:
        return found.text.strip()
    return default


def _finde_alle_texte(elem, pfad):
    """Findet die Texte aller Elemente die auf den Pfad passen."""
    ergebnis = []
    for found in elem.findall(pfad):
        if found.text:
            ergebnis.append(found.text.strip())
    return ergebnis


def _strip_namespaces(root):
    """Entfernt alle XML-Namespaces fuer einfachere XPath-Abfragen."""
    for elem in root.iter():
        if "}" in elem.tag:
            elem.tag = elem.tag.split("}", 1)[1]
        new_attrib = {}
        for key, value in elem.attrib.items():
            if "}" in key:
                key = key.split("}", 1)[1]
            new_attrib[key] = value
        elem.attrib = new_attrib
