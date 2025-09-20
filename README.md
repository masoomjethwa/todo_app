To-Do  Application

-Use cases running our applications
-structuing our code
=> where to use data and store data
-implementations with testing
-Run and use it :)


Use cases
-  create a todo list
- show all the to-do list
- add, edit, delete and mark as complete and uncompleted
  to do items
- show all todo item

# commands to use CLI app

=> prefix for command list,withtodo
lists = ['course1','course2','course3','course4']
'course1' => todo['Read TOpic A', 'Prepare test 1']

- list show => show all the to-do list we have
- list create list_name => create a list with 'list_name'
- list use list_name => select a particular list

# to-do  basically a task to be done
# E.g. "watch the previous list" 
- todo add todo title => add a todo item in list
- todo all => show all todos in the selected list (give us a title and id)
 
- todo edit {item_id}
- todo remove {item_id}
- todo complete   {item_id} => mark the todo as complete {item_id}
- todo incomplete  {item_id}  => mark todo item {item_id} 

-help => print all the commands
-quit => to exit the app

## storing data
### lists.json  (dict of dict)
- stores a list of todo
[
    'list1',
    'list2'
]

check whether a given list exists
=>  using the above appproach, we need to iterate over all the list elements

- store it as dict of to do list
(dict => title and id of the list)

{
   'title': {
   'file_name': 'name',
   'created_at': time
   }
}

data['list1']['crearted_at']

=> check if a list exists:
title_key exists or not

}

### lists.json
[
 {
  
  'title' : 'name',
  'created_at': time,
  'completed' : false
  },
 {
  
  'title' : 'name',
  'created_at': time,
  'completed' : false
  },
   
  
]




