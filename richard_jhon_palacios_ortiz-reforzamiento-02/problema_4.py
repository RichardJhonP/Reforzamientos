"""
4. Hallar el volumen de una esfera, cada dato requerido para hallar el volumen debe
estar en una variable. Mostrar el volumen por pantalla indicándoselo al usuario.
Considera a π  = 3.14159
La fórmula para calcular el volumen de una esfera es: V = (4/3) . π . r ^3
Y finalmente deberá verse lo siguiente:
Radio de la esfera: 5.5
Volumen de la esfera: 696.91
"""

# creacion de variables
π  = 3.14159
r = 5.5

# La fórmula para calcular el volumen de una esfera
v = (4/3) * π * r ** 3

print("El volumen de la esfera es: {}".format(f"{v:.2f}"))
