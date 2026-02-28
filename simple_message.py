# import simple_messages as sm
# from hello_world import display_message

# my_name= 'mark'
# print(my_name)
# print(my_name.title())
# print(my_name.capitalize())
# print(my_name.upper())
# print(my_name.lower())
# first_name= 'emma'
# last_name= "gold"
# full_name= f'{first_name} {last_name}\n \t is my name'
# print(full_name.upper())
# message= " One of Python's strengths is its diverse community. "
# print(message)
# print(message.lstrip())
# print(message.rstrip())
# print(message.strip())

# name= 'Albert Einstein'
# message= f"{name.upper()} once said, “A person who never made a mistake never tried anything new."
# print(message)
# GREETING= 'Good afternoon'
# GREETING='Good evening'
# print(GREETING)

# sm.make_pizza(12, 'mushrooms', 'extra cheese', 'green peppers')
# display_message( "Possibilty Thinking", "Norman Vincent")

# from random import choice
# players= ['charles', 'martina', 'michael', 'florence', 'eli']
# first_up= choice(players)
# first_up


from pathlib import Path
import json

# path= Path('pi_digits.txt')
# contents = path.read_text()
# contents= contents.rstrip()

# lines= contents.splitlines()
# for line in lines:
#     print(lines)
# print(contents)

# path= Path('programming.txt')
# path.write_text('I want to become an Expert Programmer')

# my_name= input("What is your name: ")
# store_name= path.write_text(my_name)

# def count_words(path):
#     """ Count the approximate number of words in a file"""
    
#     try:
#         contents= path.read_text(encoding='utf-8')
#     except FileNotFoundError:
#         print(f"Sorry, the file{path} does not exist")
#     else:
#         words = contents.split()
#         num_words= len(words)
#         print(f"The file {path} has about {num_words} words")
#     path = Path('django book 1.pdf')
#     count_words(path)


# storing data and retriving 

# username= input('What is you name? ')
# path = Path('username.json')
# contents = json.dumps(username)
# path.write_text(contents)

# print(f"we'll remember you when next you come back, {username}")

# path =Path('username.json')
# contents = path.read_text()
# username = json.loads(contents)

# print(f" Nice seeing you again {username}")


# path= Path('username.json')
# if path.exists():
#     contents= path.read_text()
#     username= json.loads(contents)
#     print(f"Welcome Back {username}!")
# else:
#     username=input("Like to know your Name? ")
#     contents= json.dumps(username)
#     path.write_text(contents)
    
#     print(f"Nice meeting you {username}")

# REFACTORING THE CODE

# def greet_user():
#     """Greet a user by name"""
#     path= Path('username.json')
#     if path.exists():
#         contents= path.read_text()
#         username= json.loads(contents)
#         print(f"Welcome Back {username}")
#     else:
#         username=input("Like to know your Name? ")
#         contents= json.dumps(username)
#         path.write_text(contents)
#         print(f"Nice meeting you {username}")
# greet_user()

# def get_stored_username(path):
#     """Get stored username if availabel"""
#     if path.exists():
#         contents= path.read_text()
#         username= json.loads(contents)
#         return username
#     else:
#         return None
    
# def greet_user():
#     """Greet the user by name"""
#     path= Path('username.json')
#     username= get_stored_username(path)
#     if username:
#         print(f"Welcome back, {username}")
#     else:
#         username= input("What is your Name? ")
#         contents= json.dumps(username)
#         path.write_text(contents)
#         print(f"Happy to Have you {username} with us")
        
# greet_user()

from name_function import get_usersname

print("Enter 'q' at any time to quit.")
while True:
    first_name= input("Welcome!, Enter your First Name: ")
    if first_name== 'q':
        break
    last_name= input("Please Enter your Last Name: ")
    if last_name =="q":
        break
    
    approved_usersname =get_usersname( first_name, last_name)
    print(f"\tThe Registered user name is {approved_usersname}")