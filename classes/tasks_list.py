import uuid
from datetime import date

class TasksListc:
  def __init__(self, name):
    self.name = name # I always think that 'title' is more suitable thatn name
    self.date = date.today()
    self.tasks = []
    self.id = str(uuid.uuid4())
