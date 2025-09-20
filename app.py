# -*- coding: utf-8 -*-
"""
Created on Sat Jan  7 20:17:41 2023
AC ENV py3
URL:     Scaler 9 hour data for SQL
@author: mpjethwa
"""
from commands import commands
from commands import commands_dict


def parse(command):
    '''
    TAKES THE COMMAND as input
    command name and arg
    '''
    cmd_list = command.split()
    cmd_type = cmd_list[0]
    if (cmd_type == 'help'):
        return cmd_type, []
    elif (cmd_type == 'close'):
        return cmd_type, []
    elif (cmd_type == 'list'):
        cmd_name = cmd_list[1]
        if (cmd_name in ['show',
                         'use',
                         'create']):
            # list use
            return cmd_name,cmd_list[2:]
        else:
            return 'invalid', []
    elif (cmd_type == 'todo'):
        cmd_name = cmd_list[1]
        if (cmd_name in ['add', 
                         'all',
                         'edit',
                         'remove',
                         'complete',
                         'incomplete']):
            return cmd_name, cmd_list[2:]
        else:
            return 'invalid',[]
    else:
        return 'invalid',[]    
    
def main():
    '''
    the application main function
    '''
    print("Welcome :) ")
    print("started the to-do app...")
    while(1):
        command = input('$> ')
        # command type, command name, command args
        commands_type = command.split()[0]
        command_name, command_args = parse(command)
        if (command_name == 'close'):
            print('...exiting the app')
            break
            
        # here we made a mistake
        elif (command_name == 'help'):
            with open('help.txt', 'r') as help_file:
                print(help_file.read())
                
            
        elif (command_name == 'todo'):
            print('todo command')
            commands_dict[command_name](command_args)
            
        elif (command_name == 'use'):
            print('use command')
        
        elif (command_name == ' please enter a valid command'):
            print("please enter a valid command")
            
        else:
            # lists create lists
            commands_dict[command_name](command_args)
            
             

if __name__ == "__main__":
    main()
    
