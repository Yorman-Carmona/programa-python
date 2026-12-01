# ------------------------------------------------------------
# Nombre del estudiante: Yorman Stivens Carmona Santa
# Grupo: 213022A_2204
# Programa: Ingeniería de Sistemas
# Curso: Fundamentos de Programación (213022)
# Fase 5 - Evaluación Final POA
# Problema 3: Reabastecimiento de inventario
# Código fuente: autoría propia
# ------------------------------------------------------------
# La matriz guarda: [código, nombre, stock actual, stock mínimo]
# Si stock actual < stock mínimo -> pedir (stock mínimo - stock actual)
# Si stock actual >= stock mínimo -> pedir 0
# ------------------------------------------------------------

# ----------------------------------------------------------------------
# Datos iniciales: matriz de inventario (al menos 5 artículos)
# Formato de cada fila: [código, nombre, stock actual, stock mínimo]
# ----------------------------------------------------------------------
inventario = [
    ["A001", "Resma de papel carta", 12, 20],
    ["A002", "Bolígrafo negro", 150, 100],
    ["A003", "Tóner impresora", 2, 5],
    ["A004", "Carpeta archivadora", 30, 30],
    ["A005", "Cinta adhesiva", 8, 25],
    ["A006", "Grapadora", 15, 10],
]

# Posiciones (columnas) de la matriz, para que el código sea más legible
COL_CODIGO = 0
COL_NOMBRE = 1
COL_STOCK_ACTUAL = 2
COL_STOCK_MINIMO = 3


def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """Devuelve la cantidad exacta que se debe pedir de un artículo."""
    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0
    return cantidad


def leer_entero(mensaje):
    """Pide un número entero mayor o igual a cero; repite hasta que sea válido."""
    while True:
        texto = input(mensaje).strip()
        if texto.isdigit():
            return int(texto)
        print("  Valor no válido. Digite un número entero mayor o igual a 0.")


def codigo_existe(matriz, codigo):
    """Indica si un código ya está registrado en la matriz."""
    for fila in matriz:
        if fila[COL_CODIGO] == codigo:
            return True
    return False


def agregar_articulo(matriz):
    """Solicita los datos de un artículo nuevo y lo agrega a la matriz."""
    print("\n--- Agregar artículo ---")
    codigo = input("Código del artículo: ").strip().upper()
    while codigo == "" or codigo_existe(matriz, codigo):
        if codigo == "":
            print("  El código no puede estar vacío.")
        else:
            print("  Ese código ya existe. Ingrese otro.")
        codigo = input("Código del artículo: ").strip().upper()

    nombre = input("Nombre del artículo: ").strip()
    while nombre == "":
        print("  El nombre no puede estar vacío.")
        nombre = input("Nombre del artículo: ").strip()

    stock_actual = leer_entero("Stock actual: ")
    stock_minimo = leer_entero("Stock mínimo requerido: ")

    matriz.append([codigo, nombre, stock_actual, stock_minimo])
    print("Artículo agregado correctamente.")


def mostrar_informe(matriz):
    """Recorre la matriz y muestra la cantidad a pedir de cada artículo."""
    print("\n" + "=" * 72)
    print("              INFORME DE REABASTECIMIENTO DE INVENTARIO")
    print("=" * 72)
    print(f"{'Código':<8}{'Artículo':<26}{'Actual':>8}{'Mínimo':>8}{'A pedir':>10}  Estado")
    print("-" * 72)

    total_unidades = 0
    articulos_a_pedir = 0

    for fila in matriz:
        cantidad = calcular_cantidad_a_pedir(fila[COL_STOCK_ACTUAL], fila[COL_STOCK_MINIMO])
        if cantidad > 0:
            estado = "Reabastecer"
            articulos_a_pedir += 1
            total_unidades += cantidad
        else:
            estado = "Suficiente"

        print(f"{fila[COL_CODIGO]:<8}{fila[COL_NOMBRE]:<26}"
              f"{fila[COL_STOCK_ACTUAL]:>8}{fila[COL_STOCK_MINIMO]:>8}{cantidad:>10}  {estado}")

    print("-" * 72)
    print(f"Artículos que requieren pedido: {articulos_a_pedir} de {len(matriz)}")
    print(f"Total de unidades a solicitar:  {total_unidades}")
    print("=" * 72)


def menu():
    """Menú principal del programa."""
    opcion = ""
    while opcion != "3":
        print("\n******** SISTEMA DE REABASTECIMIENTO ********")
        print("1. Ver informe de reabastecimiento")
        print("2. Agregar un artículo al inventario")
        print("3. Salir")
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            mostrar_informe(inventario)
        elif opcion == "2":
            agregar_articulo(inventario)
        elif opcion == "3":
            print("Gracias por usar el sistema. ¡Hasta pronto!")
        else:
            print("Opción no válida. Intente de nuevo.")


# Punto de inicio del programa
if __name__ == "__main__":
    menu()
