import csv
from datetime import datetime
from pearson import calcular_pearson


def leer_lista_manual(nombre):
    texto = input(f"Valores de {nombre} separados por coma: ").strip()
    partes = [p.strip() for p in texto.split(",") if p.strip() != ""]
    valores = []
    for indice, parte in enumerate(partes, start=1):
        try:
            valores.append(float(parte))
        except ValueError:
            raise ValueError(f"Valor no numerico en {nombre}, posicion {indice}: '{parte}'")
    return valores


def es_numero(texto):
    try:
        float(texto.strip())
        return True
    except ValueError:
        return False


def cargar_csv(ruta):
    with open(ruta, "r", encoding="utf-8", newline="") as archivo:
        filas = [fila for fila in csv.reader(archivo) if any(celda.strip() for celda in fila)]
    if len(filas) < 2:
        raise ValueError("El archivo CSV no contiene suficientes filas.")
    tiene_encabezado = not all(es_numero(celda) for celda in filas[0])
    if tiene_encabezado:
        encabezados = [c.strip() for c in filas[0]]
        datos = filas[1:]
    else:
        encabezados = [f"Columna {i + 1}" for i in range(len(filas[0]))]
        datos = filas
    if len(encabezados) < 2:
        raise ValueError("El archivo CSV debe tener al menos 2 columnas.")
    col_x = 0
    col_y = 1
    if len(encabezados) > 2:
        print("Columnas disponibles:")
        for i, nombre in enumerate(encabezados, start=1):
            print(f"  {i}. {nombre}")
        col_x = int(input("Numero de columna para X: ")) - 1
        col_y = int(input("Numero de columna para Y: ")) - 1
    x = []
    y = []
    for num_fila, fila in enumerate(datos, start=2 if tiene_encabezado else 1):
        try:
            x.append(float(fila[col_x].strip()))
            y.append(float(fila[col_y].strip()))
        except (ValueError, IndexError):
            raise ValueError(f"Dato invalido o faltante en la fila {num_fila}.")
    return encabezados[col_x], encabezados[col_y], x, y


def formatear_reporte(nombre_x, nombre_y, res, decimales=4):
    fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    lineas = [
        "=== Resultado de Correlacion de Pearson ===",
        f"Fecha: {fecha}",
        f"Variables: {nombre_x} (X) vs {nombre_y} (Y)",
        f"Cantidad de pares (n): {res['n']}",
        f"Media de {nombre_x}: {res['media_x']:.{decimales}f}",
        f"Media de {nombre_y}: {res['media_y']:.{decimales}f}",
        f"Desviacion estandar de {nombre_x}: {res['desv_x']:.{decimales}f}",
        f"Desviacion estandar de {nombre_y}: {res['desv_y']:.{decimales}f}",
        f"Coeficiente de Pearson (r): {res['r']:.{decimales}f}",
        f"Coeficiente de determinacion (r^2): {res['r2']:.{decimales}f}",
        f"Interpretacion: {res['interpretacion']}",
    ]
    return "\n".join(lineas)


def exportar_reporte(contenido):
    ruta = input("Nombre del archivo de salida (ej. resultado.txt): ").strip()
    if not ruta:
        ruta = "resultado_pearson.txt"
    with open(ruta, "w", encoding="utf-8") as archivo:
        archivo.write(contenido + "\n")
    print(f"Reporte guardado en: {ruta}")


def ejecutar():
    while True:
        print("\n--- Calculadora de Correlacion de Pearson ---")
        print("1. Ingresar datos manualmente")
        print("2. Cargar datos desde archivo CSV")
        print("3. Salir")
        opcion = input("Selecciona una opcion: ").strip()
        if opcion == "3":
            break
        try:
            if opcion == "1":
                nombre_x = input("Nombre de la variable X: ").strip() or "X"
                nombre_y = input("Nombre de la variable Y: ").strip() or "Y"
                x = leer_lista_manual(nombre_x)
                y = leer_lista_manual(nombre_y)
            elif opcion == "2":
                ruta = input("Ruta del archivo CSV: ").strip()
                nombre_x, nombre_y, x, y = cargar_csv(ruta)
            else:
                print("Opcion no valida.")
                continue
            resultado = calcular_pearson(x, y)
            reporte = formatear_reporte(nombre_x, nombre_y, resultado)
            print("\n" + reporte)
            guardar = input("\nDeseas exportar el resultado? (s/n): ").strip().lower()
            if guardar == "s":
                exportar_reporte(reporte)
        except Exception as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    ejecutar()
