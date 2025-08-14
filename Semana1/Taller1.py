# Ejercicio uno


def suma_lista(numeros):
    return sum(numeros)
    
    
lista = [20, 12, 21.3, 34]    
resultado = suma_lista(lista)

print("El resultado es: ",resultado)



"""# Ejercicio dos

def primera_letra(lista):
    for elemento in lista:
        if isinstance(elemento, str) and elemento.isalpha():
            return elemento
    return ""
    
lista = [23, "2", 46 , "l", 8.3, "m"]

resultado = primera_letra(lista)
print(resultado)"""


"""# Ejercicio tres

def separar_pares_impares(lista):
    pares = [num for num in lista if num % 2 == 0]
    impares = [num for num in lista if num % 2 != 0]
    pares.sort()
    impares.sort()

    return (pares, impares)

lista = [4, 3, 8, 5, 6, 2, 7, 5]

resultado = separar_pares_impares(lista)
print(resultado)"""
    

"""# Ejercicio cuatri

treinta = 30
cuarenta_y_cinco = 45
cincuenta = 50
sesenta_y_tres = 63

mayor_a_cincuenta = lambda numero: numero > 50

print(mayor_a_cincuenta(treinta))       
print(mayor_a_cincuenta(sesenta_y_tres)) """


"""# Ejercicio cinco

def modulo_del_minimo(lista_numeros):
    min_val = min(lista_numeros)
    repeticiones = lista_numeros.count(min_val)

    if repeticiones < 2:
        raise ValueError("El valor mínimo no se repite.")
    
    min_val_rep = min_val

    return lambda entero: min_val_rep % entero

lista = [[3, 4, 2, 5, 5, 6, 2]]

anon = modulo_del_minimo([3, 4, 2, 5, 5, 6, 2])
print(anon(2) == 1) """