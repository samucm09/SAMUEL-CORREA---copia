import tkinter as tk
from tkinter import simpledialog,messagebox
import json
import os

pantalla= tk.Tk()
#pantalla.withdraw()


citas_medicas=[]

Nombre_archivo="Datos_Usuarios.json"

def guardar_datos():
    
    try:
        with open(Nombre_archivo,"w") as archivo:
           
            json.dump(citas_medicas,archivo, indent=4)

    except Exception as e:
        messagebox.showerror("Error de archivo",f"No se pudo guardar los datos {e}")

def cargar_datos():
    
    if os.path.exists(Nombre_archivo):
        try:
            with open(Nombre_archivo,"r") as archivo:
                datos_cargados=json.load(archivo)
            
                datos_validos=[]
                for cita in datos_cargados:
                    if "Nombre" in cita and "Hora" in cita and "Atendido" in cita:
                        datos_validos.append(cita)

                return datos_validos
            
        except Exception as i:
            messagebox.showerror("Error de archivo",f"Error al cargar datos. Se creara una lista nueva.\nDetalles:{i}")
           
            return[]
    else:
        messagebox.showinfo("Bienvenido", "No se encontro archivo de citas.Inicias con lista vacia.")
        return []




citas_medicas=cargar_datos()







def validar_hora(hora):
    
    if len(hora) == 1:
        return False
    
    if hora[2] != ":":
        return False
    
    horas = hora[:2]
    minutos = hora[3:]
    
    if not (horas.isdigit() and minutos.isdigit()):
        return False
    
    horas = int(horas)
    minutos = int(minutos)
    
    if horas < 0 or horas > 23:
        return False
    
    if minutos < 0 or minutos > 59:
        return False
    
    return True


def hora_duplicada(hora):
    for cita in citas_medicas:
        if "Hora" in cita and cita["Hora"] == hora:
            return True
    return False




def registrar_cita():
    nombre_paciente=simpledialog.askstring("Registro","Nombre del paciente: ")
    if not nombre_paciente:
        return

    hora=simpledialog.askstring("Registro", "Hora en que necesita la cita: ")

    if not hora:
        return

    if not validar_hora(hora):
        messagebox.showerror("ERROR", "Formato de hora inválido. Use HH:MM")
        return

    if hora_duplicada(hora):
        messagebox.showerror("ERROR","Ya hay una cita en este horario")
        return

    cita={"Nombre":nombre_paciente,
        "Hora":hora,
        "Atendido":False
        }

    citas_medicas.append(cita)
    guardar_datos()
    messagebox.showinfo("CITA","Cita registrada exitosamente")


def ver_citas():
    if not citas_medicas:
        messagebox.showinfo("CITAS MEDICAS", "No hay citas medicas")
        return

    lista=""

    citas_ordenadas=sorted(citas_medicas, key=lambda x: x["Hora"])

    for i, cita in enumerate(citas_ordenadas, start=1):
        estado= "Atendido" if cita["Atendido"] else "Pendiente"
        lista += f"{i}.{cita['Nombre']} - {cita['Hora']} - {estado}\n"

    messagebox.showinfo("Lista de citas", lista)

def marcar_atendido():
    hora=simpledialog.askstring("Atender","Hora de la cita: ")
    if not hora:
        return
    
    for cita in citas_medicas:
        if cita["Hora"] == hora:
            cita["Atendido"]= True
            messagebox.showinfo("Actualizar","Cita marcada como atendida")
            guardar_datos()
            return
    messagebox.showerror("ERROR","Cita no encontrada")

def cancelar_cita():
    hora=simpledialog.askstring("Cancelar","Hora de la cita: ")
    if not hora:
        return
    
    for cita in citas_medicas:
        if cita["Hora"]== hora:
            messagebox.showinfo("Cancelar", "Cita cancelada correctamente")
            citas_medicas.remove(cita)
            guardar_datos()
            return

    messagebox.showerror("Error", "Cita no encontrada")


def contar_pendientes():
    pendientes = 0

    for cita in citas_medicas:
        if not cita["Atendido"]:
            pendientes += 1

    messagebox.showinfo("Pendientes", f"Citas pendientes: {pendientes}")


def buscar_cita():
    nombre_buscar = simpledialog.askstring("Buscar", "Nombre del paciente: ")
    if not nombre_buscar:
        return

    encontrados = ""

    for cita in citas_medicas:
        if cita["Nombre"].lower() == nombre_buscar.lower():
            estado = "Atendido" if cita["Atendido"] else "Pendiente"
            encontrados += f"{cita['Hora']} - {estado}\n"

    if encontrados:
        messagebox.showinfo("Resultado", encontrados)
    else:
        messagebox.showerror("Error", "No se encontraron citas para ese paciente")



def menu():
    opcion = ""

    while opcion != "7":
        opcion = simpledialog.askstring(
            "MENU",
            "1. Registrar cita\n"
            "2. Ver citas\n"
            "3. Marcar como atendido\n"
            "4. Cancelar cita\n"
            "5. Contar citas pendientes\n"
            "6. Buscar cita por paciente\n"
            "7. Salir"
        )

        if opcion == "1":
            registrar_cita()
        elif opcion == "2":
            ver_citas()
        elif opcion == "3":
            marcar_atendido()
        elif opcion == "4":
            cancelar_cita()
        elif opcion == "5":
            contar_pendientes()
        elif opcion == "6":
            buscar_cita()
        elif opcion == "7":
            guardar_datos()
            messagebox.showinfo("Salir", "Programa terminado")
        else:
            messagebox.showerror("Error", "Opción no válida")


boton_menu = tk.Button(pantalla, text="Elegir una opción", command=menu)
boton_menu.pack(pady=10)

pantalla.mainloop()



