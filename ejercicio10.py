import tkinter as tk
from tkinter import messagebox

lista_trabajadores = []

def ejecutar():
    v = tk.Toplevel()
    v.title("10. Pago Trabajadores")
    
    tk.Label(v, text="Nombre:").grid(row=0, column=0, padx=5, pady=5)
    e_nom = tk.Entry(v)
    e_nom.grid(row=0, column=1, padx=5, pady=5)
    
    tk.Label(v, text="Hrs Normales:").grid(row=1, column=0, padx=5, pady=5)
    e_hn = tk.Entry(v)
    e_hn.grid(row=1, column=1, padx=5, pady=5)
    
    tk.Label(v, text="Pago x Hora:").grid(row=2, column=0, padx=5, pady=5)
    e_ph = tk.Entry(v)
    e_ph.grid(row=2, column=1, padx=5, pady=5)
    
    tk.Label(v, text="Hrs Extras:").grid(row=3, column=0, padx=5, pady=5)
    e_he = tk.Entry(v)
    e_he.grid(row=3, column=1, padx=5, pady=5)
    
    tk.Label(v, text="N° Hijos:").grid(row=4, column=0, padx=5, pady=5)
    e_hij = tk.Entry(v)
    e_hij.grid(row=4, column=1, padx=5, pady=5)

    def calcular():
        nom = e_nom.get()
        try:
            hn = float(e_hn.get())
            ph = float(e_ph.get())
            he = float(e_he.get())
            hij = int(e_hij.get())
            
            pago_n = hn * ph
            pago_e = he * (ph * 1.5) 
            bono = hij * 0.5
            total = pago_n + pago_e + bono
            
            lista_trabajadores.append(f"{nom} - Total pagado: ${total:.2f}")
            messagebox.showinfo("Pago", f"Pago total de {nom}: ${total:.2f}")
        except ValueError:
            messagebox.showerror("Error", "Asegúrese de ingresar solo números en los campos correspondientes.")

    def reporte():
        texto = "\n".join(lista_trabajadores) if lista_trabajadores else "No hay trabajadores registrados"
        messagebox.showinfo("Reporte de Pagos", texto)

    tk.Button(v, text="Calcular", command=calcular).grid(row=5, column=0, pady=10)
    tk.Button(v, text="Ver Reporte", command=reporte).grid(row=5, column=1, pady=10)