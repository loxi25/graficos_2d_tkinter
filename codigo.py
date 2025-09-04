from tkinter import *

# -------------------
# Variables Globales
# -------------------
BASE = 460
ALTURA = 220

# -------------------
# Ventana Principal
# -------------------
ventana_principal = Tk()
ventana_principal.title("Graficas  2D")
ventana_principal.resizable(False, False)
ventana_principal.geometry("500x500")
ventana_principal.config(bg="white")

# ---------------------
# Frame de graficacion
# ---------------------
frame_grafication = Frame(ventana_principal)
frame_grafication.config(bg="green", width=480, height=240)
frame_grafication.place(x=10, y=10)

# ---------------------
# Lienzo de graficacion
# ---------------------
c= Canvas(frame_grafication, width=BASE, height=ALTURA)
c.config(bg="black")
c.place(x=10, y=10)

# ----------------------
# Lines rectas
# ----------------------
linea_1= c.create_line(BASE/2, ALTURA/2, BASE, 0, fill="red", width=2)
linea_2= c.create_line(0, 0, BASE/2, ALTURA/2, fill="green", width=5)

# ----------------------
# Dibujar Texto
# ----------------------
texto_1 = c.create_text(BASE/4, ALTURA/4,anchor="center", text="oscar sanchez", font=("Arial", 25, "bold"), fill="blue", activefill="yellow")



# ---------------------
# rectangulos
# ---------------------
rectangulo_1 = c.create_rectangle(BASE/2 , ALTURA/2 , BASE , ALTURA , 
outline="blue")


# ---------------------
# poligonos
# ---------------------
poligono_1 = c.create_polygon(0,0,BASE/2,ALTURA/2,BASE,0,fill="red",outline="red")


# ---------------------
# circulos
# ---------------------
circulo_1 = c.create_oval(BASE/2-50,ALTURA/2-50, BASE/2+50,ALTURA/2+50, fill="orange",)



# ---------------------
# circulos
# ----------------------
arco_1 = c.create_arc(BASE/2-30,ALTURA/2-30,BASE/2+30,ALTURA/2+30 , start=40, extent=270 , fill="black")


# ---------------------
# Frame de controles
# ------------------------
frame_controles = Frame(ventana_principal)
frame_controles.config(bg="black", width=480, height=230)
frame_controles.place(x=10, y=260)

# ----------------------------
# Desplegar ventana principal
# ----------------------------
ventana_principal.mainloop()













ventana_principal.mainloop()
