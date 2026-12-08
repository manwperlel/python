import tkinter
import tkinter as tk

window = tkinter.Tk()
window.title("interruptor")
window.geometry("1200x900")

interruptor_1 = 0

texto_interruptor_1 = "prender"

interruptor_2 = 1

texto_interruptor_2 = "apagar"

interruptor_3 = 0

texto_interruptor_3 = "prender"



def cambiar_color_1():


    global interruptor_1
    global texto_interruptor_1
    global texto_interruptor_2
    global texto_interruptor_3
    global button



    canvas_1.delete("cuadro_1")

    interruptor_1 = interruptor_1 + 1

    if interruptor_1 == 2:
        interruptor_1 = 0

    if interruptor_1 == 0:

        canvas_1.create_rectangle(20, 20 , 160, 140, fill= "#FF0000", width = 4, tags= "cuadro_1")
        texto_interruptor_1 = "prender"



    elif interruptor_1 == 1:

        canvas_1.create_rectangle(20, 20 , 160, 140, fill= "#00FF44", width = 4, tags= "cuadro_1")
        texto_interruptor_1 = "apagar "


    button.config(text=texto_interruptor_1)
    print(interruptor_1)

    if interruptor_2 == 1 and interruptor_3 == 1:
            cambiar_color_3()
            cambiar_color_2()


def cambiar_color_2():

    global interruptor_2
    global texto_interruptor_2
    global  interruptor_3
    global interruptor_1


    canvas_2.delete("cuadro_2")

    interruptor_2 = interruptor_2 + 1
    

    if interruptor_2 == 2:
        interruptor_2 = 0

    if interruptor_2 == 0:

        canvas_2.create_rectangle(20, 20 , 160, 140, fill= "#FF0000", width = 4, tags= "cuadro_2")
        texto_interruptor_2 = "prender"



    elif interruptor_2 == 1:

        canvas_2.create_rectangle(20, 20 , 160, 140, fill= "#00FF44", width = 4, tags= "cuadro_2")
        texto_interruptor_2 = "apagar "


    if interruptor_1 == 1 and interruptor_3 == 1:
        cambiar_color_3()
        cambiar_color_1()


    button_2.config(text=texto_interruptor_2)
    print(interruptor_2)


def cambiar_color_3():

    global interruptor_3
    global texto_interruptor_3
    global interruptor_2



    canvas_3.delete("cuadro_3")

    interruptor_3 = interruptor_3 + 1

    if interruptor_3 == 2:
        interruptor_3 = 0

    if interruptor_3 == 0:

        canvas_3.create_rectangle(20, 20 , 160, 140, fill= "#FF0000", width = 4, tags= "cuadro_3")
        texto_interruptor_3 = "prender"



    elif interruptor_3 == 1:

        canvas_3.create_rectangle(20, 20 , 160, 140, fill= "#00FF44", width = 4, tags= "cuadro_3")
        texto_interruptor_3 = "apagar "


    button_3.config(text=texto_interruptor_3)
    print(interruptor_3)


    if interruptor_3 == 1 and interruptor_2 == 1:
        cambiar_color_2()




canvas_1 = tkinter.Canvas(window, width=200, height=160)
canvas_1.pack()
canvas_1.create_rectangle(20, 20, 160, 140, fill="#FF0000", width=4, tags="cuadro_1")

button = tkinter.Button(window, text=texto_interruptor_1, command=cambiar_color_1)
button.pack()

canvas_2 = tkinter.Canvas(window, width=200, height=160)
canvas_2.pack()
canvas_2.create_rectangle(20, 20, 160, 140, fill="#00FF44", width=4, tags="cuadro_2")

button_2 = tkinter.Button(window, text=texto_interruptor_2, command=cambiar_color_2)
button_2.pack()

canvas_3 = tkinter.Canvas(window, width=200, height=160)
canvas_3.pack()
canvas_3.create_rectangle(20, 20, 160, 140, fill="#FF0000", width=4, tags="cuadro_3")

button_3 = tkinter.Button(window, text=texto_interruptor_3, command=cambiar_color_3)
button_3.pack()




window.mainloop()