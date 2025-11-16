from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')


#Funcion para calcular el promedio y el porcentaje de asistencia
def Calcular_promedio(nota1, nota2, nota3):
    return (nota1 +nota2 + nota3) / 3

def Calcular_asistencia(asistencia):
    if asistencia >= 75:
        return 'APROBADO'
    else:
        return 'REPROBADO'


@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
   promedio = None
   estado = None
   if request.method == 'POST':
       nota1 = int(request.form['nota1'])
       nota2 = int(request.form['nota2'])
       nota3 = int(request.form['nota3'])
       asistencia = int(request.form['asistencia'])

       promedio = Calcular_promedio(nota1, nota2, nota3)
       estado = Calcular_asistencia(asistencia)

   return render_template('ejercicio1.html', promedio=promedio, estado=estado)



#Funcion que calcula el largo del total de letras de los nombres
def Nombre_mas_largo(nombre1, nombre2, nombre3):
    if len(nombre1) > len(nombre2)  and len(nombre1) > len(nombre3):
        return nombre1
    elif len(nombre2) > len(nombre1) and len(nombre2) > len(nombre3):
        return nombre2
    elif len(nombre3) > len(nombre1) and len(nombre3) > len(nombre2):
        return nombre3
    else:
        return 'EMPATE'



@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    nombre_largo = None
    numero_largo = None

    if request.method == 'POST':
        nombre1 = request.form['nombre1']
        nombre2 = request.form['nombre2']
        nombre3 = request.form['nombre3']

        nombre_largo = Nombre_mas_largo(nombre1, nombre2, nombre3)
        if nombre_largo != 'EMPATE':
            numero_largo = len(nombre_largo)
        else:
            numero_largo = None

    return render_template('ejercicio2.html', nombre_largo=nombre_largo, numero_largo=numero_largo)



if __name__ == '__main__':
    app.run()