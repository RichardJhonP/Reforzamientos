"""
10. Crear un programa que tome un número flotante en una variable con 6
decimales y se imprima de diferentes modos:
1 decimal
2 decimale
4 decimales
"""

# creacion de variable
var_1 = 100.587654
var_2 = True

if var_2:
    print("1 decimal: {}".format(f"{var_1:.1f}"))
    print("2 decimal: {}".format(f"{var_1:.2f}"))
    print("4 decimal: {}".format(f"{var_1:.4f}"))
    