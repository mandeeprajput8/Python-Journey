#  Write a program to input name, marks and phone number of a student and format it 
# using the format function like below: 
# “The name of the student is Harry, his marks are 72 and phone number is 99999888” 

name = input("Enter name: ") 
marks = int(input("Enter marks: "))
num = int(input("Enter mobile number: "))

print("The name of the student is {}, his marks are {} and phone number is {}".format(name, marks, num))

# by default the numbering of the brackets is done like 0,1,2 but we can also shuffle them, which will change the output

print("The name of the student is {0}, his marks are {2} and phone number is {1}".format(name, marks, num))
