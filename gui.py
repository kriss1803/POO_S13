import tkinter as tk
from tkinter import messagebox

class AplicacionGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Aplicación GUI Básica con Tkinter")
        self.root.geometry("400x300")

        # Etiqueta
        self.label = tk.Label(root, text="Ingrese un dato:")
        self.label.pack(pady=5)

        # Campo de texto
        self.entry = tk.Entry(root, width=40)
        self.entry.pack(pady=5)

        # Botón Agregar
        self.btn_agregar = tk.Button(root, text="Agregar", command=self.agregar_dato)
        self.btn_agregar.pack(pady=5)

        # Lista para mostrar datos
        self.lista = tk.Listbox(root, width=50, height=10)
        self.lista.pack(pady=10)

        # Botón Limpiar
        self.btn_limpiar = tk.Button(root, text="Limpiar", command=self.limpiar_lista)
        self.btn_limpiar.pack(pady=5)

    def agregar_dato(self):
        dato = self.entry.get()
        if dato:
            self.lista.insert(tk.END, dato)
            self.entry.delete(0, tk.END)
        else:
            messagebox.showwarning("Error", "Debe ingresar un dato antes de agregar.")

    def limpiar_lista(self):
        seleccion = self.lista.curselection()
        if seleccion:
            # Elimina solo el dato seleccionado
            for index in reversed(seleccion):
                self.lista.delete(index)
        else:
            # Si no hay selección, limpia toda la lista
            self.lista.delete(0, tk.END)

# Programa principal
if __name__ == "__main__":
    root = tk.Tk()
    app = AplicacionGUI(root)
    root.mainloop()
