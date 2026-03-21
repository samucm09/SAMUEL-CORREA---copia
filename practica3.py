# TKINTER

#Tkinter es una libreria que permite crear interfaces en python
#graficas
#ventanas
#botones
#cuadros de texto
#mensajes emerjentes

#importar la libreria

import tkinter as tk

#ventanas emergentes listas para usar
from tkinter import messagebox
from tkinter import simpledialog

#crear ventana principal

#Tk() crear la aplicacion grafica
#es el contenedor principal donde vive todo

# si no se crea;no va a existir interfaz

ventana = tk.Tk()
"""
#asignar el titulo de la ventana
ventana.title("Mi primera app de tkinter")

#definir el tamaño de la ventana
ventana.geometry("400x300")

#elementos visuales - WIDGETS

#todo lo que aparece en la pantalla
#ejemplo: textos,botones,cajas de texto

#---LABEL (texto en pantalla)

#label muestra texto dentro de la ventana

texto= tk.Label(ventana, text="Hola,esto es tkinter", font=("Arial",14))


texto.pack(pady=10)#pon texto dentro de la ventana
#pady=10 - centrar el texto

#  EVENTOS 

#tkinter funciona con EVENTOS

def saludar():
    #mensaje emergente
    messagebox.showinfo("saludo","Hola,pepito")


#BOTON
#command= indicar que funcion va a ejecutar
#cuando el ususario haga clic
boton_saludar= tk.Button(ventana, text="saludar",command=saludar)
boton_saludar.pack(pady=10)
#mainloop()   mantiene el programa abierto
ventana.mainloop()"""

#pedir datos al ususario
def pedir_nombre():
    #askstring--muestra una ventana para escribir texto
    nombre= simpledialog.askstring("nombre", "¿como te llamas?")
    #validamos que el ususario no cancele
    if nombre:
        messagebox.showinfo("resultado", f"Hola {nombre}")
    else:
        messagebox.showinfo("error", "no escribiste nada")
    
boton_nombre= tk.Button(ventana, text="ingrese su nombre",command=pedir_nombre)
boton_nombre.pack(pady=10)

ventana.mainloop()