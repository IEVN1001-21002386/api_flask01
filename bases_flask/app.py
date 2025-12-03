from datetime import  datetime
import math
from flask_wtf import FlaskForm
from flask import Flask,render_template, request
from flask import make_response, jsonify
from bases_flask.forms import DistanciaForm
import bases_flask.forms as forms
import json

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

@app.route('/distancia', methods=['GET', 'POST'])
def distancia():
    form = DistanciaForm(request.form)
    resultado = None
    if request.method == 'POST' and form.validate():
        x1 = form.x1.data
        y1 = form.y1.data
        x2 = form.x2.data
        y2 = form.y2.data
        resultado = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)
    return render_template('distancia.html', form=form, resultado=resultado)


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

@app.route("/alumnos", methods=["GET", "POST"])
def alumnos():
    mat=0
    nom=''
    apell=''
    email=''
    estudiantes=[]
    datos={}

    cliente_clas=forms.UserForm(request.form)
    if request.method=='POST' and cliente_clas.validate():
        if request.form.get("btnElimina")=='eliminar':
            response = make_response(render_template('Alumnos.html',))
            response.delete_cookie('usuario')
    
        mat=cliente_clas.matricula.data
        nom=cliente_clas.nombre.data
        apell=cliente_clas.apellido.data
        email=cliente_clas.email.data

        datos={'matricula':mat,'nombre':nom.rstrip(),
               'apellido':apell.rstrip(), 'email':email.rstrip()}
        
        data_str = request.cookies.get("usuario")
        if not data_str:
            return "No hay cookies guardada", 404

        estudiantes = json.loads(data_str)

        estudiantes.append(datos)

    response=make_response(render_template('Alumnos.html',
                                           form=cliente_clas, mat=mat, nom=nom, apell=apell, email=email))
    

    if request.method!='GET':
        response.set_cookie('usuario', json.dumps(estudiantes))

    return response

@app.route("/get_cookie")
def get_cookie():

    data_str=request.cookies.get("usuario")
    if not data_str:
        return "No hay cookie guardada", 404
    estudiantes = json.loads(data_str)

    return jsonify(estudiantes)


@app.route("/pizzeria", methods=["GET", "POST"])
def pizzeria():
    pedidos = json.loads(request.cookies.get("pedidos", "[]"))
    ventas = json.loads(request.cookies.get("ventas", "[]"))
    cliente = json.loads(request.cookies.get("cliente", '{"n":"","d":"","t":""}'))
    
    if request.method == 'POST':
        action = request.form.get("action")
        
        cliente = {
            "n": request.form.get("nombre", cliente["n"]),
            "d": request.form.get("direccion", cliente["d"]), 
            "t": request.form.get("telefono", cliente["t"])
        }
        
        if action == 'agregar':
            tamano = request.form.get("tamano")
            if tamano:
                precios = {"chica": 40, "mediana": 80, "grande": 120}
                ingredientes = request.form.getlist("ingredientes")
                num = int(request.form.get("num_pizzas", 1))
                subtotal = (precios[tamano] + len(ingredientes) * 10) * num
                pedidos.append({"tamano": tamano, "ing": ingredientes, "num": num, "sub": subtotal})
            
        elif action == 'quitar' and pedidos:
            pedidos.pop()
            
        elif action == 'terminar' and pedidos:
            total_venta = sum(p['sub'] for p in pedidos)
            ventas.append({
                "nombre": cliente["n"] or "Sin nombre",
                "direccion": cliente["d"] or "Sin dirección", 
                "telefono": cliente["t"] or "Sin teléfono",
                "fecha": datetime.now().strftime("%d/%m/%Y %H:%M"),
                "total": total_venta
            })
            pedidos = []
            cliente = {"n": "", "d": "", "t": ""}
    
    
    total_pedido = sum(p['sub'] for p in pedidos)
    total_dia = sum(v['total'] for v in ventas)  
    
    resp = make_response(render_template('pizzeria.html', 
                                       pedidos=pedidos, 
                                       ventas=ventas, 
                                       total=total_pedido,
                                       total_dia=total_dia, 
                                       cliente=cliente))
    resp.set_cookie('pedidos', json.dumps(pedidos))
    resp.set_cookie('ventas', json.dumps(ventas))
    resp.set_cookie('cliente', json.dumps(cliente))
    
    return resp
    
@app.route("/ver_ventas")
def ver_ventas():
    data = request.cookies.get("ventas_cookie")
    if not data:
        return "No hay ventas registradas."
    ventas = json.loads(data)
    return render_template("ventas.html", ventas=ventas)


 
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
 