# 1. Write a program using functions to find greatest of three numbers. 

a = int(input("Enter a number: "))
b = int(input("Enter a number: "))
c = int(input("Enter a number: "))

# using print() to fetch the results 
# interactive and immersive way of doing the program.
def greatest_of_all():
    if(a>b and a>c):
        print(f"The number {a} is greater than {b} and {c}")
    elif(b>a and b>c):
        print(f"The number {b} is greater than {a} and {c}")
    elif(c>b and c>a):
        print(f"The number {c} is greater than {b} and {a}")
    elif(a==b and b==c and a==c):
        print("All three numbers are same.")

greatest_of_all()
print("Thank you for using this function!")

# with the return logic

def greatest(d,e,f):
    if(d>e and d>f):
        return d
    elif(e>d and e>f):
        return e
    elif(f>d and d>e):
        return f

d = int(input("Enter a number: "))
e = int(input("Enter a number: "))
f = int(input("Enter a number: "))

print(greatest(d,e,f))



