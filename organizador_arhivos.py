import os
import shutil

def organizar_carpeta(ruta):
    """
    Organizar los archivos de la carpeta indicada en subacarpetas segun su extension...
    """
    #Verificar si la ruta existe
    if not os.path.exists(ruta):
        print(f"La ruta '{ruta}' no existe.")
        return
    
    #Obtener lista de archivos en la carpeta
    archivos = os.listdir(ruta)

    #Diciionario que mapea extensiones a carpetas
    extensiones_a_carpetas = {
        'jpj': 'Imagenes',
        'jpeg': 'Imagenes',
        'png': 'Imagenes',
        'gif': 'Imagenes',
        'pdf': 'Documentos',
        'docx': 'Documentos',
        'txt': 'Documentos',
        'mp3': 'Musica',
        'wav': 'Musica',
        'mp4': 'Videos',
        'avi': 'Videos',
        'py': 'Scripts',
        'js': 'Scripts',
        'html': 'Scripts',

    }

    #Recorrer cada archivo en la carpeta
    for archivo in archivos:
        #Obtener la ruta completa del archivo
        ruta_completa = os.path.join(ruta,archivo)
        if os.path.isdir(ruta_completa):
            continue
        #Obtener la extension del archivo
        extension = archivo.split('.')[-1].lower()
        #Buscar a que carpeta corresponde esta extension
        if extension in extensiones_a_carpetas:
            carpeta_destino = extensiones_a_carpetas[extension]
        else:
            carpeta_destino = 'Otros'
        #Crear la carpeta destino si no existe
        ruta_carpeta_destino = os.path.join(ruta, carpeta_destino)
        if not os.path.exists(ruta_carpeta_destino):
            os.makedirs(ruta_carpeta_destino)
        #Mover el archivo
        shutil.move(ruta_completa, os.path.join(ruta_carpeta_destino, archivo))
        print(f"Movido: {archivo} - {carpeta_destino}/")
    
    print("/n Organizacion Completada!")

if __name__ == "__main__":
    ruta = input("Ingresa la ruta de la carpeta a organizar: ")
    organizar_carpeta(ruta)
