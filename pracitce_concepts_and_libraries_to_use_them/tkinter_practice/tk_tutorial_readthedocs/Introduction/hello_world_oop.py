import tkinter as tk

class App:
  def __init__(self):
    self.root = tk.Tk()
    self.label =  tk.Label(master=self.root, text="Hello World!", font="Arial 24")
    self.label.grid()

  def run(self):
    self.root.mainloop()


App().run()