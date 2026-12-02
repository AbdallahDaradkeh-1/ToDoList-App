from tkinter import *

window = Tk()

def clicked():
  my_label.configure(text=radvar.get())

window.geometry("400x400")

radvar = StringVar()

radio1 = Radiobutton(window, value="Papparoni", variable=radvar, text="Papparoni", command=clicked)
radio1.pack(pady = (40, 10))

radio2 = Radiobutton(window, value="Cheese", variable=radvar, text="Cheese", command=clicked)
radio2.pack(pady = (40, 10))

radio3 = Radiobutton(window, value="Mashroom", variable=radvar, text="Mashroom", command=clicked)
radio3.pack(pady = (40, 10))

my_label = Label(window, text="", font=("Helvetica", 18))

my_label.pack(pady=10)

radvar.set("Papparoni")


window.mainloop()