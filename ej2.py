lista_palabras =input ("introduce una cadena de texto para la lista")
mi_lista = [lista_palabras]
print(mi_lista)
buscar_palabra = input("introduce la palabrta que quieras buscar")
repeticiones = lista_palabras.count(buscar_palabra)
print(f"la palbra {buscar_palabra} aparece {repeticiones} veces")
cadena_palabras = " ".join(lista_palabras)
print(f"cadena unida nuevemente: {cadena_palabras}")

