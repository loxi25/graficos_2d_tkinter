from tkinter import *

#variables globales
BASE = 460
ALTURA = 460

# ventana pricipal
ventana_principal = Tk()
ventana_principal.title("tren")
ventana_principal.resizable(False,False)
ventana_principal.geometry("500x500")
ventana_principal.config(bg="white")


# Frame de graficación
frame_graficacion = Frame(ventana_principal)
frame_graficacion.config(bg="green",width=480,height=480)
frame_graficacion.place(x=10,y=10)

#lienzo de graficacion
c =Canvas(frame_graficacion,width=BASE,height=ALTURA)
c.config(bg="black")
c.place(x=10,y=10)

u = c.create_oval(120,300,30,200, fill = "gray")
a = c.create_rectangle(80,300,300,200,fill="gray", outline="gray")
e = c.create_rectangle(180,130,290,200,fill="red")
i = c.create_rectangle(171,100,300,130,fill="blue")
o = c.create_rectangle(182,80,290,100,fill="white")
p = c.create_oval(120,350,30,280, fill = "red")
n = c.create_oval(120,350,0,280, fill = "yellow")
y= c.create_oval(120,350,30,280, fill = "gray")



texto_1 = c.create_text(190,250,anchor="center", text="oscar sanchez", font=("Arial", 25, "bold"), fill="blue" , activefill="yellow")

#desplegar ventana pricipal
ventana_principal.mainloop()