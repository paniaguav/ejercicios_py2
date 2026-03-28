import tkinter as tk
from tkinter import messagebox

def ejecutar():
    v = tk.Toplevel()
    v.title("4. Menor que 10")
    
    tk.Label(v, text="Ingrese número:").grid(row=0, column=0, padx=5, pady=5)
    e_num = tk.Entry(v)
    e_num.grid(row=0, column=1, padx=5, pady=5)
    
    lbl_intentos = tk.Label(v, text="Intentos: 0")
    lbl_intentos.grid(row=1, column=0, columnspan=2)
    
    v.intentos = 0 

    def validar():
        v.intentos += 1
        try:
            n = int(e_num.get())
            if n < 10:
                messagebox.showinfo("Éxito", f"Correcto! Número {n} ingresado en {v.intentos} intentos.")
                v.intentos = 0 
            else:
                messagebox.showerror("Error", "El número debe ser menor a 10")
                e_num.delete(0, tk.END) 
        except ValueError:
            messagebox.showerror("Error", "Debe ser un número entero")
        
        lbl_intentos.config(text=f"Intentos: {v.intentos}")

    tk.Button(v, text="Validar", command=validar).grid(row=2, column=0, columnspan=2, pady=10)