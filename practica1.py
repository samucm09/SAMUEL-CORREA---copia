"""Nombre="Samuel Correa"

Edad=input("Digite su edad ")

print(f"Hola {Nombre},su edad es {Edad}")

Numero_Favorito=int(input("Digite su numero favorito "))
print(f"su numero favorito es {Numero_Favorito}")

Resultado=Numero_Favorito * 2
print(f"su resultado es {Resultado}")

Numero1=int(input("digite el primer numero: "))
Numero2=int(input("digite el segundo numero: "))
Resultado_Suma=Numero1 + Numero2
print(f"la suma de sus numeros es {Resultado_Suma}")
Resultado_Resta=Numero1 - Numero2
print(f"la resta de sus numeros es {Resultado_Resta}")
Resultado_Multiplicacion=Numero1 * Numero2
print(f"la multiplicacion de sus numeros es {Resultado_Multiplicacion}")
Resultado_Division=Numero1 / Numero2
print(f"la division de sus numeros es {Resultado_Division}")

Nota=int(input("digite su nota "))
if Nota>=95:
    print("excelente")
elif Nota>=90:
    print("bien")
else:
    print("mal")

Dia_De_La_Semana=int(input("digite un numero del 1 al 7: "))
if Dia_De_La_Semana==1:
   print("lunes")

elif Dia_De_La_Semana==2:
   print("martes")

elif Dia_De_La_Semana==3:
   print("miercoles")

elif Dia_De_La_Semana==4:
   print("jueves")

elif Dia_De_La_Semana==5:
   print("viernes")

elif Dia_De_La_Semana==6:
   print("sabado")

elif Dia_De_La_Semana==7:
   print("domingo")

else:
   print("debes colocar un numero del 1 al 7")


Contador=1
while Contador<=5:
   print(f"numero{Contador}")
   Contador+=1


Contador=2
while Contador<=10:
   Resultado= 2 * Contador
   print(f"2 * {Contador} = ", {Resultado})
   Contador+=1


Numero_Secreto=5
Intentos=3


while Intentos>0:
    Resultado=int(input("Adivina el numero secreto del 1 al 10,tienes 3 intentos :"))
   
    if Resultado==Numero_Secreto:
        print("!Correcto,ganaste¡")
    else:
        Intentos-= 1
        print(f"Incorrecto,te quedan {Intentos}")
    if Intentos==0:
        print(f"perdiste,el numero correcto era {Numero_Secreto}")




Contrasena="samuel"
Intentos=3


while Intentos>0:
    Resultado=input("Introduce la contraseña :")
   
    if Resultado==Contrasena:
        print("!Correcto¡")
        break
    else:
        Intentos-= 1
        print(f"Incorrecto,te quedan {Intentos}")
    if Intentos==0:
        print(f"INTENTA LUEGO")

for i in range(3,15,4):
    print(i)


Num_Inicio=int(input("digite su primer numero: "))
Num_Fin=int(input("digite su numero final: "))
Num_Pasos=int(input("digite un numero más: "))

for i in range(Num_Inicio,Num_Fin,Num_Pasos):
    print(i)"""


"""
Tab_Multiplicar=int(input("ingrese la tabla de multiplicar que desea ver: "))

for i in range(1,21):
   Resultado= Tab_Multiplicar * i

   if Resultado  % 3 == 0:
     print(f"Fizz")
   elif Resultado % 5 == 0:
     print(F"Buzz")
   elif Resultado % 3 and 5 == 0:
     print(f"fizzbuzz")
   else:
     print(f"{Tab_Multiplicar} * {i}= {Resultado}")"""