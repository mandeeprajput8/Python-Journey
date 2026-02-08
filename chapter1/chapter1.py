#Practice set 1

import pyjokes #generates random ass jokes related to computers and prog.

#1. program to print twinkle twinkle little star

print("""Song Lyrics
Twinkle twinkle little star.
How I wonder what you are.
Up above the world so high.
Like a diamond in the sky.
Twinkle twinkle little star.
How I wonder what you are.

Twinkle twinkle little star.
How I wonder what you are.
Up above the world so high.
Like a diamond in the sky.
Twinkle twinkle little star.
How I wonder what you are.""")

#2 in CMD
# using loops
print("\nThe table of 5 is:")
for i in range(1,11):
    product = (f"5X{i}={5*i}")
    print(product) 

#3 install an external module and use it to perfrom an operation of your interest
def py_jokes():
    print("\n\nPrinting Jokes...")    
    joke=pyjokes.get_joke()
    print(joke)
py_jokes()


import pyttsx3
#this python module "pyttsx3" generates an audio when hit run and speaks wahatever text you provide to it
engine = pyttsx3.init() #initialising the module 
engine.say("In this particular chapter we studied, how to print multiple lines using triple double/single quotes, and the use of REPL in CMD promt, and using external modules to do variety of interesting things using python programming language and their modules, and finally how to use the builtin function, OS module to print the contents of a particular directory") #what do you want it to say 
engine.runAndWait() 

#4 print the contents of a directory using the os module. search online for hte fuction which does that 
#5 label the program written in problem 4 with comments 

import os #importing module os to perform operations 

# Specify the directory whose content you want to list  
path = "/" #spicfies the contents in the D directory 

# Get the list of files and directories using the os module
entries = os.listdir(path)

print(f"Contents of directory: {os.path.abspath(path)}\n")
for name in entries:
    print(name)
