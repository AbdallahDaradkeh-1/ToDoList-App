# خربشة ورسم

from tkinter import *

from tkinter import ttk
# from tkinter import Tk
def print_hello_world():
  print("Hello World!")

def edit_action_function():
  print("Edit")

root = Tk()

root.title("خربشة")
root.option_add('*tearOff', False)

main_menu = Menu(root)

file = Menu(main_menu)
file.add_command(label="New File", command= None)
file.add_command(label="Open...", command= None)
file.add_command(label="Save", command= None)
file.add_command(label="Exit", command=root.destroy)
main_menu.add_cascade(label="file", menu=file)

edit = Menu(main_menu)
edit.add_command(label="Cut")
edit.add_command(label="Copy")
edit.add_command(label="Paste")
edit.add_command(label="Select All")

main_menu.add_cascade(label="Edit",menu= edit)

more = Menu(edit)
more.add_command(label="test")
edit.add_cascade(label="More", menu=more)



root.config(menu=main_menu)



root.mainloop()

