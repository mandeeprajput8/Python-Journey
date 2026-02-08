#  Write a program to calculate the grade of a student from his marks from the 
# following scheme: 
# 90 – 100 => Ex 
# 80 – 90 => A 
# 70 – 80 => B 
# 60 – 70  =>C 
# 50 – 60 => D 
# <50 => F 

marks= int(input("Enter your marks: "))

#elif elelif else ladder

if(90<marks<=100):
    print(f"Your marks is {marks},\nYour grade is 'Excellent'")
elif(80<marks<=90):
    print(f"Your marks is {marks},\nYour grade is 'A'")
elif(70<marks<=80):
    print(f"Your marks is {marks},\nYour grade is 'B'")
elif(60<marks<=70):
    print(f"Your marks is {marks},\nYour grade is 'C'")
elif(50<=marks<=60):
    print(f"Your marks is {marks},\nYour grade is 'D'")
elif(marks<50):
    print(f"Your marks is {marks},\nYour have Failed!")
else:
    print("\n-----END OF PROGRAM-----")