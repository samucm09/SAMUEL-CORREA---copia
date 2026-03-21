#lista
#almacena varios valores
usuario=["Ana",25,"Medellin"]


#          Diccionario
#guardar informacion en par
#el par es:  clave --> valor
persona={"nombre":"Ana","Edad":25,"ciudad":"Medellin"}

#print(persona["nombre"])

#_______________________________________________________________________

import tkinter as tk
from tkinter import simpledialog,messagebox
import json
import os
#--------CONFIGURACION INICIAL----------
pantalla=tk.Tk()

#ocultar ventana principal
#solo usaremos cuadro de ventana emerjente
#pantalla.withdraw()




Nombre_archivo="Datos_Usuarios.json"
def guardar_datos():
    #Llamar a esta funcion despues de registrar o eliminar un user
    try:
        #las lineas de codigo que van aqui podrian fallar,
        #la idea es controlar errores

        #with= crea un contexto: abre un archivo y lo cierra de forma automatica
        #open() Es la funcion que abre archivos
        #variable Nombre_Archivo=nombre del archivo
        #"W"= write (escritura):
        #   si el archivo no existe lo crea
        #   si el archivo ya existe lo SOBREESCRIBE
        with open(Nombre_archivo,"w") as archivo:
            #json.dump()   Escribe los datos en formato json dentro del archivo
            #usuarios -> lista que queremos guardar
            #archivo -> donde sera guardado
            #indent=4 -> sangria/cuatro espacios
            json.dump(usuarios,archivo, indent=4)
    #except -> atrapa cualquier error que ocurra dentro del try
    #Exception -> es el tipo general del error(cualquier error)
    #e -> es la variable que va a guardar el error
    except Exception as e:
        messagebox.showerror("Error de archivo",f"No se pudo guardar los datos {e}")

def cargar_datos():
    #cargar la lista de usuarios desde el archivo json al iniciar el programa
    #si el archivo no existe o esta dañado va a traer una lista vacia

    #Devuelve true  -> del archivo existente
    #         false -> si no existe
    if os.path.exists(Nombre_archivo):
        try:
            #"r" -> Read
            #       abrir el archivo para LEER,no modificar
            #       si el archivo no existe; saldria error
            with open(Nombre_archivo,"r") as archivo:
                #lee el contenido del archivo y lo convirte de json a una estructura que python pueda leer
                datos_cargados=json.load(archivo)
                messagebox.showwarning("carga exitosa",F"se cargaron{len(datos_cargados)} usuarios del archivo")
                #devuelve la lista para que se guarden los usuarios en user
                return datos_cargados
        except Exception as i:
            messagebox.showerror("Error de archivo",f"Error al cargar datos. Se creara una lista nueva.\nDetalles:{i}")
            #devolvemos una lista vacia
            #plan de emergencia
            return[]
    else:
        messagebox.showinfo("Bienvenido", "No se encontro archivo de datos.Inicias con lista vacia.")
        return []



#aqui se guardaran los usuarios
usuarios=cargar_datos()

def registrar_usuario():
    #pedir nombre al usuario
    nombre= simpledialog.askstring("Registro","Nombre de usuario: ")
     
    #si el usuario cancela o no escribe nada -->salir de la funcion
    if not nombre:
        return
    
    edad=simpledialog.askstring("registro", "edad: ")

    if not edad:
        return
    #crear diccionario
    usuario={"Nombre":nombre, "edad":edad}

    #guardar usuario en la lista
    usuarios.append(usuario)
    guardar_datos()
    #mostrar mensaje de registro con exito
    messagebox.showinfo("Registro","usuario registrado correctamente")

def mostrar_usuarios():
    #si la lista esta vacia o el diccionario 
    if not usuarios:
        messagebox.showinfo("Usuarios","no hay usuarios registrados")
        return
    lista=""

    #usamos enumerate para contar los usarios que hay en la lista
    #y con start nos aseguramos que inice en 1
    for i, usuario in enumerate(usuarios, start=1):
        #texto que va a mostar a cada usuario
        lista += f"{i}.{usuario['Nombre']} - {usuario['edad']}\n"

    messagebox.showinfo("Lista de usuarios", lista)

def buscar_usuario():
    #pedir el nombre  buscar
    nombre_buscar=simpledialog.askstring("buscar", "Nombre a buscar: ")

    for j in usuarios:

        #Lower() permite comparar sin importar mayusculas/minusculas
        if j["Nombre"].lower()==nombre_buscar.lower():
            #si lo encuentra mostramos sus datos
            messagebox.showinfo("Encontrado", f"Nombre: {j['Nombre']},\nEdad:{j["edad"]}")
            return
        #si termina el aciclo y no lo encontró:
    messagebox.showinfo("Error", "Usuario no encontrado")


def eliminar_usuario():
    #pedir nombre del user a eliminar
    nombre_eliminar=simpledialog.askstring("Eliminar", "Nombre a eliminar: ")
    for usuario in usuarios:
        #si coincide el nombre
        if usuario["Nombre"].lower()== nombre_eliminar.lower():
            #eliminar user de la lista
            usuarios.remove(usuario)
            guardar_datos()
            messagebox.showinfo("Eliminar", "Usuario eliminado")
            return
        #si no encontro el usuario
        messagebox.showerror("Error","usuario no encontrado")

#realizar menu,
# 1=registrar usuario
# 2=mostrar
# 3=buscar
# 4=eliminar
# 5=salir

def menu():
    opcion=""
    while opcion !="5":
        opcion=simpledialog.askstring(
            "MENU",
            "1. Registrar usuario\n" 
            "2. Mostrar usuario\n"
            "3. Buscar usuario\n"
            "4. Eliminar usuario\n"
            "5. Salir"
        )
        
        if opcion == "1":
            registrar_usuario()
        elif opcion == "2":
            mostrar_usuarios()
        elif opcion == "3":
            buscar_usuario()
        elif opcion == "4":
            eliminar_usuario()
        elif opcion == "5":
            messagebox.showinfo("salir", "programa terminado")
        else:
            messagebox.showinfo("ERROR", "opcion no valida")

boton_menu= tk.Button(pantalla, text="elija una opcion",command=menu)
boton_menu.pack(pady=10)

pantalla.mainloop()





#PERSISTENCIA DE DATOS CON ARCHIVOS

#como guardar y cargar la lista de usuarios

#ARCHIVOS JSON
#es un formato para guardar informacion de forma organizada
