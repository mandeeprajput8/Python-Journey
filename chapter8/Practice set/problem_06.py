# 6. Write a python function which converts inches to cms. 

# using return statement
def inch_to_cms(inch):
    return inch*2.54

inch= float(input("Enter the length in inches: "))
print(f"The length in cms is {inch_to_cms} cms")

print("\n")

#using print() statement while improving code readability in a short lines of code and with less variables
def cms_to_inches():
    b = float(input("Enter the length in cms: "))
    print(f"The length in inches is {b/2.54} inches")
cms_to_inches()
