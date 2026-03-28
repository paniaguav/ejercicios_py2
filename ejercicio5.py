import tkinter as tk
from tkinter import messagebox

def ejecutar():
    v = tk.Toplevel()
    v.title("5. Rango (0, 20)")
    
    tk.Label(v, text="Número entre 0 y 20:").grid(row=0, column=0, padx=5, pady=5)
    e_num = tk.Entry(v)
    e_num.grid(row=0, column=1, padx=5, pady=5)

    def esta_en_rango(num):
        return 0 < num < 20 

    def validar():
        try:
            n = int(e_num.get())
            if esta_en_rango(n): 
                messagebox.showinfo("Éxito", f"Número válido: {n}")
            else:
                messagebox.showerror("Error", "Debe estar entre 0 y 20")
                e_num.delete(0, tk.END)
        except ValueError:
            messagebox.showerror("Error", "Debe ser un número entero")

    tk.Button(v, text="Validar", command=validar).grid(row=1, column=0, columnspan=2, pady=10)