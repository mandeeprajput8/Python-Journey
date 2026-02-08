#  Write a program to filter a list of numbers which are divisible by 5. 

l1 = [1,2,5,9,12,15,20,26,35,40,44,50] 

div_by_5 = lambda n : n%5==0 # lambda n leta hai aur n%5 ==0 ko return krega, basically n are those numbers that divisible by 5

# now either use the lambda function or make a fucntion of ur own

def divisible5(n):
    if(n%5==0):
        return True
    return False

s = list(filter(div_by_5, l1)) 
print(f"\nUsing the lambda funtion:\n{s}")
b = list(filter(divisible5, l1))
print(f"\nUsing the custom made funtion:\n{b}")
