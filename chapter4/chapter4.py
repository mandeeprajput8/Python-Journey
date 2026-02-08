# 1 write a program to store seven fruits in a list entered by the user

fruits = [] #empty list of fruits 

print("----- Enter the fruits that you want to buy: -----")
for i in range(1,8):
    fruit= input(f"Enter fruit no {i}: ") #takes exactly 7 input fruits from the user 
    fruits.append(fruit) #appends(adds) the fruit in the list fruits 

print(f"List of fruits to buy: {fruits}")

# 2 Write a program to accept marks of 6 students and display them in a sorted manner

marks_of_students= []

print("----- Enter the Marks of the students: -----")
for j in range(1,7):
    marks= int(input(f"Enter Marks of student {j}: ")) #dont forget to change the input type to int  
    marks_of_students.append(marks) 
    #here we used the .append function inside the loop bcoz we want to add the
    #details or data we have collected inside the loop, to the list

# print(marks_of_students)
marks_of_students.sort()
print(marks_of_students)

# # 3 check that tuple type cannot be changed in python 

# b=(1,2,544,'Mandeep')
# b [1]= 43 #it will throw an error --> "TypeError: 'tuple' object does not support item assignment"

# 4 ORIGINAL Qs: write a program to sum a list with 4 numbers
# MY CHANGE: Take a list of numbers and add 4 additonal numbers to it and then sum all the numbers to it 

numbers=[1,34,22,89,12,20,100]
numbers.append(2)
numbers.append(10)
numbers.append(33)
numbers.append(55)
print(numbers)
sum = sum(numbers) #sum(the name of the list) is a function to perform sum of the elements in the list
print(f"The sum of all element in the list is: {sum}")


# 5 write a program to count the numbers of zeroes in the following tuple: a= (7,0,8,0,0,9

a= (7,0,8,0,0,9)
print(a)
print(f"The number of zeroes in the above tuple is: {a.count(0)}")

# write a program to print the square of numbers divisible by 2 and cube of numbers which are not in the range 
# of 1 to 10
for i in range(1,11):
    if i%2==0:
        print(f"Since {i} is divisible by 2, its square is: {i**2}")
    else:
        print(f"Since {i} is not divisible by 2, its cube is: {i**3}")

#new concept of list comprehension (vvv impt from interview perspective)
#REMEMBER LIST COMPREHENSION CHANGES ACCORDING TO THE GIVEN CONDITION OF THE PROBLEM
result=[i**2 if i%2 else i**3 for i in range (1,11)]
print(result)