import random
import tkinter as tk
from statistics import mean, multimode


def resultados_filtrados():
    seleccion = {valor for valor, var in checklist_vars.items() if var.get()}
    return [r for r in resultados_individuales if r in seleccion]


def dibujar_dado(canvas, valor):
    canvas.delete("all")
    size = 100
    margen = 8
    canvas.create_rectangle(margen, margen, size - margen, size - margen, fill="#ffffff", outline="#333333", width=2)

    pip_positions = {
        1: [(0.5, 0.5)],
        2: [(0.25, 0.25), (0.75, 0.75)],
        3: [(0.25, 0.25), (0.5, 0.5), (0.75, 0.75)],
        4: [(0.25, 0.25), (0.25, 0.75), (0.75, 0.25), (0.75, 0.75)],
        5: [(0.25, 0.25), (0.25, 0.75), (0.5, 0.5), (0.75, 0.25), (0.75, 0.75)],
        6: [(0.25, 0.2), (0.25, 0.5), (0.25, 0.8), (0.75, 0.2), (0.75, 0.5), (0.75, 0.8)],
    }

    radio = 7
    for px, py in pip_positions[valor]:
        x = margen + px * (size - 2 * margen)
        y = margen + py * (size - 2 * margen)
        canvas.create_oval(x - radio, y - radio, x + radio, y + radio, fill="#111111", outline="#111111")


def lanzar_dados():
    cantidad = cantidad_dados_var.get()
    tirada = [random.randint(1, 6) for _ in range(cantidad)]
    historial_tiradas.append(tirada)
    resultados_individuales.extend(tirada)

    for i in range(6):
        if i < cantidad:
            dibujar_dado(dados_canvas[i], tirada[i])
            dados_labels[i].config(text=f"Dado {i + 1}: {tirada[i]}")
        else:
            dibujar_dado(dados_canvas[i], 1)
            dados_labels[i].config(text=f"Dado {i + 1}: -")

    tirada_texto = ", ".join(str(x) for x in tirada)
    historial_listbox.insert(tk.END, f"Tirada {len(historial_tiradas):03d}: [{tirada_texto}]")
    historial_listbox.see(tk.END)

    actualizar_estadisticas()


def reiniciar():
    historial_tiradas.clear()
    resultados_individuales.clear()
    historial_listbox.delete(0, tk.END)

    for i in range(6):
        dibujar_dado(dados_canvas[i], 1)
        dados_labels[i].config(text=f"Dado {i + 1}: -")

    estado_var.set("Listo para lanzar")
    actualizar_estadisticas()


def actualizar_estadisticas():
    filtrados = resultados_filtrados()
    total = len(filtrados)

    if total == 0:
        media_var.set("Media (filtrada): -")
        moda_var.set("Moda (filtrada): -")
        frecuencia_var.set("Frecuencia absoluta: 1:0  2:0  3:0  4:0  5:0  6:0")
        relativa_var.set("Frecuencia relativa: 1:0.00  2:0.00  3:0.00  4:0.00  5:0.00  6:0.00")
        estado_var.set(f"Tiradas: {len(historial_tiradas)} | Resultados filtrados: 0")
        dibujar_grafica([0] * 7, [0.0] * 7)
        return

    frec_abs = [0] * 7
    for valor in filtrados:
        frec_abs[valor] += 1

    frec_rel = [0.0] * 7
    for i in range(1, 7):
        frec_rel[i] = frec_abs[i] / total

    media_var.set(f"Media (filtrada): {mean(filtrados):.2f}")
    modas = sorted(multimode(filtrados))
    moda_var.set("Moda (filtrada): " + ", ".join(str(m) for m in modas))
    frecuencia_var.set("Frecuencia absoluta: " + "  ".join(f"{i}:{frec_abs[i]}" for i in range(1, 7)))
    relativa_var.set("Frecuencia relativa: " + "  ".join(f"{i}:{frec_rel[i]:.2f}" for i in range(1, 7)))
    estado_var.set(f"Tiradas: {len(historial_tiradas)} | Resultados filtrados: {total}")

    dibujar_grafica(frec_abs, frec_rel)


