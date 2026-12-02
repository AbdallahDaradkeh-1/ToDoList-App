from tkinter import *
from tkinter.ttk import *

def printRed():
  print("Red")


root = Tk()

root.geometry("175x300")

# frame1 = Frame(root, padx=770, pady=0)
# frame1.grid()

# button = Button(frame1, text="Exit")
# button.configure(command=lambda : root.destroy())
# button.grid(sticky="E")

v = StringVar(root, "1")

style = Style(root)

style.configure("TRadiobutton", background = 'light green',
                foreground = "red", font = ("arial", 10, "bold"))


values = {"Radio Button 1" : "1",
          "Radio Button 2" : "2",
          "Radio Button 3" : "3",
          "Radio Button 4" : "4",
          "Radio Button 5" : "5"}
#! what is .items()?, what is indicatoron?
for (text, value) in values.items():
  radiobutton = Radiobutton(root, text=text, variable=v,
              value= value, command=printRed)

  radiobutton.pack(side=TOP, ipady=5)
 

root.mainloop()

