#practice set 2
import pyttsx3

engine = pyttsx3.init() #initialising the module 
engine.say("""In this practice set 2, 
           we will be seeing how to take user inputs,
           and perform operations on them, and 
           the Name of the chapter is Variables and datatypes""") #what do you want it to say 
engine.runAndWait() 

#1 program to add two numbers

num1=int(input("Enter num1: "))
num2=int(input("Enter num2: "))
print(f"\nThe sum of {num1} and {num2} is {num1+num2}")
#if u dont want to do it with f-string then 
print("\nThe sum of",num1,"and",num2,"is",num1+num2)

#2 find remainder whena  number is divided by z

a= int(input("\n\nenter a num: "))
z= int(input("enter a num z: "))
print(f"\nThe remainder of a/z is: {a/z}")

#3 check type of variable assigned using the input() function

var1 = 1024
var2 = "Mandep Singh"
var3 = True
var4 = 20.25
# we can also use "print(type(var))" this function to print the type of datatype assigned to a variable 
print(type(var1)) 
print(type(var2)) 
print(type(var3)) 
print(type(var4)) 
print("\n")
#4 using comparison operator find out whether c is greater than d or not 
c= int(input("Enter a number:"))
d= int(input("\nEnter a number:"))

if (c>d):
    print(f"\n{c} is greater than {d}")
else:
    print(f"{d} is greater than {c}")

#5 program to find average of two numbers entered by user

e= int(input("Enter a number:"))
f= int(input("\nEnter a number:"))

print(f"The average of the numbers {e} and {f} is {(e+f)/2}")

#6 program to calculate square of a number entered by the user
#here we are using the exponential operator ** followed by the particular operation that 
# we want to perform such as for squaring the num given by the user we write 2 after the operator  (i.e. **2)
# similarly if we want to cube we will write **3 

g= int(input("Enter a number:  "))
print(f"The square of the number {g} is {g**2}")
print(f"\nThe cube of the number {g} is {g**3}")

