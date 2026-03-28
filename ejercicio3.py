import tkinter as tk
from tkinter import messagebox

lista_ventas = []

def ejecutar():
    v = tk.Toplevel()
    v.title("3. Descuentos Tienda")
    
    tk.Label(v, text="Nombre del cliente:").grid(row=0, column=0, padx=5, pady=5)
    e_nom = tk.Entry(v)
    e_nom.grid(row=0, column=1, padx=5, pady=5)
    
    tk.Label(v, text="Mes de compra:").grid(row=1, column=0, padx=5, pady=5)
    e_mes = tk.Entry(v)
    e_mes.grid(row=1, column=1, padx=5, pady=5)
    
    tk.Label(v, text="Importe:").grid(row=2, column=0, padx=5, pady=5)
    e_imp = tk.Entry(v)
    e_imp.grid(row=2, column=1, padx=5, pady=5)

    def calcular():
        mes = e_mes.get().lower() 
        try:
            imp = float(e_imp.get())
            
            if mes == "octubre": desc = 0.15
            elif mes == "diciembre": desc = 0.20
            elif mes == "julio": desc = 0.10
            else: desc = 0 
                
            final = imp - (imp * desc)
            lista_ventas.append(final) 
            messagebox.showinfo("Total", f"Total a pagar: ${final:.2f}")
        except ValueError:
            messagebox.showerror("Error", "Ingrese un importe numérico válido")

    def ver_dia():
        messagebox.showinfo("Total Vendido", f"Total del día: ${sum(lista_ventas):.2f}")

    tk.Button(v, text="Calcular", command=calcular).grid(row=3, column=0, columnspan=2, pady=5)
    tk.Button(v, text="Total del Día", command=ver_dia).grid(row=4, column=0, columnspan=2, pady=5)