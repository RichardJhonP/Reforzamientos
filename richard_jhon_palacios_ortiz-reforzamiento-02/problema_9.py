"""
9. Elevar una base al exponente de 6 (que estará dentro una variable), este número el
cual su valor estará asignado a una variable y luego restar este mismo valor multiplicado
por dos (usar pow o **). Mostrar el resultado final en pantalla.
"""

# creacion de variables
base_1 = 2
exp_6 = 6
potencia_1 = pow(base_1,exp_6)

# luego restar este mismo valor multiplicado por dos
resta_1 = potencia_1 - exp_6 * 2
print("El resultado final es: {}".format(resta_1))
