from flask import Flask, request, Response
from planpro.loader import lade_planpro
from transform_signal import transform


app = Flask(__name__)


@app.route("/convert", methods=["POST"])
def convert():
    """Empfaengt PlanPro-XML und gibt SQL-Inserts als Text zurueck."""
    xml_text = request.data.decode("utf-8")
    modell = lade_planpro(xml_text)
    sql_text = transform(modell)
    return Response(sql_text, mimetype="text/plain")
