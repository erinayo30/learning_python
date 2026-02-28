#Create list of Friends and Send Invitations
# friends= ['Tayo', 'Mark', 'Luke']
# invitation_message= "you are invited to my House warming Party"
# # Print Invitation
# print( f'Dear {friends[0]}, {invitation_message}. It will be great to have you around ')
# print( f'Dear {friends[1]}, {invitation_message}. It will be great to have you around ')
# print( f'Dear {friends[2]}, {invitation_message}. It will be great to have you around ')
# print(f'{friends[2]} has an important engagement on that day')
# # Repalce Luke on the list
# friends[2]= 'Seun'
# print(friends)
# # reprint Invitation after replacing Luke
# print( f'Dear {friends[0]}, {invitation_message}. It will be great to have you around ')
# print( f'Dear {friends[1]}, {invitation_message}. It will be great to have you around ')
# print( f'Dear {friends[2]}, {invitation_message}. It will be great to have you around ')

# #notifiy of New location and invite More Friends
# print('A new location have been decided for the party')
# friends.insert(0, 'Seyi')
# friends.insert(2, "James")
# friends.append('Layo')


# #Print New Invitation for all
# print( f'Dear {friends[0]}, {invitation_message}. It will be great to have you around ')
# print( f'Dear {friends[1]}, {invitation_message}. It will be great to have you around ')
# print( f'Dear {friends[2]}, {invitation_message}. It will be great to have you around ')
# print( f'Dear {friends[3]}, {invitation_message}. It will be great to have you around ')
# print( f'Dear {friends[4]}, {invitation_message}. It will be great to have you around ')
# print( f'Dear {friends[5]}, {invitation_message}. It will be great to have you around ')

# # change in Plan 
# message= " Due to events only few people will be invited"

# #removing guest from List
# invite_withdraw= 'Mark'
# friends.remove(invite_withdraw)
# print(f' Dear {invite_withdraw}, {message}')
# invite_withdraw= 'Seun'
# friends.remove(invite_withdraw)
# print(f' Dear {invite_withdraw}, {message}')
# invite_withdraw= 'Tayo'
# friends.remove(invite_withdraw)
# print(f' Dear {invite_withdraw}, {message}')
# invite_withdraw= 'Layo'
# friends.remove(invite_withdraw)
# print(f' Dear {invite_withdraw}, {message}')
# print(friends)

# # A message to notify thos on the list that they are still invited
# notification= 'This is to inform you that the event is still holding as schedule'

# print(f'Dear {friends[0]},{notification}')
# print(f'Dear {friends[1]},{notification}')

# # Delete last two names on the list
# del(friends)

# # Sorting, reverse and getting the length of array
# friends_B= ['Seyi', 'Tayo', 'James', 'Mark', 'Seun', 'Layo']
# friends_B.sort()
# print(friends_B)
# friends_B.reverse()
# print(friends_B)
# numbers_friends_B= len(friends_B)
# print(f'I have {numbers_friends_B} friends')
# # print(friends_B[-1])

# for friend in friends_B:
#     print(f'{friend.upper()} is a greate friend')
# print('It great to have good friends')

# for value in range(1, 200):
#     print(value)
    
# numbers= list(range(1, 200))
# print(numbers) 
# even_numbers= list(range(2, 20, 2))
# odd_numbers= list(range(1, 200, 3))
# print(odd_numbers)
# print(even_numbers)

# squares =[]
# for value in range(1, 200):
#     squares.append(value ** 2)
# print(squares)
# print(squares[0:10])
# print(min(squares))
# print(max(squares))
# print(sum(squares))
# addition= squares[:]
# print(f"this is a copy of Square {addition}")

# Tuple
# foods= ('rice', 'beans', 'salad', 'swallow')
# for food in foods:
    # print(food)
# print(foods[0])
# enjoyed= sorted(foods)
# print(enjoyed)

# car= 'subaru'
# print(car == 'subaru')

# age = 59
# if age <= 18:
#     print(f"You are {age}, Welcome to our Park enjoyed yourself")
# elif age < 30:
#     print(f"You are welcome entry fee is $30 for people of your {age}")
# elif age < 60:
#     print(f'Your entry fee is $40')
# else:
#     print(f'Print welcome our dear elder Statemen')
# print("welcome to our park")

# Alen color

# colour= "Red"
# if colour == "Green":
#     print(f' the colour is {colour} you have added 5 point')    
# elif colour =="Yellow":
#     print(f' the colour is  {colour} you have added 4 point') 
# elif colour== "Red":
#     print(f' the colour is  {colour} you have added 3 point') 
# else:
#     print("Try again")  

# colors= [ "Yellow", "Green", "Red"]
# colour= "Red"
# if colour in colors: 
#     index= colors.index(colour)
#     if colors == 0:
#         print(f' the color is {colors[index]} you have added 5 point')    
#     elif colors == 1:
#         print(f' the color is {colors[index]} you have added 4 point') 
#     elif colors == 2:
#         print(f' the color is {colors[index]} you have added 3 point') 
# else:
#     print("Try again") 
    
# DICTIONARY

# the_boy= {}

# the_boy['Name']= "Tayo"
# the_boy["Age"]= 20
# the_boy["Occupation"]= "Teacher"
# the_boy['Married']= True
# the_boy['Friends']= ['Seun', 'Ojo', 'Seyi']

# print(the_boy)
# print(the_boy['Friends'])
# the_boy['Married']= False
# print(the_boy)

# # Remove a key
# del(the_boy['Occupation'])
# # using the get()
# get_value= b=the_boy.get("Car", "Car is not part of the key value pairs")
# # when there is no second value in get() method is shows none if the key is no present
# # get_value= b=the_boy.get("Car")
# print(the_boy)
# print(get_value)

