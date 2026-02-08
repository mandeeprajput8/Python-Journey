# 8. Write a python function to print multiplication table of a given number.

def multiplication():
    a = int(input("Enter a number for which you want the table for: "))

    for i in range(1,11):
        print(f"{a} X {i} = {a*i}")
multiplication()
 
    