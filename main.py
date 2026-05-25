import random
import tkinter as tk
from statistics import mean, multimode


def dibujar_dado(valor):
    dado_canvas.delete("all")
    size = 140
    margen = 10
    dado_canvas.create_rectangle(margen, margen, size - margen, size - margen, fill="#ffffff", outline="#333333", width=3)

    pip_positions = {
        1: [(0.5, 0.5)],
        2: [(0.25, 0.25), (0.75, 0.75)],
        3: [(0.25, 0.25), (0.5, 0.5), (0.75, 0.75)],
        4: [(0.25, 0.25), (0.25, 0.75), (0.75, 0.25), (0.75, 0.75)],
        5: [(0.25, 0.25), (0.25, 0.75), (0.5, 0.5), (0.75, 0.25), (0.75, 0.75)],
        6: [(0.25, 0.2), (0.25, 0.5), (0.25, 0.8), (0.75, 0.2), (0.75, 0.5), (0.75, 0.8)],
    }

    radio = 10
    for px, py in pip_positions[valor]:
        x = margen + px * (size - 2 * margen)
        y = margen + py * (size - 2 * margen)
        dado_canvas.create_oval(x - radio, y - radio, x + radio, y + radio, fill="#000000")


def actualizar_estadisticas():
    if lanzamientos:
        media_valor = mean(lanzamientos)
        modas = sorted(multimode(lanzamientos))
        moda_text = ", ".join(str(m) for m in modas)
        frecuencias_text = "  ".join(f"{i}: {frecuencias[i]}" for i in range(1, 7))
        espacio_muestral = sorted(set(lanzamientos))
        espacio_text = ", ".join(str(x) for x in espacio_muestral)

        media_var.set(f"Media: {media_valor:.2f}")
        moda_var.set(f"Moda: {moda_text}")
        frecuencia_var.set(f"Frecuencias: {frecuencias_text}")
        espacio_var.set(f"Espacio muestral: {{ {espacio_text} }}")
    else:
        media_var.set("Media: -")
        moda_var.set("Moda: -")
        frecuencia_var.set("Frecuencias: 1:0  2:0  3:0  4:0  5:0  6:0")
        espacio_var.set("Espacio muestral: { }")

    dibujar_histograma()


def dibujar_histograma():
    hist_canvas.delete("all")
    ancho_total = 280
    alto_total = 180
    margen = 30
    max_altura = alto_total - margen * 2
    max_freq = max(frecuencias[1:]) if any(frecuencias[1:]) else 1
    bar_width = (ancho_total - margen * 2) / 6

    for i in range(1, 7):
        altura = (frecuencias[i] / max_freq) * max_altura
        x0 = margen + (i - 1) * bar_width + 5
        y0 = alto_total - margen - altura
        x1 = x0 + bar_width - 10
        y1 = alto_total - margen
        hist_canvas.create_rectangle(x0, y0, x1, y1, fill="#4f81bd", outline="#2c3e50")
        hist_canvas.create_text((x0 + x1) / 2, y0 - 10, text=str(frecuencias[i]), font=("Arial", 9))
        hist_canvas.create_text((x0 + x1) / 2, alto_total - margen + 12, text=str(i), font=("Arial", 10))

    hist_canvas.create_line(margen, alto_total - margen, ancho_total - margen, alto_total - margen, fill="#333333")
    hist_canvas.create_text(ancho_total / 2, 12, text="Histograma de frecuencias", font=("Arial", 11, "bold"))


def lanzar_dado():
    resultado = random.randint(1, 6)
    lanzamientos.append(resultado)
    frecuencias[resultado] += 1
    resultado_var.set(f"Último resultado: {resultado}")
    dibujar_dado(resultado)
    actualizar_estadisticas()


def reiniciar():
    lanzamientos.clear()
    for i in range(1, 7):
        frecuencias[i] = 0
    resultado_var.set("Presiona el botón para lanzar")
    dibujar_dado(1)
    actualizar_estadisticas()


# Configuración de la ventana principal
ventana = tk.Tk()
ventana.title("Simulador de dado")
ventana.geometry("620x420")
ventana.resizable(False, False)

lanzamientos = []
frecuencias = [0] * 7

# Encabezado
titulo = tk.Label(ventana, text="Simulador de dado", font=("Arial", 18, "bold"))
titulo.pack(pady=(10, 5))

contenido = tk.Frame(ventana)
contenido.pack(fill="both", expand=True, padx=10, pady=10)

# Panel izquierdo: dado y controles
panel_izq = tk.Frame(contenido)
panel_izq.grid(row=0, column=0, sticky="n")

dado_canvas = tk.Canvas(panel_izq, width=140, height=140, bg="#f0f0f0", highlightthickness=0)
dado_canvas.pack(padx=10, pady=10)

dibujar_dado(1)

resultado_var = tk.StringVar(value="Presiona el botón para lanzar")
resultado_label = tk.Label(panel_izq, textvariable=resultado_var, font=("Arial", 14), fg="#2c3e50")
resultado_label.pack(pady=(5, 15))

boton_lanzar = tk.Button(panel_izq, text="Lanzar dado", font=("Arial", 12), width=16, command=lanzar_dado)
boton_lanzar.pack(pady=5)

boton_reiniciar = tk.Button(panel_izq, text="Reiniciar", font=("Arial", 12), width=16, command=reiniciar)
boton_reiniciar.pack(pady=5)

# Panel derecho: estadísticas
panel_der = tk.Frame(contenido)
panel_der.grid(row=0, column=1, padx=(20, 0), sticky="nw")

media_var = tk.StringVar(value="Media: -")
moda_var = tk.StringVar(value="Moda: -")
frecuencia_var = tk.StringVar(value="Frecuencias: 1:0  2:0  3:0  4:0  5:0  6:0")
espacio_var = tk.StringVar(value="Espacio muestral: { }")

label_media = tk.Label(panel_der, textvariable=media_var, font=("Arial", 12), anchor="w")
label_media.pack(fill="x", pady=4)
label_moda = tk.Label(panel_der, textvariable=moda_var, font=("Arial", 12), anchor="w")
label_moda.pack(fill="x", pady=4)
label_frec = tk.Label(panel_der, textvariable=frecuencia_var, font=("Arial", 12), anchor="w")
label_frec.pack(fill="x", pady=4)
label_espacio = tk.Label(panel_der, textvariable=espacio_var, font=("Arial", 12), anchor="w", wraplength=260, justify="left")
label_espacio.pack(fill="x", pady=4)

hist_canvas = tk.Canvas(panel_der, width=280, height=180, bg="#ffffff", highlightthickness=1, highlightbackground="#cccccc")
hist_canvas.pack(pady=(20, 0))

actualizar_estadisticas()

# Ejecutar la aplicación
ventana.mainloop()
