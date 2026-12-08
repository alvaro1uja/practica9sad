from maut import *
from ahp import *

def main():
    print("Hello world!")
    print("Ejercicio 1: MAUT en grupo")
    print("Las filas representan a los expertos, las columnas son criterios o alternativas")

    alternativas = ["S1", "S2", "S3", "S4", "S5"]
    criterios = ["Precio", "Destino", "Duracion", "Descuento"]
    tipos = ["coste", "beneficio", "beneficio", "beneficio"]

    #cada fila es un experto
    opinionespesos = [
        [0.35, 0.35, 0.15, 0.15],
        [0.35, 0.35, 0.15, 0.15],
        [0.35, 0.35, 0.15, 0.15]]
    #V(w)
    poderespesos = [
        [0.25, 0.45, 0.10, 0.10],
        [0.50, 0.25, 0.15, 0.10],
        [0.25, 0.45, 0.10, 0.10]]
    #V(q)
    poderesopiniones = [
        [0.30, 0.35, 0.20, 0.15],
        [0.40, 0.25, 0.25, 0.10],
        [0.30, 0.35, 0.20, 0.15]]
    #cada fila es un experto
    opinionesprecio = [
        [429, 649, 459, 419, 519],
        [429, 649, 459, 419, 519],
        [429, 649, 459, 419, 519]]
    opinionesdestino = [
        [4, 4, 5, 3.5, 4.8],
        [5, 4, 4, 2.5, 3.8],
        [3, 4.4, 4.5, 4.5, 3.8]]
    opinionesduracion = [
        [4.5, 3.5, 3.3, 4.7, 4.1],
        [4.65, 3.5, 4.3, 4.3, 4.7],
        [3.65, 4.5, 2.3, 3.3, 4.8]]
    opinionesdescuento = [
        [8, 12, 3, 9, 14],
        [8, 12, 3, 9, 14],
        [8, 12, 3, 9, 14]]
    opiniones = [opinionesprecio, opinionesdestino, opinionesduracion, opinionesdescuento]
    exponentes = [3, 2, 4]


    #1. normalizar y aplicar funcion utilidad
    utilidades = []

    for criterio in range(len(criterios)):
        print("Criterio:", criterios[criterio])
        print("Normalizada:")
        normalizada = normalizar_criterio(opiniones[criterio], tipos[criterio])
        for fila in normalizada:
            print([round(x, 4) for x in fila])

        #ahora funcion de utilidad
        #los demas criterios tienen utilidad lineal
        if criterio == 0:
            utilidad = calcular_utilidades_precio(normalizada, exponentes)
        else:
            utilidad = normalizada
        utilidades.append(utilidad)
        print("Utilidades:")
        for fila in utilidad:
            print([round(x, 4) for x in fila])


    #2. agregar los pesos de los expertos
    pesosgrupo = calcularpesosagregados(opinionespesos, poderespesos)
    print("Pesos grupales:", [round(x, 4) for x in pesosgrupo])


    #3. agregar las utilidades de los expertos en cada criterio
    utilidadesgrupo = []
    for criterio in range(len(criterios)):
        agregadas = agregar_expertos(utilidades[criterio], poderesopiniones, criterio)
        utilidadesgrupo.append(agregadas)
        print("Utilidad grupal:", criterios[criterio], [round(x, 4) for x in agregadas])


    #4. calcular la utilidad global de cada viaje
    globales = []
    for alternativa in range(len(alternativas)):
        total = 0.0
        for criterio in range(len(criterios)):
            total = total + utilidadesgrupo[criterio][alternativa]*pesosgrupo[criterio]
        globales.append(total/sum(pesosgrupo))

    #5. ordenar de mayor a menor utilidad
    posiciones = sorted(range(len(globales)),key=globales.__getitem__,reverse=True)
    print("Ranking:")
    for posicion in posiciones:
        print(alternativas[posicion], round(globales[posicion], 4))

    print("Recomendado:", alternativas[posiciones[0]])






    #Ejercicio 2: AHP en grupo
    print()
    print("Ejercicio 2: AHP en grupo")

    alternativas = ["Mall", "Centro", "P. Subt."]
    criterios = ["Compradores", "Visibilidad", "Competencia", "coste"]

    #compradores, visibilidad, competencia y coste
    criteriosexperto1 = [
        [1, 3, 7, 8],
        [1/3, 1, 3, 6],
        [1/7, 1/3, 1, 3],
        [1/8, 1/6, 1/3, 1]]
    criteriosexperto2 = [
        [1, 5, 3, 8],
        [1/5, 1, 6, 4],
        [1/3, 1/6, 1, 2],
        [1/8, 1/4, 1/2, 1]]

    criteriosexperto3 = [
        [1, 1/2, 1/3, 3],
        [2, 1, 3, 6],
        [3, 1/3, 1, 8],
        [1/3, 1/6, 1/8, 1]]
    matricescriterios = [criteriosexperto1, criteriosexperto2, criteriosexperto3]

    #experto 1, orden: compradores, visibilidad, competencia y coste
    alternativasexperto1 = [
        [[1, 8, 6],
         [1/8, 1, 1/3],
         [1/6, 3, 1]],
        [[1, 5, 1/3],
         [1/5, 1, 1/7],
         [3, 7, 1]],
        [[1, 1/7, 1/2],
         [7, 1, 4],
         [2, 1/4, 1]],
        [[1, 1/8, 1/4],
         [8, 1, 3],
         [4, 1/3, 1]]]
    #experto 2
    alternativasexperto2 = [
        [[1, 9, 5],
         [1/9, 1, 3],
         [1/5, 1/3, 1]],
        [[1, 1/5, 1/6],
         [5, 1, 1/5],
         [6, 5, 1]],
        [[1, 2, 7],
         [1/2, 1, 6],
         [1/7, 1/6, 1]],
        [[1, 1/4, 1/8],
         [4, 1, 3],
         [8, 1/3, 1]]]
    #experto 3
    alternativasexperto3 = [
        [[1, 2, 3],
         [1/2, 1, 1/7],
         [1/3, 7, 1]],
        [[1, 1/4, 1/2],
         [4, 1, 3],
         [2, 1/3, 1]],
        [[1, 9, 5],
         [1/9, 1, 3],
         [1/5, 1/3, 1]],
        [[1, 1/4, 1/5],
         [4, 1, 3],
         [5, 1/3, 1]]]
    matricesalternativas = [alternativasexperto1, alternativasexperto2, alternativasexperto3]

    #1. agregar las matrices de criterios y alternativas
    criteriosgrupo = agregar_matrices(matricescriterios)
    print("Matriz grupal de criterios:")
    for fila in criteriosgrupo:
        print([round(x, 4) for x in fila])

    alternativasgrupo = []
    for criterio in range(len(criterios)):#para cada criterio
        matrices = []
        for experto in matricesalternativas:#para cada experto
            matrices.append(experto[criterio])#obtener la matriz de dicho criterio

        agregada = agregar_matrices(matrices)#agregar las matrices de dicho criterio
        alternativasgrupo.append(agregada)
        print("Matriz grupal:", criterios[criterio])
        for fila in agregada:
            print([round(x, 4) for x in fila])


    #3. comprobar consistencia grupal
    resultado = test_consistencia(criteriosgrupo)
    print("Criterios grupales CR:", round(resultado["CR"], 4), "Aceptable:", resultado["aceptable"])

    for criterio in range(len(criterios)):
        resultado = test_consistencia(alternativasgrupo[criterio])
        print(criterios[criterio], "CR:", round(resultado["CR"], 4), "Aceptable:", resultado["aceptable"])


    #4. calcular pesos y prioridades locales
    pesosgrupo = media_geometrica(criteriosgrupo)#para la matriz de criterios
    print("Pesos grupales:", [round(x, 4) for x in pesosgrupo])

    for criterio in range(len(criterios)):#para las matrices de alternativas
        locales = media_geometrica(alternativasgrupo[criterio])
        print("Prioridades locales:", criterios[criterio], [round(x, 4) for x in locales])


    #5. calcular prioridades globales
    globales = resolvedorahp(criteriosgrupo, alternativasgrupo, metodo=media_geometrica)


    #6. ordenar de mayor a menor prioridad
    posiciones = sorted(range(len(globales)),key=globales.__getitem__,reverse=True)
    print("Ranking:")
    for posicion in posiciones:
        print(alternativas[posicion], round(globales[posicion], 4))
    print("Recomendado:", alternativas[posiciones[0]])

if __name__ == "__main__":
    main()