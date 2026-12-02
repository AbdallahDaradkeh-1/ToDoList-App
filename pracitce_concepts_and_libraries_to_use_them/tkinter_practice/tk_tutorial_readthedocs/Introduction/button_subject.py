import tkinter as tk
import tkinter.ttk as ttk

class App:
  def __init__(self):
    self.root = tk.Tk()
    self.stack = []
    self.add_to_stack(self.root)
    

  def run(self):
    self.root.mainloop()
  def add_to_stack(self, container):
    self.stack.append(container)
  def current_containter(self):
    return self.stack[-1]


app = App()

class myButton(ttk.Button):
  def __init__(self, text = "Button", **kwargs):
    super().__init__(app.stack[-1], text = text, **kwargs)
    self.grid()


def printStart():
  print("Start")
def printStop():
  print("Stop")
def printSelf():
  print("Self")

myButton('Start', command = lambda : printStart())
myButton('Stop', command= lambda : printStop())
myButton('Self', command= lambda : printSelf())

app.run()