from tkinter import *


def motion():
    c.move(ball, 1, 0)
    if c.coords(ball)[2] < 700:
        root.after(10, motion)


root = Tk()
c = Canvas(root, width=700, height=300,
           bg="white")
c.pack()
ball = c.create_oval(0, 100, 40, 140,
                     fill='green')
motion()
root.mainloop()
