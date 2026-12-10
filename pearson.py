import math


def validar_datos(x, y):
    if len(x) != len(y):
        raise ValueError("Las listas X e Y deben tener la misma cantidad de elementos.")
    if len(x) < 2:
        raise ValueError("Se requieren al menos 2 pares de datos para calcular la correlacion.")
    for indice, (vx, vy) in enumerate(zip(x, y), start=1):
        if isinstance(vx, bool) or isinstance(vy, bool) or not (isinstance(vx, (int, float)) and isinstance(vy, (int, float))):
            raise ValueError(f"Dato no numerico en el par {indice}.")
        if not (math.isfinite(vx) and math.isfinite(vy)):
            raise ValueError(f"Valor no finito en el par {indice}.")


def calcular_media(datos):
    return sum(datos) / len(datos)


def calcular_desviacion(datos, media):
    suma_cuadrados = sum((v - media) ** 2 for v in datos)
    return math.sqrt(suma_cuadrados / (len(datos) - 1))


def interpretar_correlacion(r):
    valor = abs(r)
    if valor < 1e-12:
        return "Correlacion nula"
    direccion = "positiva" if r > 0 else "negativa"
    if valor < 0.20:
        fuerza = "muy debil"
    elif valor < 0.40:
        fuerza = "debil"
    elif valor < 0.70:
        fuerza = "moderada"
    elif valor < 0.90:
        fuerza = "fuerte"
    else:
        fuerza = "muy fuerte"
    return f"Correlacion {direccion} {fuerza}"


def calcular_pearson(x, y):
    validar_datos(x, y)
    n = len(x)
    media_x = calcular_media(x)
    media_y = calcular_media(y)
    suma_xy = sum((xi - media_x) * (yi - media_y) for xi, yi in zip(x, y))
    suma_x2 = sum((xi - media_x) ** 2 for xi in x)
    suma_y2 = sum((yi - media_y) ** 2 for yi in y)
    if suma_x2 == 0 or suma_y2 == 0:
        raise ValueError("La varianza de X o Y es cero; la correlacion no esta definida.")
    r = suma_xy / math.sqrt(suma_x2 * suma_y2)
    r = max(-1.0, min(1.0, r))
    desv_x = calcular_desviacion(x, media_x)
    desv_y = calcular_desviacion(y, media_y)
    return {
        "n": n,
        "media_x": media_x,
        "media_y": media_y,
        "desv_x": desv_x,
        "desv_y": desv_y,
        "r": r,
        "r2": r ** 2,
        "interpretacion": interpretar_correlacion(r),
    }
