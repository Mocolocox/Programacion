# papel piedra tijeras 

import random

aleatorio = random.randint(0,2) # 0== piedra  1== papel  2== tijeras
decision_usuario = input("Piedra, papel o tijeras?")

if aleatorio == 0:
   aleatorio = "piedra"
elif aleatorio == 1:
   aleatorio = "papel"
elif aleatorio == 2:
   aleatorio = "tijeras"
else:
   print("Aprendé a leer, animal de granja.")

if aleatorio == "piedra":
   print(aleatorio)
   if aleatorio == decision_usuario:
      print("Empate.")
   elif decision_usuario == "papel":
      print("Ganaste.")
   else:
      print("Perdiste jaja lol")
elif aleatorio == "papel":
   print(aleatorio)
   if aleatorio == decision_usuario:
      print("Empate.")
   elif decision_usuario == "tijeras":
      print("Ganaste.")
   else:
      print("Perdiste jaja lol")
else:
   print(aleatorio)
   if aleatorio == decision_usuario:
      print("Empate.")
   elif decision_usuario == "piedra":
      print("Ganaste.")
   else:
      print("Perdiste jaja lol")