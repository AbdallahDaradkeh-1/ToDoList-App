import tkinter as tk
import tkinter.ttk as ttk

# Three ways to give value to options

# 1) At Object Creation

root = tk.Tk()

ttk.Label(root, text="set Options at creation").grid()

label = ttk.Label(root)

# 2 after object creating using a dictonary index

label['text'] = "Set Options as dict"

label.grid()

button = ttk.Button(root
)

# 3
button.config(text="Set Options using config method with keyword attributes")
button.grid()

options = button.config()

for x in options:
  print(x, options[x])

print(button.keys())
root.mainloop()