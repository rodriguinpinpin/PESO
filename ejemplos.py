#metodo deordenamiento: seleccion   

def seleccion(lista):
    for i in range(len(lista)):
        min_index = i
        for j in range(i+1, len(lista)):
            if lista[j] < lista[min_index]:
                min_index = j
        lista[i], lista[min_index] = lista[min_index], lista[i]

lista = [64, 25, 12, 22, 11]
seleccion(lista)
print("Lista ordenada:", lista)

