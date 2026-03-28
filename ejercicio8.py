import tkinter as tk
from tkinter import messagebox

numeros_ingresados = []

def ejecutar():
    v = tk.Toplevel()
    v.title("8. Suma Acumulativa")
    
    tk.Label(v, text="Número (0 para detener):").grid(row=0, column=0, padx=5, pady=5)
    e_num = tk.Entry(v)
    e_num.grid(row=0, column=1, padx=5, pady=5)
    
    lbl_suma = tk.Label(v, text="Suma actual: 0")
    lbl_suma.grid(row=1, column=0, columnspan=2)

    def agregar():
        try:
            n = float(e_num.get())
            
            if n == 0:
                cantidad = len(numeros_ingresados)
                total = sum(numeros_ingresados)
                msg = f"Lista: {numeros_ingresados}\nCantidad de números: {cantidad}\nSuma total: {total}"
                messagebox.showinfo("Fin del proceso", msg)
                
                numeros_ingresados.clear()
                lbl_suma.config(text="Suma actual: 0")
            else:
                numeros_ingresados.append(n)
                lbl_suma.config(text=f"Suma actual: {sum(numeros_ingresados)}")
                e_num.delete(0, tk.END)
                
        except ValueError:
            messagebox.showerror("Error", "Ingrese un número válido")

    tk.Button(v, text="Agregar número", command=agregar).grid(row=2, column=0, columnspan=2, pady=10)