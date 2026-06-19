import os
def limpiar():
    os.system("cls")

canciones_list = []

#-------------------------------------------------------------------validaciones

def validar_texto_vacio (texto):
    if len(texto.strip() <= 0):               #----------> len solo para texto
        print("el texto no puede estar vacio")
        return False
    
    return True

print ( validar_duracion )

def validar_duracion(duración):
    if duración > 0:
        return True
    else:
        print( " la duracion no puede ser menor o igual a 0")
        return False

def imprimir_cancion(cancion):
    cancion = {
        "titulo": (cancion("titulo"))
        "artista": (cancion("titulo"))            
        "duracion": (cancion("titulo"))
        "favorito": (es_favorita("titulo"))
    }