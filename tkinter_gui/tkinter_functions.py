from tkinter import *
from tkinter import ttk
from tasks_list_logic import add_tasks_list


def screen_configurations():
   root = Tk()
   root.geometry("800x600")
   root.title("Todolist App")
   return root



def tasks_lists_form(tasks_list_frame, operations_object):
  
  
  these_tasks_lists = operations_object.tasks_lists
  counter = 0
  edit_counter = 1
  delete_counter = 1
  date_counter = 1
  
  
  for tasks_list in these_tasks_lists:
      single_tasks_list_frame = Frame(
                tasks_list_frame, 
                highlightbackground="#808080", 
                highlightthickness=1
                )
               
      single_tasks_list_frame.grid(pady=20)
      
      entry = ttk.Entry(single_tasks_list_frame, font=("Arial", 18), width=30)
      entry.insert(0, tasks_list.name)
      entry.config(state="readonly")
      if counter == 0:
        entry.grid(column=0, columnspan=7, row=counter)
      else:
        entry.grid(column=0, columnspan=7, row=counter)

      edit_action = ttk.Button(
        single_tasks_list_frame,
        text="Edit")
      tasks_list_id = tasks_list.id
      edit_action.config(command=lambda new_entry = entry, edit_action = edit_action,operations_object =operations_object, tasks_list_id = tasks_list_id, single_tasks_list_frame= single_tasks_list_frame : edit_task_list(new_entry,edit_action, operations_object, tasks_list_id, single_tasks_list_frame)
            )
     
      if edit_counter == 1:
        edit_action.grid( row=edit_counter, column=0)
      else:
        edit_action.grid( row=edit_counter, column=0)
      delete_action = ttk.Button(
      single_tasks_list_frame,
      text="Delete"
      )

      

      if delete_counter == 1:
        delete_action.grid(row=delete_counter, column= 1)
      else:
        delete_action.grid(row=delete_counter, column= 1)
      delete_action.config(command= lambda tasks_list_id = tasks_list_id, single_tasks_list_frame = single_tasks_list_frame, tasks_list_frame=tasks_list_frame : delete_task_list(tasks_list_id, single_tasks_list_frame, operations_object, tasks_list_frame))
      counter += 2

      edit_counter += 2

      
      delete_counter += 2

      date_entry = ttk.Entry(single_tasks_list_frame)
      date_entry.insert(0, tasks_list.date)
      date_entry.config(state="readonly")
      if date_counter == 1:
        date_entry.grid(column=2, row=date_counter)
      else:
        date_entry.grid(column=2, row=date_counter)

      date_counter += 2
  

def edit_task_list(new_entry, edit_action, operations_object, tasks_list_id, single_tasks_list_frame):
    new_entry.config(state = "normal")
    new_entry.focus_set()
    new_entry.select_range(0, END)
    edit_action.grid_remove()
    save_button = ttk.Button(single_tasks_list_frame, text="Save")
    cancel_button = ttk.Button(single_tasks_list_frame, text="Cancel")

    print(new_entry.get())
       
    save_button.grid(column=3, row=new_entry.grid_info()['row']+1)  
    cancel_button.grid(row=new_entry.grid_info()['row']+1, column=4)
   
   
    

    save_button.config(command= lambda entry = new_entry, save_button = save_button, cancel_button = cancel_button, operations_object= operations_object, edit_action = edit_action, tasks_list_id = tasks_list_id : save_new_task_list(entry, save_button, cancel_button, operations_object, edit_action, tasks_list_id))
    cancel_button.config(command=lambda save_button = save_button, cancel_button = cancel_button, edit_action = edit_action, entry = new_entry : cancel_function(save_button, cancel_button, edit_action, entry))

def delete_task_list(tasks_list_id, single_tasks_list_frame, operations_object, tasks_list_frame):
    single_tasks_list_frame.destroy()
    operations_object.delete_task_list(tasks_list_id)
    refresh_tasks_list(operations_object, tasks_list_frame)
    


