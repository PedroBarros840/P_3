# Vamos a desarrollar una calculadora simple utilizando las operaciones de python.
# Para ello, primero guardamos un historial de las operaciones realizadas.
import os
FICHERO = 'datos/historial.txt'

# Definimos las funciones básicas
def calcular(a, op, b):
    if op == '+':
        return a + b
    if op == '-':
        return a - b
    if op == '*':
        return a * b
    if op == '/' and b != 0:
        return a / b
    return None

# Y otra función para mostrar el historial
def mostrar_historial():
    if os.path.exists(FICHERO):
        print('historial de los cálculos realizados')
        with open(FICHERO) as f:
            print(f.read())
    else:
        print('Historial vacío')

# Función que añade una operación al historial
def guardar(linea):
    with open(FICHERO, 'a') as f:
        f.write(linea + '\n')

# Al arrancar la calculadora mostramos el histroial esto nos permite hacer una comprobación de que 
# se guarda la memoria y que la calculadora funciona correctamente.
mostrar_historial()

# Desarrollamos un bucle principal hasta que se escriba un input de salir.
while True:
    op = input('Operaciones disponibles (+ - * /), si quieres salir escribe "salir": ')
    if op == 'salir':
        break

    a = float(input('Primer número: '))
    b = float(input('Segundo número: '))
    resultado = calcular(a, op, b)

    if resultado is None:
        print('Operación no válida')
        continue

    linea = f'{a} {op} {b} = {resultado}'
    print(linea)
    guardar(linea)
