# name = 'Chukwuemeka Augustine'
# name_1 = 'Barrister Goshen'
# print(name.lower())
# print(name.capitalize())
# print(name_1.upper())
# print(len(name))
# print(name_1.strip())
# print(name_1.split())



# name = 'Chukwuemeka Augustine'
# name_1 = 'Barrister Goshen'

# print(name.lower())
# print(name.capitalize())
# print(name_1.upper())
# strip = name_1.strip
# print(len(name))
# print(name_1.strip())
# print(name_1.split())
# print(name.title())

# #List
# fruits = ['apple', 'banana', 'cherry', 'mango', 'orange', 'pawpaw']

# # Access (Index: starts at 0)
# print(fruits[0])
# print(fruits[2])
# print(fruits[-1])
# print(fruits[-2])
# print(fruits[-3])

# #Slicing
# print(fruits[0:1])
# print(fruits[1:3])
# print(fruits[0:3])
# print(fruits[4:6])
# print(fruits[2:4])
# print(fruits[5:1:-1])
# print(fruits[3:5:1])
# print(fruits[4:2:-1])
# print(fruits[3:1:-1])
# print(fruits[4:1:-2])
# print(fruits[-2:0:-1])



# #APPEND
# print(fruits)
# fruits.append('strawberry')
# print(fruits)


# fruits = ['fruits', 'mango', 'orange', 'pawpaw']
# fruits.sort('fruits', 'mango', 'orange', 'pawpaw', 'sap')
# print(fruits)






# my_num = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
# print(my_num[1:6:1])
# print(my_num[-5:0:-1])
# print(my_num[-5::-1])
# print(my_num[5::-1])
# # Dictionery have a brases same as Sets
# # E.g. {}



# my_number = [1, 2, 3, 4, 5, 6, 7]
# Dict_1 = {'Fruits', 'Furniture', 'Profession', 'Legal', 'Organization'}
# set_1 = {2, 5, 8, 9, 1, 3, 2}
# My_profile = {'Name': 'Ukala Chukwuemeka', 'Age': 200, 'Course': 'Enterprise Python'} 
# print(My_profile['Name'])
# print(My_profile['Age'])
# print(My_profile['Course'])

# # Tuple
# Agenda = ('Bath', 'Wash', 'Travel', 'Read', 'Build')
# print(Agenda[0])



# name = 'Ukala Chukwuemeka Augustine'
# name = name.title()
# age = 39

# Identation exercise
# age = 90
# if age >98:
#     print(age)
# else:
#     print('You are an Adult')

# print (f'My name is {name}')


# APPEND
# fruits=['Mango', 'Orange', 'Sap', 'Fig', 'PawPaw']
# # fruits.append('strawberry')
# print(fruits)

# # insert
# fruits.insert(2, 'Panda')
# print(fruits)

# # remove
# fruits.remove('Fig')
# print(fruits)

# pop
# fruits.pop(3)
# print(fruits)

# # sort
# fruits.sort()
# print(f'sort method: {fruits}')
# fruits.reverse()
# print(f'reverse method: {fruits}')


# # Dictionary
# student = {"name": "Ukala Chukwuemeka", "age": "98", "score": "98", "Course of Study": "Enterprise Python" }
# # Access items in a Dictionary
# print('My name is', student["name"], 'and my course of study is', student["Course of Study"]) #

# # Access Items in a Dictionary 
# print(student.get('name'))
# print(student.get('Model'))

# # Updating a Dictionary
# student["Grade"] = "AB+"
# student["name"] = "Ukala Chukwuemeka Augustine"
# print(f"This is the excellent profile: {student}")

# del student["age"]
# print(f"This is how you stand: {student}")

# Class Work
Book = {"Title": "Never Try to Outsmart Your Master", "Author": "Engr. Ukala Chukwuemeka Augustine", "Year": "2025", "Price": "$350.50"}
# print (f"The Name of the Author is: {Book['Author']}")
Book["Price"] = "$500,000"
Book["In-Stock"] = "True"
# print(f"The new price is: {Book['Price']}")
print(f"Title: {Book['Title']}")
print (f"Author: {Book['Author']}")
print(f"Year: {Book['Year']}") 
print(f"Price: {Book['Price']}")
print(f"In-Stock: {Book['In-Stock']}")
