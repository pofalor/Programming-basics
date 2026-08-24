from tkinter import *
from tkinter import ttk
import time
import _thread


def save_and_run():
    global redLight
    global greenLight
    redLight = int(entry.get())
    greenLight = int(entry1.get())
    global root
    root.destroy()
    _thread.start_new_thread(func1, ())


def func1():
    btn2 = ttk.Button(tk, text="Закрыть программу", command=stopTraficLight)
    btn2.place(x=5, y=190)
    while True:
        oval1 = c.create_oval(150, 50, 250, 150, fill='red', width='3')
        for i in range(redLight, 0, -1):
            x = c.create_text((200, 100), text=i,
                              font=('Courier', 32),
                              fill='white')
            time.sleep(1)
            c.delete(x)
        c.delete(oval1)
        oval2 = c.create_oval(150, 155, 250, 255, fill='yellow', width='3')
        time.sleep(2)
        c.delete(oval2)
        oval3 = c.create_oval(150, 260, 250, 360, fill='green', width='3')
        for i in range(greenLight, 0, -1):
            x = c.create_text((200, 310), text=i, font=('Courier', 32))
            time.sleep(1)
            c.delete(x)
        c.delete(oval3)
        oval2 = c.create_oval(150, 155, 250, 255, fill='yellow', width='3')
        time.sleep(2)
        c.delete(oval2)


def stopTraficLight():
    quit()


root = Tk()
root.title("Длительность")
root.geometry("400x400")

entry = ttk.Entry()
entry.place(x=200, y=10)

entry1 = ttk.Entry()
entry1.place(x=200, y=50)

label = ttk.Label(text="Длительность красного цвета:", font=("Arial", 10))
label.place(x=10, y=10)

label = ttk.Label(text="Длительность зелёного цвета:", font=("Arial", 10))
label.place(x=10, y=50)

btn = ttk.Button(text="Сохранить", command=save_and_run)
btn.place(x=135, y=90)

tk = Tk()
c = Canvas(tk, width=400, height=400, bg='grey80')
c.pack()

rect = c.create_rectangle(130, 30, 270, 372, fill='grey', width='3')

oval1 = c.create_oval(150, 50, 250, 150, fill='grey30', width='3')
oval2 = c.create_oval(150, 155, 250, 255, fill='grey30', width='3')
oval3 = c.create_oval(150, 260, 250, 360, fill='grey30', width='3')

tk.mainloop()
root.mainloop()
