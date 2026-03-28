import tkinter as tk
from tkinter import messagebox

lista_intentos = [] 

def ejecutar():
    v = tk.Toplevel()
    v.title("6. Historial de Validaciones")
    
    tk.Label(v, text="Ingrese número (0 al 20):").grid(row=0, column=0, padx=5, pady=5)
    e_num = tk.Entry(v)
    e_num.grid(row=0, column=1, padx=5, pady=5)

    def validar():
        try:
            n = int(e_num.get())
            lista_intentos.append(n) 
            
            if 0 < n < 20:
                incorrectos = len(lista_intentos) - 1 
                msg = f"¡Correcto! Número: {n}\nIntentos fallidos: {incorrectos}"
                messagebox.showinfo("Resumen", msg)
            else:
                messagebox.showerror("Error", "Fuera de rango, intente de nuevo")
                e_num.delete(0, tk.END)
        except ValueError:
            messagebox.showerror("Error", "Solo números enteros")

    def ver_historial():
        messagebox.showinfo("Historial", f"Números ingresados: {lista_intentos}")

    tk.Button(v, text="Validar", command=validar).grid(row=1, column=0, pady=10)
    tk.Button(v, text="Ver Historial", command=ver_historial).grid(row=1, column=1, pady=10)