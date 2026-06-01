"""
Backend pre ESP32 LED ovládanie — VERZIA 3.
Endpointy:
  GET  /api/spinac          -> {"zapnuty": true/false}     (toto číta ESP32)
  POST /api/spinac/prepnut  -> {"zapnuty": true/false}     (toto volá frontend)
  GET  /                    -> frontend.html
"""

from flask import Flask, jsonify, send_from_directory

app = Flask(__name__)

stav_spinaca = False


@app.route("/api/spinac")
def spinac():
    return jsonify({"zapnuty": stav_spinaca})


@app.route("/api/spinac/prepnut", methods=["POST"])
def prepnut():
    global stav_spinaca
    stav_spinaca = not stav_spinaca
    return jsonify({"zapnuty": stav_spinaca})


@app.route("/")
def index():
    return send_from_directory(".", "frontend.html")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=True)
