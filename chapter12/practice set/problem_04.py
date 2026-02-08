# Write a program to display a/b where a and b are integers. If b=0, display infinite by 
# handling the ‘ZeroDivisionError’. 

# a = int(input("Enter a number: "))
# b = int(input("Enter a number: "))

# if b==0:
#     raise ZeroDivisionError("The answer to a/b, where b = 0 comes out to be infinite(♾️  )")
# else:
#     print(f"The answer for the divison of a/b is {a/b}")

# OR use this method

try:
    a = int(input("Enter a number: "))
    b = int(input("Enter a number: "))
    print(a/b)
except ZeroDivisionError as v:
    print("Infinite(♾️  )") 