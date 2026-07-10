
def leer_opcion():
    while True:
        try:
            op = int(input("Seleccione una opción: "))
            if 1 <= op <= 6:
                return op
            else:
                print("Debes seleccionar una opción válida")
        except:
            print("Debes seleccionar una opción válida")


def stock_plataforma(juegos, inventario, plataforma):
    total = 0
    for codigo in juegos:
        if juegos[codigo][1].lower() == plataforma.lower():
            total += inventario[codigo][1]

    print("Stock total:", total)


def busqueda_precio(juegos, inventario, p_min, p_max):
    lista = []

    for codigo in inventario:
        precio = inventario[codigo][0]
        stock = inventario[codigo][1]

        if p_min <= precio <= p_max and stock != 0:
            titulo = juegos[codigo][0]
            lista.append(titulo + "--" + codigo)

    if len(lista) == 0:
        print("No hay juegos en ese rango de precios.")
    else:
        lista.sort()
        for juego in lista:
            print(juego)


def buscar_codigo(inventario, codigo):
    codigo = codigo.upper()

    for c in inventario:
        if c.upper() == codigo:
            return True

    return False


def actualizar_precio(inventario, codigo, nuevo_precio):
    codigo = codigo.upper()

    if buscar_codigo(inventario, codigo):
        for c in inventario:
            if c.upper() == codigo:
                inventario[c][0] = nuevo_precio
                return True

    return False


def validar_codigo(codigo):
    return codigo.strip() != ""


def validar_texto(texto):
    return texto.strip() != ""


def validar_clasificacion(clasificacion):
    return clasificacion in ["E", "T", "M"]


def validar_multiplayer(multiplayer):
    return multiplayer.lower() in ["s", "n"]


def validar_precio(precio):
    return precio > 0


def validar_stock(stock):
    return stock >= 0


def agregar_juego(juegos, inventario, codigo, titulo, plataforma,
                  genero, clasificacion, multiplayer,
                  editor, precio, stock):

    if buscar_codigo(inventario, codigo):
        return False

    juegos[codigo] = [
        titulo,
        plataforma,
        genero,
        clasificacion,
        multiplayer,
        editor
    ]

    inventario[codigo] = [precio, stock]

    return True


def eliminar_juego(juegos, inventario, codigo):

    codigo = codigo.upper()

    if buscar_codigo(inventario, codigo):

        for c in list(inventario.keys()):
            if c.upper() == codigo:
                del inventario[c]
                del juegos[c]
                return True

    return False

juegos = {
    'G001': ['Eclipse Runner', 'PC', 'accion', 'T', True, 'NovaStudio'],
    'G002': ['Puzzle Atlas', 'Switch', 'puzzle', 'E', False, 'BrightWorks'],
    'G003': ['Sky Legends', 'PS5', 'aventura', 'T', True, 'OrionGames'],
    'G004': ['Racing Pulse', 'PC', 'carreras', 'E', True, 'VelocityLab'],
    'G005': ['Mystic Farm', 'Switch', 'simulacion', 'E', False, 'GreenSeed'],
    'G006': ['Shadow Tactics', 'Xbox', 'estrategia', 'M', False, 'IronGate']
}

inventario = {
    'G001': [9990, 7],
    'G002': [19990, 0],
    'G003': [42990, 3],
    'G004': [14990, 5],
    'G005': [17990, 9],
    'G006': [39990, 2]
}


while True:

    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Stock por plataforma")
    print("2. Búsqueda de juegos por rango de precio")
    print("3. Actualizar precio de juego")
    print("4. Agregar juego")
    print("5. Eliminar juego")
    print("6. Salir")
    print("=====================================")

    opcion = leer_opcion()

    if opcion == 1:

        plataforma = input("Ingrese plataforma: ")
        stock_plataforma(juegos, inventario, plataforma)

    elif opcion == 2:

        while True:
            try:
                pmin = int(input("Precio mínimo: "))
                pmax = int(input("Precio máximo: "))

                if pmin >= 0 and pmax >= 0 and pmin <= pmax:
                    break

            except:
                print("Debe ingresar valores enteros")

        busqueda_precio(juegos, inventario, pmin, pmax)

    elif opcion == 3:

        seguir = "s"

        while seguir.lower() == "s":

            codigo = input("Código: ")

            while True:
                try:
                    precio = int(input("Nuevo precio: "))
                    if precio > 0:
                        break
                except:
                    pass

            if actualizar_precio(inventario, codigo, precio):
                print("Precio actualizado")
            else:
                print("El código no existe")

            seguir = input("¿Desea actualizar otro precio (s/n)? ")

    elif opcion == 4:

        codigo = input("Código: ").upper()
        titulo = input("Título: ")
        plataforma = input("Plataforma: ")
        genero = input("Género: ")
        clasificacion = input("Clasificación: ").upper()
        multi = input("¿Multiplayer (s/n)?: ")
        editor = input("Editor: ")

        try:
            precio = int(input("Precio: "))
            stock = int(input("Stock: "))
        except:
            print("Precio o stock inválido.")
            continue

        if not validar_codigo(codigo):
            print("Código inválido")

        elif buscar_codigo(inventario, codigo):
            print("El código ya existe")

        elif not validar_texto(titulo):
            print("Título inválido")

        elif not validar_texto(plataforma):
            print("Plataforma inválida")

        elif not validar_texto(genero):
            print("Género inválido")

        elif not validar_clasificacion(clasificacion):
            print("Clasificación inválida")

        elif not validar_multiplayer(multi):
            print("Valor de multiplayer inválido")

        elif not validar_texto(editor):
            print("Editor inválido")

        elif not validar_precio(precio):
            print("Precio inválido")

        elif not validar_stock(stock):
            print("Stock inválido")

        else:

            multiplayer = multi.lower() == "s"

            if agregar_juego(
                juegos,
                inventario,
                codigo,
                titulo,
                plataforma,
                genero,
                clasificacion,
                multiplayer,
                editor,
                precio,
                stock
            ):
                print("Juego agregado")
            else:
                print("El código ya existe")

    elif opcion == 5:

        codigo = input("Código del juego: ")

        if eliminar_juego(juegos, inventario, codigo):
            print("Juego eliminado correctamente")
        else:
            print("El código no existe")

    else:
        print("Programa finalizado")
        break