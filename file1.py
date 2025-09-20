# -*- coding: utf-8 -*-
"""
Created on Fri Jan  6 19:17:40 2023
AC ENV 
URL:     
@author: mpjethwa
"""
# file object use to accccess or modify the file content
# f = open('heloo.txt', 'r') 

# print(f.tell())
# print(f.read(5))
# print(f.tell())
# print(f.readline())
# print(f.seek(0))
# print(f.tell())

# print(f.readline(), end=(''))
# print(f.readline(), end=(''))


# lines = f.readlines()
# print(lines)


# print(f.readline())
# print(f.readline())
# print(f.readlines())
# print(f.tell())
# print(f.seek(0))
# print(f.tell())


# print(memoryview(f))



# write a file

# if file doeres not e
# f = open("demo-write.txt", 'w')
# f.write("this is line 1\n")
# f.write("this is line 1\n")
# f.write("this is line 1\n")
# f.write("this is line 1\n")
# f.write("this is line 1\n")
# f.write("this is line 1\n")
# f.write("this is line 1\n")
# f.write("this is line 1\n")
# # print(f)
# x= 1
# f.write(str(x))

# # free the resource
# f.close()

# f = open('hello2.txt', 'r') 


# try:
#     f = open('heloo.txt', 'r') 
# except:
#     print("error occurs")
# finally:
#     if (f != None):
#         print(f.readlines())
#         f.close()
        
# error flag
# error_flag = 0
# try:
#     f =  open('new_write.txt', 'w')
# except:
#     error_flag = 1
#     print(f"No such file, error_flag = : {error_flag}")
# finally:
#     if (not error_flag):
#         print('file is closing')
#         f.close()
    
        
# with open('heloo.txt', 'r') as f:
#     f.readline()

# with open('demo_csv.csv', 'r')  as f:
#     print(f.read())
'''
read a csv file
'''


import csv
# with open('demo_csv.csv', 'r')  as file:
#     reader= csv.reader(file, skipinitialspace = True)
#     for row in reader:
#         print(row)

'''
write a csv file
'''
# with open('marks.csv','w') as file:
#     writer = csv.writer(file)
#     writer.writerow(["roll_n","name","marks"])
#     writer.writerow([1, 'abs', 67])
#     writer.writerow([2, 'def', 98])    


# with open('demo_csv.csv', 'r')  as file:
#     reader= csv.DictReader(file, skipinitialspace = True)
#     for row in reader:
#         print(row['roll_no'])



'''
working with a json file
JAVASCRIPT OBJECT NOTATIONS

API  -- > REACTION IS A JSON FILE

LOOKS VERY SIMILAR TO PYTHON DICTIONARY
KEY VALUE PAIR
[
  {
    "userId": 1,
    "id": 1,
    "title": "delectus aut autem",
    "completed": False
  },
  {
    "userId": 1,
    "id": 2,
    "title": "quis ut nam facilis et officia qui",
    "completed": False
  },
]

python objects and json entities can have some entities

list  in python is an array in json
dict in python is obj in json
str              = string
int, long, float = number
True = true
False = false
None = null

serialisation =  convert a python obj to a json string (write operation)

deserialissation =  convert json strings to python obj (read operations)
'''

import json


# read
# with open('todos.json', 'r') as file:
#     # deserialisation of json data
#     data = json.load(file)
#     # data1= json.loads()
#     print(data)
    # print(data1[0])

# marks = {
#     "roll_no":12,
#     "name":'abs',
#     'marks':99    
#     }


# write
# with open('marks.json', 'w') as  file:
#     json.dump(marks, file, indent = True, sort_keys=True)
#     print(json.dumps(marks, indent= True, sort_keys= True))
    
  

# working with API and TODOS
# import json
# import requests
# url = 'https://jsonplaceholder.typicode.com/todos'

# url = 'https://app.cpcbccr.com/ '

# response = requests.get(url)
# todos = json.loads(response.text)
# print(todos[0])

# count_complete  = 0
# with open('todos.json', 'r') as file:
#     # deserialisation of json data
#     todos = json.load(file)
#     for todo in todos:
#         print(todo)
#         if (todo['completed'] == True):
#             count_complete += 1
    
#     print(count_complete)    
#     print(len(todos))
    
# import os
# print(os.path.abspath('.'))    
    

