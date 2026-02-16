from flask import Flask, jsonify, render_template, request
from hello import greet

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/greet")
def api_greet():
    name = request.args.get("name", "World")
    return jsonify({"message": greet(name)})


@app.route("/api/shout")
def api_shout():
    name = request.args.get("name", "World")
    return jsonify({"message": greet(name).upper()})


if __name__ == "__main__":
    app.run(debug=True, port=5050)
