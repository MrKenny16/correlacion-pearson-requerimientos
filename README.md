# Definición de Requerimientos — Calculadora de Correlación de Pearson

Proyecto desarrollado a partir del análisis del Capítulo 2 del libro *A Friendly Guide to Software Development* (Leticia Portella, 2023), aplicando la definición de requerimientos (formato de las páginas 26 y 27) y la regla 80/20 para el MVP.

## Contenido del repositorio

- `Definicion_de_Requerimientos_Correlacion_Pearson.docx`: Documento en Word con el análisis del problema, aplicación del Capítulo 2, lista detallada de requerimientos, reducción MVP 80/20 y registro de decisiones.
- `pearson.py`: Módulo con la validación de datos, cálculo del coeficiente de correlación de Pearson ($r$), coeficiente de determinación ($r^2$), estadísticas descriptivas e interpretación.
- `main.py`: Programa de consola interactivo (entrada manual, carga de archivo CSV y exportación de reporte).
- `test_pearson.py`: Pruebas unitarias de casos normales y casos borde.
- `datos_ejemplo.csv`: Archivo CSV de ejemplo para probar el programa.

## Ejecución

```bash
python main.py
```

## Pruebas

```bash
python -m unittest test_pearson.py -v
```
