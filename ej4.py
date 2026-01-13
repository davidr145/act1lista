entrada=input("introduce una cadena mixta separada por guiones")
lista_original=entrada.split("-")
numeros=[]
no_numeros=[]
for elemento in lista_original:
    elemento=elemento.strip()
    if elemento.replace('.','', 1).isdigit():
        numeros.append(float(elemento))
    else:
        no_numeros.append(elemento)
print(f"valores no numericos{no_numeros}")
print(f"valores numericos{numeros}")
print(f"suma total de los numeros{sum(numeros)}")