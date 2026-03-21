# #lista
# frutas=["Manzana","banano","Pera"] 

# """#imprimir un valor de la lista
# print=(frutas[1])

# #agregar elementos a la lista
# frutas.append("uva")

# #imprimir/mostrar todos los valores de la lista
# for i in frutas:
#   print(f"Necesito comprar {i}")

# #imprimir longitud de la lista
# print(f"len(frutas)")"""

# #realizar for para agregar 4 elementos a la lista
# elementos=int(input("digite cuantos elementos va a agregar: "))

# for i in range(elementos):
#   producto=input("digite el nombre del producto a agregar a las frutas: ")
#   frutas.append(producto)

# for i in frutas:
#   print(f"necesito comprar {i}")

# print(f"tengo {len(frutas)} frutas en mi lista")



# #lista de compras
# print("====== Lista De Compras ======")
# Compras=[]

# #menú
# while True:
#     print("1. Agregar producto")
#     print("2. Ver lista")
#     print("3. Ver cantidad de productos")
#     print("4. Salir")
    
    
#     Opcion=input("Elige una opción: ")

#     if Opcion == "1":
#         producto=input("digite el producto a agregar: ")
#         Compras.append(producto)
#     elif Opcion == "2":
#         for i in Compras:
#             print(f"necesito comprar {i}")
#     elif Opcion == "3":
#         print(f"tienes {len(Compras)} productos en la lista")
#     elif Opcion == "4":
#         print("Saliendo...")
#         break


# #promedio de notas
# print("====== Promedio de notas ======")
# Nota_Total=[]

# for i in range(3):
#     Notas=float(input("ingrese su nota de 0 a 5: "))


# Promedio=sum(Notas) / len(Notas)
# if Promedio<=3:
#     print("Mal")
# elif Promedio<4:
#     print("Bien")
# elif Promedio<=5:
#     print("Excelente")
# else:
#     print("Error")


"""
#FUNCIONES
def saludar():
    print("hola,¿como estás?")
saludar()

def Sumar_Numeros(a,b):
    Resultado=a+b
    return Resultado

Resultado2=Sumar_Numeros(4,8)

print("La suma es: ", Resultado2)"""



#calculadora de funciones
def mostrar_menu_calculadora():
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. dividir")
    print("5. Salir")

def sumar(a,b):
    return a+b

def restar(a,b):
    return a-b

def multiplicar(a,b):
    return a*b

def dividir(a,b):
    if a<b and b!=0:
        return a/b
    else:
        return "ERROR"
    
while True:
    mostrar_menu_calculadora()
    opcion=input("Elige una opcion (1-5): ")

    if opcion =="5":
        print("chao...")
        break
    elif opcion in ["1","2","3","4"]:
        num1=float(input("primer numero: "))
        num2=float(input("segundo numero: "))
        if opcion== "1":
            resultado=sumar(num1,num2)
            print("Resultado de la suma es:", resultado)
        elif opcion== "2":
            resultado=restar(num1,num2)
            print("Resultado de la resta es:", resultado)
        elif opcion== "3":
            resultado=multiplicar(num1,num2)
            print("Resultado de la multiplicacion es:", resultado)
        elif opcion== "4":
            resultado=dividir(num1,num2)
            print("Resultado de la division es:", resultado)
        else:
            print("ERROR")