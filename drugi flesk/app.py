from flask import Flask, render_template, request
import random

app = Flask(__name__)

@app.route("/")
def hello_world():
    return render_template("index.html")

@app.route("/ljubezn", methods = ["POST"])
def love_calc():
    print(request.form)
    i1= request.form["ime1"]
    i2= request.form["ime2"]
    procent=0
    if i1.strip().lower()=="patrik" or i2.strip().lower()=="patrik":
        procent = random.randint(90,100)
    else:
        procent = random.randint(0,100)

    if procent < 30:
        komentar = "Pozabi"
    elif procent < 70:
        komentar = "Morda"
    else:
        komentar = "Poroka!"

    if i1 == i2:
        procent = 100
        komentar = "Samoljubje: 100 %"

    if "x" in i1 or "x" in i2:
        star_procent = procent
        procent = min(procent * 2, 100)
        x_komentar = (f"{star_procent} % → {procent} %")
    else:
        x_komentar = ""


    if i1 == "učitelj" or i2 == "učitelj":
        procent = 404
        komentar = "Ljubezen ni najdena"

ime_para=ime1[:len(ime1)//2] + ime2[len(ime2)//2:]

    return render_template("index.html",ime1=i1,ime2= i2,p=procent,komentar=komentar,ime_para=ime_para) #nasvet=nasvet 

app.run(debug=True)