def dibujar_grafica(frecuencias_abs, frecuencias_rel):
    grafica_canvas.delete("all")

    ancho = 530
    alto = 250
    margen_izq = 45
    margen_der = 20
    margen_sup = 25
    margen_inf = 45

    grafica_canvas.create_text(ancho / 2, 10, text="Histograma de frecuencias (resultados filtrados)", font=("Arial", 11, "bold"))
    grafica_canvas.create_line(margen_izq, alto - margen_inf, ancho - margen_der, alto - margen_inf, fill="#333333")
    grafica_canvas.create_line(margen_izq, alto - margen_inf, margen_izq, margen_sup, fill="#333333")

    max_frec = max(frecuencias_abs[1:]) if any(frecuencias_abs[1:]) else 1
    area_ancho = ancho - margen_izq - margen_der
    bar_w = area_ancho / 6
    area_alto = alto - margen_sup - margen_inf

    for i in range(1, 7):
        altura = (frecuencias_abs[i] / max_frec) * area_alto
        x0 = margen_izq + (i - 1) * bar_w + 8
        x1 = x0 + bar_w - 16
        y1 = alto - margen_inf
        y0 = y1 - altura

        grafica_canvas.create_rectangle(x0, y0, x1, y1, fill="#4f81bd", outline="#2c3e50")
        grafica_canvas.create_text((x0 + x1) / 2, y0 - 10, text=f"{frecuencias_abs[i]}", font=("Arial", 9))
        grafica_canvas.create_text((x0 + x1) / 2, y1 + 12, text=str(i), font=("Arial", 10))
        grafica_canvas.create_text((x0 + x1) / 2, y1 + 28, text=f"{frecuencias_rel[i]:.2f}", font=("Arial", 8), fill="#2f4f4f")


def on_toggle_checklist():
    actualizar_estadisticas()


def on_cambio_cantidad(*_):
    estado_var.set(f"Cantidad de dados seleccionada: {cantidad_dados_var.get()}")


ventana = tk.Tk()
ventana.title("Simulador de dados (1 a 6)")
ventana.geometry("980x700")
ventana.resizable(False, False)

historial_tiradas = []
resultados_individuales = []

titulo = tk.Label(ventana, text="Simulador de dados con estadísticas", font=("Arial", 18, "bold"))
titulo.pack(pady=(10, 5))

principal = tk.Frame(ventana)
principal.pack(fill="both", expand=True, padx=12, pady=8)

panel_control = tk.Frame(principal)
panel_control.grid(row=0, column=0, sticky="nw")

selector_frame = tk.LabelFrame(panel_control, text="Configuración", padx=10, pady=8)
selector_frame.pack(fill="x", pady=(0, 10))

tk.Label(selector_frame, text="Cantidad de dados:", font=("Arial", 11)).grid(row=0, column=0, sticky="w")
cantidad_dados_var = tk.IntVar(value=1)
cantidad_spin = tk.Spinbox(selector_frame, from_=1, to=6, width=5, textvariable=cantidad_dados_var, font=("Arial", 11))
cantidad_spin.grid(row=0, column=1, padx=(8, 0), sticky="w")

botones_frame = tk.Frame(selector_frame)
botones_frame.grid(row=1, column=0, columnspan=2, pady=(10, 0), sticky="w")

tk.Button(botones_frame, text="Lanzar", width=12, font=("Arial", 11), command=lanzar_dados).grid(row=0, column=0, padx=(0, 6))
tk.Button(botones_frame, text="Reiniciar", width=12, font=("Arial", 11), command=reiniciar).grid(row=0, column=1)

