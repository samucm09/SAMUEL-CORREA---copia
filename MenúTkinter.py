import tkinter as tk
from tkinter import simpledialog,messagebox


#crear la ventana
pantalla=tk.Tk()

#variable para controlar el menú
opcion=""

def verificar_numero():
    numero=int(simpledialog.askstring("Numero", "Ingrese un numero"))
    if numero> 0:
        messagebox.showinfo("Resultado", "El numero positivo")
    elif numero<0:
        messagebox.showinfo("Resultado", "El numero negativo")
    else:
        messagebox.showinfo("Resultado", "Error")
def tabla_multiplicar():
    numero=int(simpledialog.askstring("tabla", "¿tabla de que numero es?"))
    resultado=""
    for j in range (1,11):
        resultado += f"{numero}x{j} = {numero*j}\n"
    messagebox.showinfo("tabla", resultado)

def numero_secreto():
    secreto = 4
    while True:
        numero = int(simpledialog.askstring("juego", "Adivina el numero secreto"))
        
        if numero == secreto:
            messagebox.showinfo("Juego", "¡Correcto!")
            break
        else:
            messagebox.showinfo("Juego", "Incorrecto, intenta otra vez")


def menu():
    global opcion
    while opcion !="4":
        opcion=simpledialog.askstring(
            "MENU",
            "1. Verificar numero positivo o negativo\n" 
            "2. Tabla de multiplicar\n" \
            "3. Adivina el numero secreto\n" \
            "4. Salir"
        )
        
        if opcion == "1":
            verificar_numero()
        elif opcion == "2":
            tabla_multiplicar()
        elif opcion == "3":
            numero_secreto()
        elif opcion == "4":
            messagebox.showinfo("salir", "programa terminado")
        else:
            messagebox.showinfo("ERROR", "opcion no valida")

boton_menu= tk.Button(pantalla, text="elija una opcion",command=menu)
boton_menu.pack(pady=10)

pantalla.mainloop()