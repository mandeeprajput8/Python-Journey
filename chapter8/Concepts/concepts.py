#function to add two numbers, now if you want to do the same thing in your code in future, then 
# you dont have to write the entire code again BUT simply call this function by its name. 

#Function Declaration: you just created a function but didnt specify what it will do
#Function Defination: Tumne function bnaya and wrrote the code into itt as well. Example:-->
def adding_two_num():
    a= int(input("Enter a number: "))
    b= int(input("Enter a number: "))
    print(f"The sum of the two numbers is {a+b}")

# how to call the function--> write the functions name followed by a paranthesis 
adding_two_num()  # adding_two_num() --> AND VOILA THE FUNCTION HAS BEEN CALLED!
# we can call the function as many times we want
adding_two_num()
print("Heh! Sike, I can do the work what about you?")
adding_two_num()
print("Heh! Sike, I can do the work what about you?") 
adding_two_num()
# now this chain of 4 function calls will run the function for exactly 4 times

# import pyttsx3
# engine = pyttsx3.init()
# engine.say("There are 2 types of functions, the one we saw in the above code known as the, User-defined Functions and the other one is known as the, built-in functions, example for the same can be : print(), len(), range()")
# engine.runAndWait()



