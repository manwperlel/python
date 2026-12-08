import tkinter
import tkinter as tk

window = tkinter.Tk()
window.title("cambiar de color")
window.geometry("1200x900")

tono = 0
tono_cambiar = "#000000"

canvas = tk.Canvas(window, width = 200, height = 200, bg = "white")

canvas.create_rectangle(20, 40 , 160, 180, fill= tono_cambiar, width = 4, tags= "cuadro")


def cambiar_color():

    global tono_cambiar
    global tono

    tono = tono + 1

    
    if tono == 1:
        tono_cambiar = "#FF0000"
    elif tono == 2:
        tono_cambiar = "#FFC400"
    elif tono == 3:
        tono_cambiar = "#15FF00"
    elif tono == 4:
        tono_cambiar = "#00FFE1"
    elif tono == 5:
        tono_cambiar = "#0040FF"
    elif tono == 6:
        tono = 0

    if tono == 0:
            tono_cambiar = "#000000"

    canvas.delete("cuadro")
    canvas.create_rectangle(20, 40 , 160, 180, fill= tono_cambiar, width = 4, tags= "cuadro")
    

    print(tono)





canvas.pack()


def color():
    cambiar_color()



button = tkinter.Button(window, text = "color", command = color)
button.pack()

window.mainloop()