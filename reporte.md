# Reporte de Práctica: Simulación de un Dado

## 1. Objetivo

Desarrollar una aplicación gráfica en Python que simule el lanzamiento de un dado de seis caras y muestre el resultado en pantalla.

## 2. Materiales

- Computadora con sistema operativo Linux
- Python 3
- Librería `tkinter`
- Editor de texto

## 3. Desarrollo

1. Se creó un archivo `main.py` con el código en Python.
2. Se importaron las librerías `random` y `tkinter`.
3. Se diseñó una interfaz gráfica simple con una ventana, un botón y una etiqueta para mostrar el resultado.
4. Al pulsar el botón, la función `lanzar_dado()` genera un número aleatorio entre 1 y 6 y actualiza la etiqueta.

## 4. Funcionamiento

- Al iniciar la aplicación, se muestra una ventana con el título "Lanzar dado".
- El usuario presiona el botón "Lanzar dado".
- La aplicación calcula un número aleatorio entre 1 y 6.
- El resultado se muestra en la misma ventana.

## 5. Resultado

La aplicación funciona correctamente cuando el paquete `tkinter` está instalado en el entorno de Python. Tras ejecutar `python3 main.py`, se abre la ventana y se puede lanzar el dado varias veces.

## 6. Conclusión

Se cumplió el objetivo de crear una aplicación gráfica en Python que simula el lanzamiento de un dado. La práctica permite entender el uso de eventos en `tkinter` y la generación de números aleatorios con `random`.

## 7. Archivos

- `main.py`: Aplicación principal del simulador de dado.
- `reporte.md`: Reporte de práctica.
