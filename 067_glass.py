import tkinter
import tkinter as tk


window = tkinter.Tk()
window.title("glass")
window.geometry("1200x900")

full_glass = 180

canvas = tk.Canvas(window, width = 200, height = 200, bg = "white")

canvas.pack()



canvas.create_line(20,20,20,180, fill = "#000000", width=4)
canvas.create_line(160,20,160,180, fill = "#000000", width=4)
canvas.create_line(20,180,160,180, fill = "#000000", width=4)



class glass:
    def __init__(self, maximum_quantity = 100):
        self.liquid_quantity = 0        
        self.maximum_quantity = maximum_quantity


    def fill(self):

        global full_glass

        self.liquid_quantity = self.liquid_quantity + 10
        full_glass = full_glass - 14

        canvas.delete("liquid")
        canvas.create_rectangle(20, full_glass, 160, 180, fill="#00A7E9", width = 4, tags= "liquid")

        print(full_glass)


        if self.liquid_quantity > self.maximum_quantity:
            self.liquid_quantity = self.liquid_quantity - 10
            full_glass = full_glass + 14


    def empty(self):
        global full_glass

        full_glass = 180

        self.liquid_quantity = 0

        canvas.delete("liquid")

        print(full_glass)
        

my_glass = glass()


def text():
    my_glass.fill()
    print(my_glass.liquid_quantity)


def empty_the_glass():
    my_glass.empty()


button = tkinter.Button(window, text = "fill", command = text)
button.pack()

button = tkinter.Button(window, text = "empty", command = empty_the_glass)
button.pack()


window.mainloop()