from tkinter import *
from tkinter import ttk

root = Tk()
root.geometry("400x400")
first_name = StringVar(root,"Ahmad")
last_name = StringVar(root, "Daradkeh")
full_name = StringVar(root, f"{first_name.get().title()} {last_name.get().title()}")
print(full_name.get())


first_name.set("Omar")

print(first_name.get())

print(full_name.get())

full_name_label = ttk.Label(root, textvariable=full_name)



def detectPrint(event):
  print(f"detect...  x = {event.x}, y = {event.y} keysym = {event.keysym} char = {event.char}")

full_name_label.grid()
full_name_label.bind('<KeyPress>',  detectPrint)
button_width = IntVar(root, 18)
increase_button = StringVar(root, "+")
label_size_button = ttk.Button(root, textvariable=increase_button)

label_size_button.config(command= lambda label_size_button = label_size_button : increase_width(label_size_button))

label_size_button.grid()
label_size_button.bind('<Configure>', detectPrint)




def increase_width(label_size_button):
  button_width.set(button_width.get() + 1)
  label_size_button.config(width = button_width.get())






root.mainloop()