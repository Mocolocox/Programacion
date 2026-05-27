'''
Crear una lista de países y una lista de caracteristicas 
el usuario debe adivinar un país 
le mostraremos la caracteristica y debe adivinar un pais 
tendremos que darle 5 intentos a los usuarios 
y que le de un puntaje obtenido por país adivinado 
'''
import random as rm



pais = ["Argentina","Chile","Peru","Colombia"]
pista = ["OID MORTALES","Pasame la wea que esta al lao de la wea del coso weon","¡SE CAE EL CERRO!","Merca"]
intentos = 5

adivina = int(input("¿Queres ganar plata facil?"))
if 2: 
    print("Fin del programa")
elif 1:
    print("Bienvenido")
    while intentos > 0:
        print (pais [0])
