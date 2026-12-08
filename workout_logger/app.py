from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/dodaj")
def dodaj():
    return render_template("dodaj.html")

@app.route("/zgodovina")
def zgodovina():
    return render_template("zgodovina.html")


if __name__ == "__main__":
    app.run(debug=True)