# user= {
#     'username':"Anthony5",
#     'firthName':'Anthony',
#     'lastName':"Mark",
#     'age':23,
#     'password':'@Mark10'
# }
# for values,  keys in user.items():
    # print(f'Details of the users are:{keys} \n {values}')

# Store information about a pizza being ordered

# pizza ={
#     'crust': 'thick',
#     'topping':['mushrooms', 'extra cheese']
# }
# # summarize the order
# print(f'You ordered a {pizza['crust']}- crust pizza '
#        'with the following toppings')
# for topping in pizza['topping']:
#     print(f'\t{topping}')
    
# Getting user imput

# 

# people= int(input(f"how many people are in their dinner group."))

# if people > 8:
#     print('We are sorry, you will have to wait for a table')
# else:
#     print('Welcome your Table is ready')

# Wjhile loop

# current_number = 0
# while current_number <=10:
#     print(current_number)
#     current_number += 2
# Simple Game
# prompt = '\n Tell me something, and I will repeat it back to you'
# prompt +="\nEnter 'quit' to end the program " 

# message= ''
# while message != 'quit':
#     message= input(prompt)
#     print(message)


# using FLAG in While loop

# prompt = '\n Tell me something, and I will repeat it back to you'
# prompt +="\nEnter 'quit' to end the program " 
# active= True
# while active:
#     message = input(prompt)
    
#     if message =='quit':
#         active = False
#     else:
#         print(message)


# using BREAK

# prompt = '\n Tell me something, and I will repeat it back to you'
# prompt +="\nEnter 'City' to end the program " 

# while True:
#     message = input(prompt).title()
    
#     if message =='City':
#        break
#     else:
#         print(message)

# CONTINUE

# current_number = 0
# while current_number < 20:
#     current_number +=1
#     if current_number % 2 == 0:
#         continue
#     print(current_number)
    

# FUNCTION
# Passing Argument
# def display_message(book, authour):
#     """List of Books have read"""
#     print(f"The Book {book} is very intresting to read")
#     print(f"it great reading book written by {authour}")
# display_message("Think an Grow rich", "Napoleon Hill")
# display_message("My watch", "Obasanjo")


# Passpng Arbitrary Number of Arguments

# def make_pizza(*topping):
#     """Print the list of topping that have been required"""
#     print(topping)
# make_pizza('pepperoni')
# make_pizza('mushrooms', 'extra cheese', 'green peppers')

# using a loop
# def make_pizza(size, *toppings):
#     """Print the list of topping that have been required"""
#     print(f'\n Making a {size}-inch pizza with the following topping:')
#     for topping in toppings: 
#         print(f" -{topping}")
# make_pizza(16 , 'pepperoni')
# make_pizza(12, 'mushrooms', 'extra cheese', 'green peppers')

# Class
# class Dog:
#     """A simple attempt to class model"""
    
#     def __init__(self, name, age):
#         """Initialize name and age attribute."""
#         self.name= name
#         self.age= age
    
#     def sit(self):
#         """Simulate a dog sitting in response to a command"""
#         print(f"{self.name} is now Sitting")
        
#     def roll_over(self):
#         """Simulate rolling over response to a command"""
#         print(f"{self.name} rolled over")
        
# my_dog= Dog("Bingo", 2)
# my_dog.roll_over()
# my_dog.sit()
# print(f"My dog's name is {my_dog.name}, and is {my_dog.age}years old")

# Class of resturant
class Resturant:
    """A simple model of a restaurant"""
    def __init__(self,resturant_name, cuisine_type, signature_dish):
        """Initialize resturant name an cusine type"""
        self.resturant_name= resturant_name
        self.cuisine_type= cuisine_type
        self.signature_dish= signature_dish
        self.number_served = 15
        
        
    def describe_resturant(self):
        """Print resturant details"""
        print(f"Resturant Name:{self.resturant_name}")
        print(f"Cuisine type: {self.cuisine_type}")
        
    def open_resturant(self):
        """Print message that Resturant is open"""
        print(f"{self.resturant_name} is now open")
        
    def favourite(self):
        """Defining our Best Meal"""
        print(f"At {self.resturant_name}, {self.signature_dish} is our signature dish")
   
    def set_number_served(self, customers):
        """Getting the numbers of customers served"""
        if customers >=0:
            self.number_served = customers
        else:
            print("Customers have to increase")
        print(f"At {self.resturant_name} we have served {self.number_served} Customers")
    
    def increment_number_served(self, customers):
        """increment the customer count"""
        if customers > 0:
            self.number_served += customers 
        else:
            print('Customers need to increase')        
resturant = Resturant('Happy Food','Nigerian', "Amala")

print(f"Welcome to {resturant.resturant_name}")
print(f"We are expert in {resturant.cuisine_type} Cuisine")
print(f"Enjoy our signature dish {resturant.signature_dish}")
resturant.set_number_served(-10)
print(f"Welcome to {resturant.resturant_name}, we have served {resturant.number_served} today")

# working with inheritance in Class
class IceCreamStand(Resturant):
    """Ice Cream stand is a child to Resturant"""
    def __init__(self, resturant_name, cuisine_type, signature_dish):
        super().__init__(resturant_name, cuisine_type, signature_dish)
        self.flavors= []
        
    def display_flavors(self):
       """Print available Flavors""" 
       for flavor in self.flavors:
           print(f'{flavor}')
           
    def open_resturant(self):
        super().open_resturant()
        print("Consider our new Ice Cream for your enjoyment")
ice_cream_shop= IceCreamStand("Happy Hour", "Dessert", "Vanilla")
ice_cream_shop.flavors=['Vanilla', 'chocolate', 'strawberry']

ice_cream_shop.describe_resturant()
ice_cream_shop.display_flavors()
ice_cream_shop.open_resturant()
