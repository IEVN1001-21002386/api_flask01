from flask_wtf import FlaskForm
from wtforms import EmailField, Form, RadioField, SelectMultipleField
from wtforms import StringField, IntegerField, FloatField, SubmitField, validators
from wtforms.validators import DataRequired
from wtforms import validators



class UserForm(Form):
    matricula=IntegerField('Matricula',[validators.DataRequired('El campo es requerido')])
    nombre=StringField('Nombre', [validators.DataRequired('El campo es requerido'),
                                  validators.Length(min=1, max=50)])
    apellido=StringField('Apellido', [validators.DataRequired('El campo es requerido'),
                                      validators.Length(min=1, max=50)])
    email=EmailField('Correo', [validators.Email(message='Ingrese un correo válido')]) 

   

class DistanciaForm(Form):
    x1 = FloatField('X1', [validators.DataRequired(message='El campo es requerido')])
    y1 = FloatField('Y1', [validators.DataRequired(message='El campo es requerido')])
    x2 = FloatField('X2', [validators.DataRequired(message='El campo es requerido')])
    y2 = FloatField('Y2', [validators.DataRequired(message='El campo es requerido')])


class ClienteForm(Form):  # Usa Form en lugar de FlaskForm
    nombre = StringField('Nombre', validators=[DataRequired()])
    direccion = StringField('Dirección', validators=[DataRequired()])
    telefono = StringField('Teléfono', validators=[DataRequired()])

class PizzaForm(Form):  # Usa Form en lugar de FlaskForm
    tamano = RadioField("Tamaño", choices=[
        ("chica", "Chica ($40)"),
        ("mediana", "Mediana ($80)"), 
        ("grande", "Grande ($120)")
    ], validators=[DataRequired()])
    num_pizzas = IntegerField("Cantidad", default=1)

