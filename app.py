import math
from flask import Flask,render_template, request
 
app = Flask(__name__)
 
@app.route('/')
def home():
    return "Hello, World!"
 
@app.route('/index')
def index():
    titulo="IEVN1001"
    listado=["Pyton","Flask","HTML","CSS","JavaScript"]
    return render_template('index.html', titulo=titulo, listado=listado)

@app.route('/aporb')
def apor():
    return render_template('aporb.html')

@app.route("/resultado",methods=['POST'])
def resultado():
    n1=request.form.get("a")
    n2=request.form.get("b")
    return "La multiplicacion de {} y {} es {}".format(n1,n2,int(n1)*int(n2))

@app.route('/distancia', methods=['GET','POST'])
def distancia():
    resultado = None
    if request.method == 'POST':
        x1 = float(request.form.get("x1"))
        x2 = float(request.form.get("x2"))
        y1 = float(request.form.get("y1"))
        y2 = float(request.form.get("y2"))
        resultado = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)
    return render_template('distancia.html', resultado=resultado)


@app.route("/figuras", methods=["GET", "POST"])
def figuras():
    area = None
    figura = request.form.get("figura")
    if request.method == "POST":
        if figura == "triangulo":
            base = request.form.get("base")
            altura = request.form.get("altura")
            if base and altura:
                area = (float(base) * float(altura)) / 2

        elif figura == "rectangulo":
            base = request.form.get("base")
            altura = request.form.get("altura")
            if base and altura:
                area = float(base) * float(altura)

        elif figura == "pentagono":
            perimetro = request.form.get("perimetro")
            apotema = request.form.get("apotema")
            if perimetro and apotema:
                area = (float(perimetro) * float(apotema)) / 2

        elif figura == "circulo":
            radio = request.form.get("radio")
            if radio:
                area = 3.1416 * (float(radio) ** 2)

    return render_template("figuras.html", figura=figura, area=area)

@app.route("/hola")
def func():
    return "<h1>Hola!</h1>"
 
@app.route("/user/<string:user>")
def user(user):
    return "<h1>Hello, {}!</h1>".format(user)
 
@app.route("/square/<int:num>")
def square(num):
    return "<h1>The square of {}.</h1>".format(num,num**2)
 
@app.route("/repeat/<string:text>/<int:times>")
def repeat(text, times):
    return "<h1>" + " ".join([text]*times) + "</h1>"
 
@app.route("/suma/<float:a>/<float:b>")
def suma(a, b):
    return "<h1>The sum of {} and {} is {}.</h1>".format(a,b, a + b)
 
@app.route("/prueba")
def func12():
    return ""
 
if __name__ == '__main__':
    app.run(debug=True)
 