#  Write a program to find whether a given username contains less than 10 
# characters or not. 

username= input("Enter your username: ")

a=len(username) #len() function calculates the no of characters in a string.
print(f"The no of chharacters in username is: {a}") #printing the length of the character stored in username 

#checking no of char in username
if(a>10): 
    print("The username contains more than 10 characters.")
else:
    print("The username contains characters below 10.")

#  you can also do something like this rather than a making a whole new variable to store the length of the string.
# if(len(username)>10):
#      //code