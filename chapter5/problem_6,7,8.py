#6 create an empty dictionary. Allow 4 friends to enter their favourite languages as value and 
#and use key as their names. assume that the names are unique.

e={}
for i in range(1,5):
    name=input("Enter name: ")
    lang= input("Enter favourite language: ")
    e.update({name:lang})
print(e)
#7 if the names of 2 friends is same; what will happen to the program in problem 6
'''A python dictionary CANNOT CONTAIN DUPLICATE KEYS'''
'''The .update("key":"value") function is used to update an existing key-value pair in dict as well as
add a new pair of key-value pairs in python'''
'''if two friends have the same name then the python compiler considers the name that was entered latest as the 
final value for that person. So in this case, if 2 friends have name MANDEEP, the Mandeep whose value is 
entered at a later point will be taken under final consideration while printing the dictionary.
IT BASICALLY *UPDATES* THE *VALUE* FOR THE REPEATING *KEY* AND CONSDIERS THE KEY THAT WAS ADDED AFTER.
For Eg:- Pehele mandeep ki fav lang thi PYTHON, doosre friend ka naam is also mandeep jiska fav lang is java
so python will update the value of fav lang of pehela wala mandeep(that was python earliar) to java'''

#8 if languages of two friends are same; what will happen to the program in problem 6
'''in a dictionary the main identifier is your KEY. So, same key is not allowed while same values are.'''
'''if two friends have the same favourtie language, meaning two same values for two different keys,
the python compiler accepts that and prints the dict with all values intact.
Since there can be same values for different keys in a dictionary'''


