def main():
    print("Hello world!")
    print("Ejercicio 1: MAUT en grupo")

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


if __name__ == "__main__":
    main()