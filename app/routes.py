"""HTTP routes."""

from flask import Flask, jsonify, request

from app import db

app = Flask(__name__)


@app.get("/products")
def products():
    name = request.args.get("name", "")
    return jsonify(db.find_product(name))
