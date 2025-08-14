"""# Ejercicio 1
cadena = "Archivos de texto"

def sustituir(cadena):
    lista_caracteres = list(cadena)

    segundo = lista_caracteres[1]
    penultimo = lista_caracteres[-2]

    lista_caracteres[1] = penultimo
    lista_caracteres[-2] = segundo

    nueva_cadena = "".join(lista_caracteres)

    return nueva_cadena

resultado = sustituir(cadena)
print(resultado)"""


"""# Ejercicio 2

def archivo_a_lista(ruta_archivo):
    with open(ruta_archivo, "r", encoding="utf-8") as archivo:
        lineas = archivo.readlines()  
    return lineas

directorio = "C:/Universidad/Semana1/tesoro.txt"

lista_lineas = archivo_a_lista(directorio)

print(lista_lineas)

# Ejercicio 3
def filtrar_paises(lineas, paises):
    resultado = []
    for linea in lineas:  
        for pais in paises:  
            if linea.startswith(pais):  
                resultado.append(linea)
    return resultado

print(filtrar_paises(lista_lineas, ["Suiza", "Noruega"]))"""


# Ejercicio 4

def leer_tabla_final(ruta_archivo):
    paises = []
    with open(ruta_archivo, "r", encoding="utf-8") as f:
        next(f)  
        for linea in f:
            partes = linea.strip().split()
            if len(partes) > 1:
                pais = partes[1]  
                paises.append(pais)
    return paises

pronostico_jorge = [
    "Brasil", "Argentina", "Uruguay", "Colombia", "Chile",
    "Ecuador", "Perú", "Paraguay", "Venezuela", "Bolivia"
]

pronostico_juan = [
    "Brasil", "Uruguay", "Colombia", "Argentina", "Ecuador",
    "Chile", "Paraguay", "Perú", "Venezuela", "Bolivia"
]

def leer_tabla_final(ruta_archivo):
    paises = []
    with open(ruta_archivo, "r", encoding="utf-8") as f:
        next(f)  
        for linea in f:
            partes = linea.strip().split()
            if len(partes) > 1:
                pais = partes[1]  
                paises.append(pais)
    return paises

def calcular_ecm(pronostico, real):
    errores = []
    for i, pais in enumerate(real):
        puesto_real = i + 1
        puesto_predicho = pronostico.index(pais) + 1
        error = (puesto_predicho - puesto_real) ** 2
        errores.append(error)
    return sum(errores) / len(errores)

ruta_archivo = "C:/Universidad/Semana1/Eliminatorias.txt"
tabla_real = leer_tabla_final(ruta_archivo)

ecm_jorge = calcular_ecm(pronostico_jorge, tabla_real)
ecm_juan = calcular_ecm(pronostico_juan, tabla_real)

print(f"ECM Jorge: {ecm_jorge}")
print(f"ECM Juan: {ecm_juan}")

if ecm_jorge < ecm_juan:
    print("Ganó Jorge")
elif ecm_juan < ecm_jorge:
    print("Ganó Juan")
else:
    print("Empate")
