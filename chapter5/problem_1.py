# 1 write a program to create a dictionary of hindi words as their english translation. 
# Provide user with an option to look it up

words={"Namaste":"Hello", "Suprabhaat":"Good Morning","Shubh Ratri":"Good Night"}

word = input("Enter the word you want meaning for: ") #variable which will store the KEY the user enters 
print(words[word]) #searches the words dictionary for the word(KEY) entered by the user.
#this command basically reads the word given by the user and searches it in the words dictionary
#if there is any KEY with the word given by user the program returns the corresponding VALUE to the word
#if there is no such KEY, the python compiler will return a keyerror.
#The basic concept here is, you always access a dictionary with its KEY, as a KEY uniquely identifies a meaning.
#So the command is made in such a way that it checks for the key and its corresponding value
print("\n")
