import tkinter as tk
import tkinter.ttk as ttk


class App:
  """ define the application """
  def __init__(self):
    self.root = tk.Tk()

    tk.Label(master=self.root, text="tk.old_label").grid()
    ttk.Label(master=self.root, text="ttk.new_label").grid()

    tk.Button(master=self.root, text="tk.old_button").grid()
    ttk.Button(master=self.root, text="ttk.new_button").grid()
  """ run the application"""
  def run(self):
    self.root.mainloop()

App().run()
