import tkinter as tk
from tkinter import messagebox,simpledialog

pantalla=tk.Tk()

pedidos=[]

def registrar_pedido():
    cliente= simpledialog.askstring("Registro de pedido", "Nombre de cliente: ")
    if not cliente:
        return
    
    plato= simpledialog.askstring("Registrar pedido", "Plato que desea: ")
    if not plato:
        return
    
    try:
        precio = simpledialog.askstring("Registrar pedido", "Precio del plato:")
        if not precio:
            return
        precio = float(precio)
        if precio <= 0:
            messagebox.showerror("ERROR", "El precio debe ser mayor a 0")
            return
    except ValueError:
        messagebox.showerror("ERROR", "Ingrese un número válido")
        return

    pedido={
        "Cliente":cliente,
        "Plato":plato,
        "Precio":precio,
        "Entregado":False
    }

    pedidos.append(pedido)

    messagebox.showinfo("Pedido", "Pedido realizado")


def ver_pedidos():
    if not pedidos:
        messagebox.showinfo("Pedidos","No se han realizado pedidos")
        return
    lista=""


    for i, pedido in enumerate(pedidos, start=1):
        if pedido["Entregado"]:
            estado= "Entregado"
        else:
            estado="Pendiente"

        lista += f"{i}.{pedido['Cliente']} - {pedido['Plato']} - {pedido['Precio']}\n - {estado}\n"
    
    messagebox.showinfo("Lista de pedidos",lista)

def eliminar_pedido():
    pedido_eliminar=simpledialog.askstring("Eliminar","Pedido a eliminar: ")
    for pedido in pedidos:
        if pedido["Cliente"].lower()== pedido_eliminar.lower():

            pedidos.remove(pedido)

            messagebox.showinfo("Eliminar", "Pedido eliminado")
            return
        
    messagebox.showerror("Error","Pedido no encontrado")

def buscar_pedido():
    buscar_pedido=simpledialog.askstring("Buscar", "Pedido a buscar: ")

    for j in pedidos:
        if j["Cliente"].lower()==buscar_pedido.lower():
            messagebox.showinfo("Encontrado", f"Cliente: {j['Cliente']},\nPlato:{j['Plato']},\nPrecio:{j['Precio']}")
            return
    messagebox.showinfo("Error", "Pedido no encontrado")

def entregar_pedido():
    cliente_buscar=simpledialog.askstring("Entrega", "Nombre del cliente: ")

    if not cliente_buscar:
        return
    
    encontrado=False

    for pedido in pedidos:
        if pedido["Cliente"].lower()==cliente_buscar.lower():
            if pedido["Entregado"]:
                messagebox.showinfo("Info","Este pedido ya fue entregado")
            else:
                pedido["Entregado"] = True
                messagebox.showinfo("Info","Pedido entregado correctamente")
                encontrado=True
                break
    if not encontrado:
        messagebox.showerror("ERROR","Pedido no encontrado")
    
def calcular_total():
    total=0
    for c in pedidos:
        if c["Entregado"]:
            total+=c["Precio"]
    messagebox.showinfo("Ventas",f"total vendido: ${total}")
    return

def menu():
    opcion=""
    while opcion !="5":
        opcion=simpledialog.askstring(
            "MENU",
            "1. Registrar pedido\n" 
            "2. Ver pedidos\n"
            "3. Eliminar pedido\n"
            "4. Buscar pedido\n"
            "5. Calcular total\n"
            "6. salir"
        )
        
        if opcion == "1":
            registrar_pedido()
        elif opcion == "2":
            ver_pedidos()
        elif opcion == "3":
            eliminar_pedido()
        elif opcion == "4":
            buscar_pedido()
        elif opcion =="5":
            calcular_total()
        elif opcion == "6":
            messagebox.showinfo("Salir", "programa terminado")
        else:
            messagebox.showinfo("ERROR", "Opcion no valida")


boton_menu= tk.Button(pantalla, text="elija una opcion",command=menu)
boton_menu.pack(pady=10)

pantalla.mainloop()