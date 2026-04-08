from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    resultado = None
    if request.method == 'POST':
        nombre = request.form['nombre']
        edad = int(request.form['edad'])
        cantidad = int(request.form['cantidad'])
        
        total_sin_desc = cantidad * 9000
        
        descuento_porcentaje = 0
        if 18 <= edad <= 30:
            descuento_porcentaje = 0.15
        elif edad > 30:
            descuento_porcentaje = 0.25
            
        valor_descuento = total_sin_desc * descuento_porcentaje
        total_pagar = total_sin_desc - valor_descuento
        
        resultado = {
            'nombre': nombre,
            'total_sin_desc': total_sin_desc,
            'valor_descuento': valor_descuento,
            'total_pagar': total_pagar
        }
    return render_template('ejercicio1.html', resultado=resultado)

@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    mensaje = None
    if request.method == 'POST':
        usuario = request.form['usuario']
        password = request.form['password']
        
        if usuario == "juan" and password == "admin":
            mensaje = "Bienvenido administrador juan"
        elif usuario == "pepe" and password == "user":
            mensaje = "Bienvenido usuario pepe"
        else:
            mensaje = "Usuario o contraseña incorrectos"
            
    return render_template('ejercicio2.html', mensaje=mensaje)

if __name__ == '__main__':
    app.run(debug=True)