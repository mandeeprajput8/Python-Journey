# 2. Write a python program using function to convert Celsius to Fahrenheit. 

'''
Celsius to Farhenheit formula=
F = (9/5 * C) +32
F = (C * 1.8) +32
C = (F-32)/1.8 OR C = ((F-32)*5)/9
'''

#using print statement 
def C_to_F():
    c = int(input("Enter the temperature in °C : "))
    conversion = (c*1.8) + 32
    #will round off the value calculated by the formula upto 2 decimal pts
    print(f"The temperature in fahrenheit is {round(conversion, 2)} °F")

C_to_F()

# using return statement 
print("\n")
def cel_to_far(cel):
    return (cel*1.8) + 32

cel = int(input("Enter the temperature in °C : "))
a= cel_to_far(cel) #for improving code readability we will assign a variable to the function
print(f"The temperature in fahrenheit is: {round(a, 2)} °F")

