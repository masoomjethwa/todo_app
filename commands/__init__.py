import commands.lists
import commands.todo

# map command name 
commands_dict = {
    'help': todo.helpp,
    'show': lists.show_lists,
    'use': lists.use_list,
    'create': lists.create_list,
    'all': todo.show_items,
    'add': todo.add_items,
    'complete': todo.todo_completed,
    'incomplete': todo.todo_incompleted
    
    }


