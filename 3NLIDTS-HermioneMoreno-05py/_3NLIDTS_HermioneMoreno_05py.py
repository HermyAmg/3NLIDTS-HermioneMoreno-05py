import tkinter as tk
from tkinter import messagebox
import re

# Funciones de validacion
def es_entero_valido(valor):
    try:
        int(valor)
        return True
    except ValueError:
        return False

def es_decimal_valido(valor):
    try:
        float(valor)
        return True
    except ValueError:
        return False

def es_entero_valido_de_10_digitos(valor):
    return valor.isdigit() and len(valor) == 10

def es_texto_valido(valor):
    return bool(re.match("^[a-zA-Z\s]+$", valor))

def es_email_valido(valor):
    return bool(re.match(r'^[\w\.-]+@[\w\.-]+\.\w+$', valor))

# Funcion para limpiar los campos
def limpiar_campos():
    entry_nombres.delete(0, tk.END)
    entry_apellidos.delete(0, tk.END)
    entry_edad.delete(0, tk.END)
    entry_estatura.delete(0, tk.END)
    entry_telefono.delete(0, tk.END)
    entry_email.delete(0, tk.END)
    var_genero.set("")

# Funcion para guardar los datos
def guardar_datos():
    nombres = entry_nombres.get()
    apellidos = entry_apellidos.get()
    edad = entry_edad.get()
    estatura = entry_estatura.get()
    telefono = entry_telefono.get()
    email = entry_email.get()
    genero = var_genero.get()

    # Validaciones
    if not (nombres and apellidos and edad and estatura and telefono and email and genero):
        messagebox.showerror("Error", "Todos los campos son obligatorios.")
        return
    if not es_texto_valido(nombres) or not es_texto_valido(apellidos):
        messagebox.showerror("Error", "Nombres y apellidos deben contener solo letras.")
        return
    if not es_entero_valido(edad):
        messagebox.showerror("Error", "Edad debe ser un numero entero.")
        return
    if not es_decimal_valido(estatura):
        messagebox.showerror("Error", "Estatura debe ser un numero decimal.")
        return
    if not es_entero_valido_de_10_digitos(telefono):
        messagebox.showerror("Error", "Telefono debe tener 10 digitos.")
        return
    if not es_email_valido(email):
        messagebox.showerror("Error", "Email no tiene un formato valido.")
        return

    # Guardar en archivo
    with open("datos.txt", "a") as archivo:
        archivo.write(f"{nombres},{apellidos},{edad},{estatura},{telefono},{email},{genero}\n")

    messagebox.showinfo("Exito", "Datos guardados correctamente.")
    limpiar_campos()

# Crear ventana principal
ventana = tk.Tk()
ventana.title("Formulario")

# Campos de entrada
label_nombres = tk.Label(ventana, text="Nombres:")
label_nombres.pack()
entry_nombres = tk.Entry(ventana)
entry_nombres.pack()

label_apellidos = tk.Label(ventana, text="Apellidos:")
label_apellidos.pack()
entry_apellidos = tk.Entry(ventana)
entry_apellidos.pack()

label_edad = tk.Label(ventana, text="Edad:")
label_edad.pack()
entry_edad = tk.Entry(ventana)
entry_edad.pack()

label_estatura = tk.Label(ventana, text="Estatura (cm):")
label_estatura.pack()
entry_estatura = tk.Entry(ventana)
entry_estatura.pack()

label_telefono = tk.Label(ventana, text="Telefono:")
label_telefono.pack()
entry_telefono = tk.Entry(ventana)
entry_telefono.pack()

label_email = tk.Label(ventana, text="Email:")
label_email.pack()
entry_email = tk.Entry(ventana)
entry_email.pack()

# Genero con RadioButtons
var_genero = tk.StringVar()

label_genero = tk.Label(ventana, text="Genero:")
label_genero.pack()

rb_hombre = tk.Radiobutton(ventana, text="Hombre", variable=var_genero, value="Hombre")
rb_hombre.pack()
rb_mujer = tk.Radiobutton(ventana, text="Mujer", variable=var_genero, value="Mujer")
rb_mujer.pack()

# Botones
btn_guardar = tk.Button(ventana, text="Guardar", command=guardar_datos)
btn_guardar.pack()

btn_limpiar = tk.Button(ventana, text="Limpiar", command=limpiar_campos)
btn_limpiar.pack()

# Ejecutar la aplicacion
ventana.mainloop()
