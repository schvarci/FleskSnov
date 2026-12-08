from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def hello_world():
    return render_template("index.html")

@app.route("/calc", methods = ["GET", "POST"])
def calc():
    if request.method == "GET":
        return render_template("index.html")
    elif request.method== "POST":
        print(request.form)
        i1= float(request.form["ure"])
        i2= float(request.form["urna_postavka"])
        izplacilo=i1*i2
        return render_template("index.html",ure=i1,urna_postavka= i2,i=izplacilo) 
        racuni=[]
app.run(debug = True)