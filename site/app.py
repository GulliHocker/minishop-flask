from flask import Flask, render_template

app = Flask(__name__)

products = [
    {"name": "USB-C-Kabel", "price": "9,99 €"},
    {"name": "Bluetooth-Maus", "price": "19,99 €"},
    {"name": "USB-C-Hub", "price": "29,99 €"},
    {"name": "Kopfhörer", "price": "39,99 €"},
]

@app.route("/")
def home():
    return render_template("index.html", products=products)

@app.route("/health")
def health():
    return {"status": "ok"}
