from tkinter import *

# -------------------
# Variables Globales
# -------------------
BASE = 200
ALTURA = 200

# -------------------
# Ventana Principal
# -------------------
ventana_principal = Tk()
ventana_principal.title("Graficas  2D")
ventana_principal.resizable(False, False)
ventana_principal.geometry("700x700")
ventana_principal.config(bg="white")



c= Canvas(ventana_principal, width=BASE, height=ALTURA)
c.config(bg="black")
c.place(x=200, y=250)

circulo_1 = c.create_oval(0,ALTURA/2-50, BASE/2+50,ALTURA/2+50, fill="red",)



ventana_principal.mainloop()