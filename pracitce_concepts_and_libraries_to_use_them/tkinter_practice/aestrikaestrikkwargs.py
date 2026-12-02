import tkinter as tk
import tkinter.ttk as ttk



class App:
  def __init__(self):
    self.root = tk.Tk()
    self.stack = []
    self.stack.append(self.root)
  def the_stack(self, box):
    self.stack.append(box)
  def current_container(self):
    return self.stack[-1]
  def run(self):
    self.root.mainloop()



app = App()





class myLabel(ttk.Label):
  def __init__(self, text = 'Label', **kwargs):
    super().__init__(app.stack[-1], text = text, **kwargs)
    self.grid()

myLabel(text = "My Custom Label")
myLabel(text = "Put at root also")
myLabel(text = "Put at root also")
style = ttk.Style()
style.configure("bd.TFrame", background = "yellow")
frame1 = ttk.Frame(app.current_container(),padding=20,  style="bd.TFrame")


app.the_stack(frame1)

myLabel(text = "Put On New container", font = "Arial 24", borderwidth = 10, foreground = "green", wraplength= 200, relief = 'sunken')
print(ttk.Label().keys())
frame1.grid()

app.run()

def student(**kwargs):
  print(kwargs)
 

student(name = "Osama", Age = 28, Major = "Programmer")
