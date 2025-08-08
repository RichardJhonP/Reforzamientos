"""
2. Crea una variable tipo int. Luego, multiplica por 10 y restarle el valor de 10. Debes
hacer todo esto en dos pasos. Finalmente convertirlo a float y mostrar el resultado
por pantalla y el tipo de variable también.
"""

# creacion de variable int
var_1 = 5

# paso 1
multiplicacion_1 = var_1 * 10

# paso 2
resta_1 = multiplicacion_1 - 10

# finalmente convertirlo a float
var_2 = float(resta_1)


print("La variable 2 es de tipo: {}".format(type(var_2)))
