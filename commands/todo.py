import json
import time

def get_data(list_name):
    data = []
    with open(list_name, 'r') as todo_list:
        data = json.load(todo_list)
    return data
    
    
def add_items(args):
    print(args)
    print('Inside add item')
    data = get_data('lists1.json')
    title = args[0]
    
    data.append({
        'title': title,
        'created at ': time.ctime(),
        'completed': False
        })
    
    with open('lists1.json', 'w') as todo_list:
        json.dump(data, todo_list, sort_keys=True, indent=True)
        print(data)
        
        
def show_items(args):
    data = get_data('lists1.json')
    if len(data) == 0:
        print('no to do items in the list')
        return 

    completed  = 0
    
    for index, todo_item in enumerate(data):
        print(index+1, todo_item['title'])
        if (todo_item['completed'] == True):
            completed += 1
    print(f'{completed}/{len(data)} tasks completed!')        
        
def todo_completed(args):
    data = get_data('lists1.json')
    if len(data) == 0:
        print('no to do items in the list')
        return 
    
def todo_incompleted(args):
    data = get_data('lists1.json')
    if len(data) == 0:
        print('no to do items in the list')
        return 


def helpp(args):
    print("The following commands are available:")
    print("1 list show => show all the to-do list we have")
    print("2 list create list_name => create a list with \'list_name\' ")
    print("3 list use list_name => select a particular list")
    print("4 todo all => show all todos in the selected list (give us a title and id)")
    print("5 \"help\" => print all the commands")
    print("6 \"close\" => to exit the app")

          # # to-do  basically a task to be done 
          # # E.g. "watch the previous list" 
          # - todo add todo title => add a todo item in list \n
          # - 
           
          # - todo edit {item_id} \n
          # - todo remove {item_id} \n
          # - todo complete   {item_id} => mark the todo as complete {item_id} \n
          # - todo incomplete  {item_id}  => mark todo item {item_id}  \n

          # -help => print all the commands \n
          # -quit => to exit the app"
          # )      