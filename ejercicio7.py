import tkinter as tk
from tkinter import messagebox

def ejecutar():
    v = tk.Toplevel()
    v.title("7. Suma N Enteros")
    
    tk.Label(v, text="Ingrese límite N:").grid(row=0, column=0, padx=5, pady=5)
    e_num = tk.Entry(v)
    e_num.grid(row=0, column=1, padx=5, pady=5)

    def calcular():
        try:
            n = int(e_num.get())
            if n <= 0:
                messagebox.showerror("Error", "El número debe ser positivo y mayor a cero")
                return
            
            secuencia = list(range(1, n + 1))
            suma = sum(secuencia) 
            
            messagebox.showinfo("Resultado", f"Secuencia sumada: {secuencia}\nSuma total: {suma}")
        except ValueError:
            messagebox.showerror("Error", "Solo números enteros")

    tk.Button(v, text="Calcular", command=calcular).grid(row=1, column=0, columnspan=2, pady=10)