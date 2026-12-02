import tkinter as tk
import tkinter.ttk as ttk

""" My Application """
class App:
  def __init__(self):
    self.root = tk.Tk()
    self.stack = []
    self.stack.append(self.root)
    ttk.Label(master= self.root,text="Label").grid()
  def run(self):
    self.root.mainloop()
  def add_to_stack(self, container):
    self.stack.append(container)
  def current_container(self):
    return self.stack[-1]


app = App()




""" My Custom Widget """
class TtkLabel(ttk.Label):
  def __init__(self, text = "Label", **kwargs):
    super().__init__(app.stack[-1], text = text, **kwargs)
    self.grid()








class myButton(ttk.Button):
  def __init__(self, text = "Button", **kwargs):
    super().__init__(app.stack[-1], text = text, **kwargs)
    self.grid()

myButton(text="My Custom Button")





style = ttk.Style()
style.theme_use('alt')
style.configure( 'border_test.TLabel',
                  relief = 'solid',
                  borderwidth = 20,
                  labelmargins = 20)



TtkLabel(text = "My Custom Label", foreground = "yellow", background = "green", font = "Arial 24", wraplength = 100)
TtkLabel(text="Hello Custom Label", style= 'border_test.TLabel')
print(TtkLabel().keys())

frame = ttk.Frame(app.current_container())
frame.grid()
app.add_to_stack(frame)

TtkLabel("Hello inside frame")
myButton("my second custom button")

app.run()