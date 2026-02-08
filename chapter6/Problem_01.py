# practice set 

#1 Write a program to find the greatest of four numbers entered by the user.

#without loops
a1= int(input("Enter number 1:"))
a2= int(input("Enter number 2:"))
a3= int(input("Enter number 3:"))
a4= int(input("Enter number 4:"))

if(a1>a2 and a1>a3 and a1>a4):
    print(f"{a1}, a1 is greater.")
elif(a2>a1 and a2>a3 and a2>a4):
    print(f"{a2}, a2 is greater.")
elif(a3>a1 and a3>a2 and a3>a4):
    print(f"{a3}, a3 is greater.")
elif(a4>a1 and a4>a2 and a4>a3):
    print(f"{a4}, a4 is greater.")
else:
    print("All values are same, no conclusions. End of Program!")


#with loops
a=[] #make an empty list
for i in range(1,5): #loop to iterate over 4 numbers
    num= int(input("Enter a number:")) #store the entered num into the variable "num"
    a.append(num) #append each num entered to the empty list "a"
print(max(a)) # and finally print the max elem among the element stored in the list by using the "max()" function


