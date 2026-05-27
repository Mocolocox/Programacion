

'''
Actividad 1
nombre = input("Ingrese su nombre: ")
años = int(input("Ingrese los años de servicio: "))
if (5 >= años):
    print (f"{nombre}  tiene un bono de $5.000")
elif (5 < años < 20):
    print (f"{nombre}  tiene un bono de $10.000")
elif (20 < años):
    print (f"{nombre}  tiene un bono de $15.000")
'''

'''
# Actividad 2
producto = "chocolate"
precio = 325
cantidad = int(input('Seleccione la cantidad de chocolates: '))
precio_final = precio * cantidad
descuento = int (precio_final * 0.10)
if 5 <= cantidad:
    print ('la cantidad a pagar es: ' , int ( precio_final -descuento))
elif 10 <= cantidad:
    descuento_2 = int (precio_final * 0.17)
    print ('la cantidad a pagar es: ' , int ( precio_final -descuento_2))
elif 20 <= cantidad:
    descuento_3 = int (precio_final * 0.30)
    print ('la cantidad a pagar es: ' , int ( precio_final -descuento_3))
else:
    print('no esta en el rango de desvuento')
'''

'''Actividad 3
letra = input("Ingresa una letra: ") # El error estaba en 'letra = int(input("Ingresa una letra: "))' se tiene que sacar el int porque no se puede convertir una letra a un numero entero

if letra in ['a', 'e', 'i', 'o', 'u']:
    print("La letra es una vocal.")
else:
    print("La letra es una consonante.")
'''

'''Actividad 4

dia = int(input ("ingrese un numero del 1 al 7: ")) # Se tiene que especificar primero que se va a ingresar (numero[str] o letra[int]) y luego se tiene que poner el Input

if dia == 1:
    print('Lunes')
elif dia == 2: 
    print ("Martes")
elif dia == 3:
    print ("Miercoles")
elif dia == 4: 
    print ("Jueves ")
elif dia == 5:
    print ("Viernes")
elif dia == 6: 
    print ("Sabado")
elif dia == 7: 
    print ("Domingo")
else: 
    print  ("")
'''

precio_producto = int(input("¿Cual es el precio del producto ?: "))
cantidad = int(input("Ingrese la catidad que desea comprar: "))
resultado = precio_producto * cantidad 
descuento_1 = 0.10
descuento_2 = 0.05
descuento_3 = 0.03
descuento_obtenido1 = descuento_1 * resultado
descuento_obtenido2 = descuento_2 * resultado
descuento_obtenido3 = descuento_3 * resultado
if 4 >= cantidad:
    print (f"El total a pagar es de {resultado}")
elif 5 >= cantidad:
    print (f"El total a pagar es de: {resultado - descuento_obtenido1 }")
elif 9 <= cantidad: 
    print (f"El total a pagar es de: {(resultado - (descuento_obtenido3 + descuento_obtenido1) )}")
elif 19 <= cantidad: 
    print(f"El total a pagar es de: {(resultado - (descuento_obtenido1 + descuento_obtenido2 + descuento_obtenido3))}")
