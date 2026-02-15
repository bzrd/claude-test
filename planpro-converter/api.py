from flask import Flask, request, Response
from xml_loader import lade_planpro
from sql_transformer import flatten, to_sql


app = Flask(__name__)


@app.route("/convert", methods=["POST"])
def convert():
    """Empfaengt PlanPro-XML und gibt SQL-Inserts als Text zurueck."""
    xml_text = request.data.decode("utf-8")
    projekt = lade_planpro(xml_text)
    zeilen = flatten(projekt)
    sql_text = to_sql(zeilen)
    return Response(sql_text, mimetype="text/plain")
