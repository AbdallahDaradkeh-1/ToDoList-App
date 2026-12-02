from tkinter import *
from tkinter import ttk

root = Tk()

root.geometry("100x100")

choice1 = ttk.Radiobutton(root)
choice2 = ttk.Radiobutton(root)
choice3 = ttk.Radiobutton(root)
choice1.config(text="Milk")
choice1.grid()
choice2.config(text="Egg")
choice2.grid()
choice3.config(text="Banana")
choice3.grid()
root.mainloop()