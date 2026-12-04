import math

#normaliza una matriz de un criterio. filas: expertos. columnas: alternativas
def normalizar_criterio(matriz: list[list[float]], tipo: str) -> list[list[float]]:
    minimo = min(min(fila) for fila in matriz)
    maximo = max(max(fila) for fila in matriz)

    normalizada = []

    for fila in matriz:
        filanormalizada = []

        for valor in fila:
            if tipo == "beneficio":
                normalizado = (valor-minimo)/(maximo-minimo)
            else:
                normalizado = 1-(valor-minimo)/(maximo-minimo)

            filanormalizada.append(normalizado)

        normalizada.append(filanormalizada)

    return normalizada

#calcula la utilidad del precio YA normalizado
def utilidad_precio(valornormalizado: float, exponente: int) -> float:
    numerador = math.exp(valornormalizado**exponente)-1
    denominador = math.exp(1)-1

    return numerador/denominador


#aplica la utilidad del precio usando el exponente de cada experto
def calcular_utilidades_precio(precionormalizado: list[list[float]], exponentes: list[int]) -> list[list[float]]:
    utilidades = []

    for experto in range(len(precionormalizado)):
        fila = []

        for valor in precionormalizado[experto]:
            utilidad = utilidad_precio(valor, exponentes[experto])
            fila.append(utilidad)

        utilidades.append(fila)

    return utilidades

#agrega los pesos de los criterios usando los poderes V(w)
def calcularpesosagregados(pesos: list[list[float]], poderespesos: list[list[float]]) -> list[float]:
    pesosgrupo = []

    for criterio in range(len(pesos[0])):
        total = 0.0
        totalpoder = 0.0

        for experto in range(len(pesos)):
            poder = poderespesos[experto][criterio]
            total = total + pesos[experto][criterio]*poder
            totalpoder = totalpoder+poder

        pesosgrupo.append(total/totalpoder)

    return pesosgrupo

#agrega las alternativas de un criterio entre los expertos
def agregar_expertos(matriz: list[list[float]], poderes: list[list[float]], criterio: int) -> list[float]:
    agregados = []
    totalpoder = 0.0

    #calcula poder total para dicho criterio
    for experto in range(len(matriz)):
        totalpoder = totalpoder + poderes[experto][criterio]

    for alternativa in range(len(matriz[0])):
        total = 0.0

        for experto in range(len(matriz)):
            poder = poderes[experto][criterio]
            total = total + matriz[experto][alternativa]*poder

        agregados.append(total/totalpoder)

    return agregados

