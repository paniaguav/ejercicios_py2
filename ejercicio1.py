import tkinter as tk
from tkinter import messagebox

lista_trabajadores = []

def ejecutar():
    v = tk.Toplevel()
    v.title("1. Aumento Sueldos")
    
    tk.Label(v, text="Nombre:").grid(row=0, column=0, padx=5, pady=5)
    e_nom = tk.Entry(v)
    e_nom.grid(row=0, column=1, padx=5, pady=5)
    
    tk.Label(v, text="Sueldo:").grid(row=1, column=0, padx=5, pady=5)
    e_sue = tk.Entry(v)
    e_sue.grid(row=1, column=1, padx=5, pady=5)

    def calcular():
        nom = e_nom.get()
        try:
            sue = float(e_sue.get())
            if sue < 4000: aumento = 0.15
            elif 4000 <= sue <= 7000: aumento = 0.10
            else: aumento = 0.08
            
            nuevo = sue + (sue * aumento)
            lista_trabajadores.append(f"{nom}: ${nuevo:.2f}")
            messagebox.showinfo("Resultado", f"Nuevo sueldo: ${nuevo:.2f}")
        except ValueError:
            messagebox.showerror("Error", "Ingrese un sueldo numérico válido")

    def historial():
        texto = "\n".join(lista_trabajadores) if lista_trabajadores else "Sin registros"
        messagebox.showinfo("Historial", texto)

    tk.Button(v, text="Calcular", command=calcular).grid(row=2, column=0, pady=10)
    tk.Button(v, text="Historial", command=historial).grid(row=2, column=1, pady=10)