import tkinter as tk
import ejercicio1
import ejercicio2
import ejercicio3
import ejercicio4
import ejercicio5
import ejercicio6
import ejercicio7
import ejercicio8
import ejercicio9
import ejercicio10 

def abrir():
    ventana = tk.Tk()
    ventana.title("Menú Principal")

    tk.Label(ventana, text="Menu principal").grid(
        row=0, column=0, columnspan=2, padx=20, pady=10
    )

    tk.Button(ventana, text="1. Sueldos", command=ejercicio1.ejecutar).grid(row=1, column=0, padx=10, pady=5)
    tk.Button(ventana, text="2. Parque", command=ejercicio2.ejecutar).grid(row=1, column=1, padx=10, pady=5)
    tk.Button(ventana, text="3. Descuentos", command=ejercicio3.ejecutar).grid(row=2, column=0, padx=10, pady=5)
    tk.Button(ventana, text="4. Val < 10", command=ejercicio4.ejecutar).grid(row=2, column=1, padx=10, pady=5)
    tk.Button(ventana, text="5. Val Rango", command=ejercicio5.ejecutar).grid(row=3, column=0, padx=10, pady=5)
    tk.Button(ventana, text="6. Historial Val", command=ejercicio6.ejecutar).grid(row=3, column=1, padx=10, pady=5)
    tk.Button(ventana, text="7. Suma N", command=ejercicio7.ejecutar).grid(row=4, column=0, padx=10, pady=5)
    tk.Button(ventana, text="8. Suma Acum", command=ejercicio8.ejecutar).grid(row=4, column=1, padx=10, pady=5)
    tk.Button(ventana, text="9. Suma > 100", command=ejercicio9.ejecutar).grid(row=5, column=0, padx=10, pady=5)
    tk.Button(ventana, text="10. Trabajadores", command=ejercicio10.ejecutar).grid(row=5, column=1, padx=10, pady=5)

    tk.Button(ventana, text="Salir", command=ventana.destroy).grid(
        row=6, column=0, columnspan=2, pady=10
    )

    ventana.mainloop() 

USUARIO_VALIDO = "admin"
CONTRASENA_VALIDA = "1234"

def login():
    user = entry_user.get()
    pwd = entry_pass.get()

    if user == USUARIO_VALIDO and pwd == CONTRASENA_VALIDA:
        root.destroy()
        abrir()
    else:
        lbl_msg.config(text="Usuario o contraseña incorrectos")

root = tk.Tk()
root.title("Login")

tk.Label(root, text="Usuario").grid(row=0, column=0, padx=10, pady=5)
entry_user = tk.Entry(root)
entry_user.grid(row=0, column=1, padx=10, pady=5)

tk.Label(root, text="Contraseña").grid(row=1, column=0, padx=10, pady=5)
entry_pass = tk.Entry(root, show="*")
entry_pass.grid(row=1, column=1, padx=10, pady=5)

tk.Button(root, text="Ingresar", command=login).grid(row=2, column=0, columnspan=2, pady=10)

lbl_msg = tk.Label(root, text="", fg="red")
lbl_msg.grid(row=3, column=0, columnspan=2)

root.bind("<Return>", lambda e: login())

root.mainloop()