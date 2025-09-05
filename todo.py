# for cli
import os

# performing database - db connection
from pymongo import MongoClient
uri = "mongodb://localhost:27017/"
client = MongoClient(uri)

# creating database and a collection
db = client.todo_db # db
tasks_collection = db.tasks # collection

# db variables
tasks_list = []


#FUNCTIONS

# function fetch task
def fetch_tasks():
  global tasks_list
  tasks_list = list(tasks_collection.find({}).sort("_id", 1))


# function add's task
def add_task(description):

  # creating the inserted task
  task = {
    'task': description
  }

  # performing insertion
  tasks_collection.insert_one(task)
  fetch_tasks()


# function view operation
def view_tasks():
  print(f'\n  >> Tasks << ')
  
  if not tasks_list:  
    print("[ No tasks yet! ]")
    return

  for i, task in enumerate(tasks_list, start=1):
    print(f"{i}. {task['task']}")


# function update task
def update_task(task_number, new_task):
    task = tasks_list[task_number - 1]
    tasks_collection.update_one({'_id': task['_id']}, {'$set': {'task': new_task}})
    fetch_tasks()


# function delete task
def delete_task(task_number):
    task = tasks_list[task_number - 1]
    tasks_collection.delete_one({'_id': task['_id']})
    fetch_tasks()
  

# function delete all tasks
def delete_all_tasks(): 
  global tasks_list 

  tasks_collection.delete_many({}) # delete all document operation
  tasks_list = []  # clear tasks list

  return



# function chk if task_list is empty
def has_tasks(msg):
    if not tasks_list:
        print(msg)
        return False
    return True



# function holds output screen
def hold_output(message = "\n- Press enter to view menu"):
  input(message)


def valid_is_task_number(task_number):
    return 0 < task_number <= len(tasks_list)


# function handel input
def validate_integer_input(prompt):
  while True:
    try:
      return int(input(prompt))
    except ValueError:
      print("\n- Invalid input, please enter an integer")


# function validate text input
def validate_string_input(message):
  while True:
    description = input(message).strip()
    
    if (description == ''):
      print("\n- Task can't be empty!")
    
    else:
      return description


# MAIN IMPLEMENTATION

fetch_tasks()

# Todo menu 
while True:
  os.system('cls' if os.name == 'nt' else 'clear')
  
  view_tasks()
  hold_output()

  print('''
  1. Create Task
  2. Update Task
  3. Delete a Task
  4. Delete all Tasks
  5. Exit''')

  choice = validate_integer_input("\n- Enter your choice: ")

  match choice:
    
    # insert
    case 1:
      description = validate_string_input("\n- Enter task: ") # input validation
      add_task(description)  # insert task function call


    # update 
    case 2:
      if not has_tasks("\n- No tasks to Update"): 
        hold_output("\n- Press enter to return")
        continue

      task_number = validate_integer_input("\n- Which task to update: ")

      if not (valid_is_task_number(task_number)):
        print("\n- There are no tasks linked to this id.")
        hold_output("\n- Press enter to return")
        continue
        
      else:
        new_task = validate_string_input("\n- Enter task update: ")
        update_task(task_number, new_task) # update task function call
      

    # delete
    case 3:
      if not has_tasks("\n- No tasks to Delete"): 
        hold_output("\n- Press enter to return")
        continue

      task_number = validate_integer_input("\n- Which task to delete: ")

      

      if not (valid_is_task_number(task_number)):
          print("\n- There are no tasks linked to this id.")
          hold_output("\n- Press enter to return")
          continue

      delete_task(task_number) # delete task function call
      

    # delete all
    case 4:
      if not has_tasks("\n- No tasks to Delete"): 
        hold_output("\n- Press enter to return")
        continue

      while True:
        confirm = input("\n- You are deleting all tasks \n- Are you sure? y/n : ").lower()
        
        if confirm == 'y':
          
          delete_all_tasks() # delete all tasks function call

          print("\n- Deleted all tasks!")
          hold_output("\n- Press enter to return")
          break

        elif confirm == 'n':
          break
      
        else:
          print("\n- Wrong entry retry!\n")


    # exit menu
    case 5:
      client.close()
      break


    # handling unexpected user response
    case _:
      print("\n- Wrong choice")
      hold_output("\n- Press enter to return")