checklist_frame = tk.LabelFrame(panel_control, text="Checklist de resultados (filtro)", padx=10, pady=8)
checklist_frame.pack(fill="x", pady=(0, 10))

checklist_vars = {}
for valor in range(1, 7):
    var = tk.BooleanVar(value=True)
    checklist_vars[valor] = var
    tk.Checkbutton(
        checklist_frame,
        text=str(valor),
        variable=var,
        command=on_toggle_checklist,
        font=("Arial", 11),
    ).grid(row=0, column=valor - 1, padx=4, sticky="w")

panel_dados = tk.LabelFrame(panel_control, text="Última tirada", padx=10, pady=8)
panel_dados.pack(fill="x")

dados_canvas = []
dados_labels = []
for i in range(6):
    cont = tk.Frame(panel_dados)
    cont.grid(row=i // 3, column=i % 3, padx=6, pady=6)
    c = tk.Canvas(cont, width=100, height=100, bg="#f8f8f8", highlightthickness=1, highlightbackground="#d3d3d3")
    c.pack()
    lbl = tk.Label(cont, text=f"Dado {i + 1}: -", font=("Arial", 10))
    lbl.pack(pady=(3, 0))
    dibujar_dado(c, 1)
    dados_canvas.append(c)
    dados_labels.append(lbl)

panel_derecho = tk.Frame(principal)
panel_derecho.grid(row=0, column=1, padx=(14, 0), sticky="n")

stats_frame = tk.LabelFrame(panel_derecho, text="Estadísticas", padx=10, pady=8)
stats_frame.pack(fill="x")

media_var = tk.StringVar(value="Media (filtrada): -")
moda_var = tk.StringVar(value="Moda (filtrada): -")
frecuencia_var = tk.StringVar(value="Frecuencia absoluta: 1:0  2:0  3:0  4:0  5:0  6:0")
relativa_var = tk.StringVar(value="Frecuencia relativa: 1:0.00  2:0.00  3:0.00  4:0.00  5:0.00  6:0.00")
estado_var = tk.StringVar(value="Listo para lanzar")
cantidad_dados_var.trace_add("write", on_cambio_cantidad)

tk.Label(stats_frame, textvariable=media_var, anchor="w", font=("Arial", 11)).pack(fill="x", pady=2)
tk.Label(stats_frame, textvariable=moda_var, anchor="w", font=("Arial", 11)).pack(fill="x", pady=2)
tk.Label(stats_frame, textvariable=frecuencia_var, anchor="w", font=("Arial", 11), wraplength=520, justify="left").pack(fill="x", pady=2)
tk.Label(stats_frame, textvariable=relativa_var, anchor="w", font=("Arial", 11), wraplength=520, justify="left").pack(fill="x", pady=2)
tk.Label(stats_frame, textvariable=estado_var, anchor="w", font=("Arial", 10, "italic"), fg="#2f4f4f").pack(fill="x", pady=(4, 0))

grafica_frame = tk.LabelFrame(panel_derecho, text="Gráfica", padx=8, pady=8)
grafica_frame.pack(pady=(10, 0), fill="x")

grafica_canvas = tk.Canvas(grafica_frame, width=530, height=250, bg="#ffffff", highlightthickness=1, highlightbackground="#cccccc")
grafica_canvas.pack()

historial_frame = tk.LabelFrame(panel_derecho, text="Historial de tiradas", padx=8, pady=8)
historial_frame.pack(pady=(10, 0), fill="both", expand=True)

historial_listbox = tk.Listbox(historial_frame, width=78, height=12, font=("Consolas", 10))
historial_scroll = tk.Scrollbar(historial_frame, orient="vertical", command=historial_listbox.yview)
historial_listbox.config(yscrollcommand=historial_scroll.set)
historial_listbox.pack(side="left", fill="both", expand=True)
historial_scroll.pack(side="right", fill="y")

actualizar_estadisticas()
ventana.mainloop()
