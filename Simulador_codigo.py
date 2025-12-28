import tkinter as tk
from tkinter import ttk
import math
import random

RYDBERG = 1.097373e7       # 1/m
H = 6.626e-34              # J*s
C = 3e8                    # m/s
EV_J = 1.602e-19           # J
A0 = 5.29e-11              # m (radio de Bohr)

def energia_n(n):
    return -13.6 / (n ** 2)

def radio_bohr(n):
    return A0 * n * n

def longitud_onda(n1, n2):
    if n1 == n2:
        return None
    inv_lambda = RYDBERG * abs(1/n1**2 - 1/n2**2)
    return 1 / inv_lambda

def generar_puntos_orbital(n, l, m, cantidad=300):
    puntos = []
    for _ in range(cantidad):
        r = random.random() * (n ** 2) * 20
        ang = random.random() * 2 * math.pi
        x = r * math.cos(ang)
        y = r * math.sin(ang)
        x /= (1 + l)
        y /= (1 + abs(m))
        puntos.append((x, y))
    return puntos

class HydrogenSimulator:

    def __init__(self, root):
        self.root = root
        root.title("Átomo de Hidrógeno - Transiciones Cuánticas")
        root.resizable(False, False)

        self.canvas = tk.Canvas(root, width=500, height=500, bg="black")
        self.canvas.grid(row=0, column=0, rowspan=20)

        # Variables
        self.n = tk.IntVar(value=1)
        self.l = tk.IntVar(value=0)
        self.m = tk.IntVar(value=0)
        self.lbl_n = ttk.Label(root, text="Valor: 1")
        self.lbl_l = ttk.Label(root, text="Valor: 0")
        self.lbl_m = ttk.Label(root, text="Valor: 0")
        self.lbl_ni = ttk.Label(root, text="Valor: 1")
        self.lbl_nf = ttk.Label(root, text="Valor: 2")
        self.ni = tk.IntVar(value=1)
        self.nf = tk.IntVar(value=2)

        # --- SLIDERS DE ORBITAL ---
        ttk.Label(root, text="Numero cuantico principal n", font=("Arial", 11, "bold")).grid(row=0, column=1)
        ttk.Scale(root, from_=1, to=10, variable=self.n, command=lambda e: self.actualizar()).grid(row=1, column=1)
        self.lbl_n.grid(row=1, column=2)

        ttk.Label(root, text="Numero cuantico orbital l", font=("Arial", 11, "bold")).grid(row=2, column=1)
        ttk.Scale(root, from_=0, to=10, variable=self.l, command=lambda e: self.actualizar()).grid(row=3, column=1)
        self.lbl_l.grid(row=3, column=2)

        ttk.Label(root, text="Numero cuantico orbital magnetico m", font=("Arial", 11, "bold")).grid(row=4, column=1)
        ttk.Scale(root, from_=-4, to=10, variable=self.m, command=lambda e: self.actualizar()).grid(row=5, column=1)
        self.lbl_m.grid(row=5, column=2)

        # --- SLIDERS DE TRANSICIÓN ---
        ttk.Label(root, text="Nivel inicial n1", font=("Arial", 11, "bold")).grid(row=6, column=1)
        ttk.Scale(root, from_=1, to=8, variable=self.ni, command=lambda e: self.actualizar()).grid(row=7, column=1)
        self.lbl_ni.grid(row=7, column=2)

        ttk.Label(root, text="Nivel final n2", font=("Arial", 11, "bold")).grid(row=8, column=1)
        ttk.Scale(root, from_=1, to=8, variable=self.nf, command=lambda e: self.actualizar()).grid(row=9, column=1)
        self.lbl_nf.grid(row=9, column=2)

        # Etiquetas de resultados
        self.texto_resultado = tk.Text(root, width=40, height=12, wrap="word")
        self.texto_resultado.grid(row=10, column=1, pady=20)

        self.actualizar()

    def actualizar(self):
        n = max(1, int(self.n.get()))
        l = max(0, min(int(self.l.get()), n - 1))
        m = max(-l, min(int(self.m.get()), l))
        self.lbl_n.config(text=f"Valor: {n}")
        self.lbl_l.config(text=f"Valor: {l}")
        self.lbl_m.config(text=f"Valor: {m}")
        self.lbl_ni.config(text=f"Valor: {int(self.ni.get())}")
        self.lbl_nf.config(text=f"Valor: {int(self.nf.get())}")

        self.l.set(l)
        self.m.set(m)

        self.dibujar_orbital(n, l, m)
        self.mostrar_transicion()

    def dibujar_orbital(self, n, l, m):
        self.canvas.delete("all")
        puntos = generar_puntos_orbital(n, l, m)

        cx, cy = 250, 250
        for x, y in puntos:
            self.canvas.create_oval(cx+x, cy+y, cx+x+2, cy+y+2,
                                    fill="cyan", outline="")
        self.canvas.create_oval(cx-8, cy-8, cx+8, cy+8, fill="yellow")

    def mostrar_transicion(self):
        n1 = int(self.ni.get())
        n2 = int(self.nf.get())

        E1 = energia_n(n1)
        E2 = energia_n(n2)
        dE = E2 - E1  # eV

        tipo = "Emisión" if dE < 0 else "Absorción" if dE > 0 else "Sin transición"

        lam = longitud_onda(n1, n2)
        if lam:
            frecuencia = C / lam
            energia_J = (abs(dE) * EV_J)
        else:
            frecuencia = None
            energia_J = None

        r1 = radio_bohr(n1)
        r2 = radio_bohr(n2)

        texto = f"""
TRANSICIÓN CUÁNTICA
n₁ = {n1} → n₂ = {n2}
Tipo: {tipo}

E₁ = {E1:.3f} eV
E₂ = {E2:.3f} eV
ΔE = {dE:.3f} eV

Radio r₁ = {r1:.2e} m
Radio r₂ = {r2:.2e} m
"""

        if lam:
            texto += f"""
Longitud de onda λ = {lam:.2e} m
Frecuencia ν = {frecuencia:.2e} Hz
Energia del fotón = {energia_J:.2e} J
"""

        self.texto_resultado.delete("1.0", tk.END)
        self.texto_resultado.insert(tk.END, texto)


if __name__ == "__main__":
    root = tk.Tk()
    app = HydrogenSimulator(root)
    root.mainloop()
