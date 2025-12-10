"""
# Hola, mundo

Hacer un programa que pida el nombre y te salude por tu nombre

## Restricciones

Mantener entrada, salida y concatenación separados


## Retos

1. Escribir el programa sin usar variables
2. Escribir un programa que devuelva diferentes tipos de saludos a diferentes tipos de persona.
"""
def entrada():
    #entrada
    nombre = input("Cuál es tu nombre? ")
    return nombre
def concatenacion(nombre):
    #concatenacion
    saludo = "Hola " + nombre
    return  saludo
def salida(saludo):
    #salida
    print(saludo)


#Retos
"""

nombre = input("Ingrerse el nombre: ")
saludo = "Hola "+nombre
"""
#Escribir el programa sin usar variables

print ("Hola " +input("Ingrese el nombre: "))

#Escribir el programa que devuelva diferentes tipos de saludos a diferentes tipo de persona

listapersonas = ["Jose","Maria","Ruth"]
listasaludos = ["Hola ","Hello ","Ciao "]

for i in range(3):
    print(listasaludos[i]+ listapersonas[i])