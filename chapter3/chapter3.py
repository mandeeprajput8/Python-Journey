# #lets see some of the main concepts of strings 
# var = 'Mandeep'
# #string is immutable, so if i try to change a particular character of a string i wont be able to do it 
# # will have to make a new string altogether 
# slicing= var[0:3] #will print all the characters from index 0 till index 3(excluding 3)
# print(slicing)

# #negative slicing 
# print(var[-4:-1])
# print(var[3:6]) #write the non negative corresponding to the negative ones 


#practice set 3


#1 write a python program to display a user entered name followed by Good Afternoon using input() function
a=input("Enter your name: ")
print(f"\nHello, Good Afternoon {a}. I hope you have a nice day.")

#2 Write a program to fill in a letter template given below with name and date. 
# letter = '''  
#          Dear <|Name|>, 
#          You are selected! 
#          <|Date|> 
#           ''' 

print('\n')

letter= '''Dear <|Name|>, 
You are selected! 
<|Date|>'''

#in this case we are statically changing the data, so we will use the python function .replace() to change the 
# name and the date
print(letter.replace("<|Name|>","Elena Rajput").replace("<|Date|>", "21st Oct, 2025."))
#and we have chained the .replace() function by extending it to the same print statement
#  and to the same string 
print('\n')

#==========================================2nd Advanced Method==================================================
# import datetime

#SELECT ALL OF THE CONTENT AND PRESS CTRL+/ TO UNDO THE COMMENTS AND RUN THE CODE FOR THE EXECUTION OF THE CODE

# '''VERY IMPORTANT MOUDLE FOR FUTURE USE'''
# # for getting the real time and date in python we use the built in library datetime 
# # and the function to retrieve the data is datetime.now()
# #as in the following example we've used the datetime module variable to call the datetime.now() function 
# #as datetime.datetime.now() 
# letter  = print(f'''
#                 Dear {a},
#                 Your are selected!
#                 Date= {datetime.datetime.now()}
#                 ''')
# print('\n')

#3 Write a program to detect double space in a string.

letter2= "Hello this is a  double spaced sentence"

print(letter2.find("  ")) # .find() function returns the index of the substring written in it, and finds the 
# of the substring in the main parent string index. Basically the occurence of the substring in the parent string

# if the output of the find function is -1, meaning the string does not have the spcified substring and
# if it returns any other postive integer then it means that the substring is present at that particular index.

print('\n')

#4 Replace the double space in problem 3 with single spaces.

print(letter2.replace("  "," "))

print('\n')

#5 write a program to format the following letter using the escape sequence characters  
#  Letter: "Dear Mandeep, this python course is amazing. Thanks"
letter3= print(f"Dear {a},\n\tThis python course is amazing.\nThanks!")


# NOTE: WHATEVER CHANGES YOU MAKE TO THE STRING, AT THE END THE ORIGINAL STRING WILL ALWAYS STAY UNCHANGED
# BECASUE "STRINGS ARE IMMUTABLE"
# STRINGS WONT CHANGE IF YOU PERFORM ANY FUNCTIONS ON IT 
# IT BASICALLY GENERATES A NEW STRING WITH CHANGES THAT YOU HAVE DONE USING THE FUNCTIONS OF PYTHON. 
