import tkinter as tk
from tkinter import messagebox

lista_parque = []

def ejecutar():
    v = tk.Toplevel()
    v.title("2. Parque de Diversiones")
    
    tk.Label(v, text="Nombre:").grid(row=0, column=0)
    e_nom = tk.Entry(v)
    e_nom.grid(row=0, column=1)
    
    tk.Label(v, text="Edad:").grid(row=1, column=0)
    e_edad = tk.Entry(v)
    e_edad.grid(row=1, column=1)
    
    tk.Label(v, text="Juegos usados:").grid(row=2, column=0)
    e_jue = tk.Entry(v)
    e_jue.grid(row=2, column=1)

    def calcular():
        try:
            edad = int(e_edad.get())
            jue = int(e_jue.get())
            total = jue * 50
            
            if edad < 10: desc = 0.25
            elif 10 <= edad <= 17: desc = 0.10
            else: desc = 0
                
            pago_final = total - (total * desc)
            lista_parque.append(pago_final)
            messagebox.showinfo("Total", f"Debe pagar: ${pago_final:.2f}")
        except ValueError:
            messagebox.showerror("Error", "Ingrese números enteros válidos")

    def recaudado():
        messagebox.showinfo("Recaudado", f"Total del parque: ${sum(lista_parque):.2f}")

    tk.Button(v, text="Calcular", command=calcular).grid(row=3, column=0, pady=10)
    tk.Button(v, text="Ver Recaudado", command=recaudado).grid(row=3, column=1, pady=10)