"""
7. De 3 números asignados mayores a 30 (entre positivos y negativos tú los propones) a
3 variables, se pide hallar la suma de los valores de los módulos con 3, 5, y 7
respectivamente, mostrar en pantalla el valor de la suma.
"""

# creacion de variables
var_1 = 47
var_2 = 112
var_3 = 155

modulo_1 = var_1 % 3
modulo_2 = var_2 % 5
modulo_3 = var_3 % 7

# se pide hallar la suma de los valores de los módulos
suma_1 = modulo_1 + modulo_2 + modulo_3
print("la suma de los valores de los módulos es: {}".format(suma_1))
