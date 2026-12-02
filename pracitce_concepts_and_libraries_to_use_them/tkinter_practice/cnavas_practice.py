from tkinter import *
from tkinter import ttk

root = Tk()

root.pack_propagate(False)
main_canvas = Canvas(root, height=1000, width=100, background="white")
main_canvas.pack_propagate(False)
main_canvas.grid()

entry = Entry(main_canvas)
entry.grid()


root.mainloop()