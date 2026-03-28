import tkinter as tk
from tkinter import messagebox

lista_numeros = []

def ejecutar():
    v = tk.Toplevel()
    v.title("9. Suma hasta superar 100")
    
    tk.Label(v, text="Ingrese número:").grid(row=0, column=0, padx=5, pady=5)
    e_num = tk.Entry(v)
    e_num.grid(row=0, column=1, padx=5, pady=5)
    
    lbl_suma = tk.Label(v, text="Suma actual: 0")
    lbl_suma.grid(row=1, column=0, columnspan=2)

    def agregar():
        try:
            n = float(e_num.get())
            lista_numeros.append(n)
            suma_actual = sum(lista_numeros) 
            
            lbl_suma.config(text=f"Suma actual: {suma_actual}")
            e_num.delete(0, tk.END)
            
            if suma_actual > 100:
                msg = f"Se superó el límite de 100.\nCantidad de números: {len(lista_numeros)}\nLista: {lista_numeros}\nSuma final: {suma_actual}"
                messagebox.showinfo("Límite alcanzado", msg)
                
                lista_numeros.clear()
                lbl_suma.config(text="Suma actual: 0")
        except ValueError:
            messagebox.showerror("Error", "Ingrese un número válido")

    tk.Button(v, text="Agregar número", command=agregar).grid(row=2, column=0, columnspan=2, pady=10)