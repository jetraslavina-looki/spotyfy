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

def validar_duracion(duración):
    if duración > 0:
        return True
    else:
        print( " la duracion no puede ser menor o igual a 0")
        return False

def imprimir_cancion(cancion):
    es_favorita = "si" if cancion["favorita"]== True else "no"
    print (f'''
        "titulo" : {cancion["titulo"]}
        "artista" : {cancion["artista"]}
        "duracion" : {cancion["duracion"]}
        "favorito" : {es_favorita["favorita"]}
        ''')
    
def agregar_cancion():

    titulo = str(input("ingrese titulo")).strip()
    while not validar_texto_vacio(titulo):
        titulo = str(input("ingrese titulo")).strip()

    artista = str(input("ingrese artista: ")).strip()
    while not validar_texto_vacio(artista):
        artista = str(input("ingrese artista: ")).strip()
    
    duracion = int(input("ingrese la duracion: "))
    try 

def mostrar_duracion():
    