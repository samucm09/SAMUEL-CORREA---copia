#PERSISTENCIA DE DATOS CON ARCHIVOS

#como guardar y cargar la lista de usuarios

#ARCHIVOS JSON
#es un formato para guardar informacion de forma organizada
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
        with open(Nombre_archivo,"W") as archivo:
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
                messagebox.showwarning("carga exitosa",F"se cargaron{len(datos_cargados)}")