def save_new_task_list(entry, save_button, cancel_button, operations_object, edit_action, tasks_list_id):  
    task_name = entry.get()

    operations_object.change_tasks_lists_name(task_name, tasks_list_id)
    save_button.grid_remove()
    cancel_button.grid_remove()
    edit_action.grid_configure()
    entry.config(state='readonly')
    
def cancel_function(save_button, cancel_button, edit_action,entry):
    save_button.grid_remove()
    cancel_button.grid_remove()
    edit_action.grid_configure()
    entry.config(state='readonly')


def create_tasks_list_form(frame, operations_object, tasks_list_frame):

  
  
  style = ttk.Style()
  style.configure('Big.TButton', font=("Arial", 18))
  
  create_label = ttk.Label(frame, text="Add A Todolist", font=("Arial", 18), width=30)
  tasks_list_subject = ttk.Entry(frame, font=("Arial", 18), width=30)
  create_button = ttk.Button(
    frame,
    text="Add",
    command= lambda: save_task_list(tasks_list_subject, operations_object, tasks_list_frame),
    style='Big.TButton'
  )


  create_label.grid(pady=5)
  tasks_list_subject.grid(padx=(0,5))
  create_button.grid(row=1,column=1)

def save_task_list(subject, operations_object, frame):
  task_title_value = subject.get()
  if task_title_value:
       operations_object.add_tasks_list(task_title_value)
       subject.delete(0, END)

     
  refresh_tasks_list(operations_object, frame)


def refresh_tasks_list(operations_object, tasks_list_frame):
  #* Destroy All tasks_list attributes inside tasks_list_frame(remove them from the screen)
  #  And Rebuild them with the new tasks_list that the user add
  # **#

  for widget in tasks_list_frame.winfo_children():
    widget.destroy()

  these_tasks_lists = operations_object.tasks_lists
  custom_row = 0
  name_counter = 0
  rest_widgets_row_counter = 1
  
  for tasks_list in these_tasks_lists:
                single_tasks_list_frame = Frame(
                                tasks_list_frame, 
                                highlightbackground="#808080", 
                                highlightthickness=1
                                )
                single_tasks_list_frame.grid(pady=20)
                entry = ttk.Entry(single_tasks_list_frame, font=("Arial", 18), width=30)
                entry.insert(0, tasks_list.name)
                entry.config(state="readonly")
                if name_counter == 0:
                
                  entry.grid(column=0, columnspan=7, row=name_counter)
                else:
                  entry.grid(column=0, columnspan=7, row=name_counter)
                   
                edit_action = ttk.Button(
                  single_tasks_list_frame,
                  text="Edit")
                tasks_list_id = tasks_list.id
                edit_action.config(command=lambda new_entry = entry, edit_action = edit_action, operations_object =operations_object, tasks_list_id = tasks_list_id, single_tasks_list_frame = single_tasks_list_frame : edit_task_list(new_entry,edit_action, operations_object, tasks_list_id, single_tasks_list_frame)
                      )
                if rest_widgets_row_counter == 1:
                  edit_action.grid(column=0, row=rest_widgets_row_counter)
                else:
                  edit_action.grid(column=0, row=rest_widgets_row_counter)
                   
                delete_action = ttk.Button(
                    single_tasks_list_frame,
                    text="Delete"
                )
                if rest_widgets_row_counter == 1:
                  delete_action.grid(row=rest_widgets_row_counter, column= 1)
                else:
                  delete_action.grid(row=rest_widgets_row_counter, column= 1)
                   
                delete_action.config(command= lambda tasks_list_id = tasks_list_id, single_tasks_list_frame = single_tasks_list_frame, tasks_list_frame=tasks_list_frame : delete_task_list(tasks_list_id, single_tasks_list_frame, operations_object, tasks_list_frame))
    
                custom_row += 1
               
                custom_row = 0
                date_entry = Entry(single_tasks_list_frame)
                date_entry.insert(0, tasks_list.date)
                date_entry.config(state="readonly")
                if rest_widgets_row_counter == 1:
                  date_entry.grid(column=2, row=rest_widgets_row_counter)
                else:
                  date_entry.grid(column=2, row=rest_widgets_row_counter)

                name_counter += 2
                rest_widgets_row_counter += 2

    # custom_row += 1 
   