# Can you change the self-parameter inside a class to something else (say 
# “harry”). Try changing self to “slf” or “harry” and see the effects. 

'''Long answer short, YES WE CAN 
The "self" in the self-parameter has been used forever thus has become a conventional style of using it but we can still use a different syllable to make use of self parameter

NOTE
Although we can do this, it is not recommended as it thrashes the code readability and is not a good practice'''

# 1st example

class Demo:
    def greet(slf, name, company):
        slf.name = name
        slf.company = company

        print(f"Good morning {slf.name}, we hope you are enjoying your experience in {slf.company}")

b = Demo()
b.greet("Mandeep Singh", "Amazon")
print("\n\n")

# 2nd example taking the 5th problem's solution 
from random import randint

class Train:
    @staticmethod
    def greet():
        print("Welcome to Indian Railways!!\n")

    def __init__(sf, trainNo):
        sf.trainNo = trainNo

    def bookTicket(sf, fro, to):
        print(f"The ticket is booked for train no {sf.trainNo} from {fro} to {to}.\n")

    def getStatus(sf):
        print(f"The total no of seats available in the train no {sf.trainNo} is {randint(0,24)} and is running on time\n")

    def getFareInfo(sf, fro, to):
        print(f"The ticket fare for train no {sf.trainNo} is {randint(200,7000)}\n")

t = Train(12493)
t.greet()
t.bookTicket("Pune", "Hazrat Nizamuddin")
t.getStatus() # equivalent to Train.getStatus(t)
t.getFareInfo("Pune", "Hazrat Nizamuddin")
        

# in this example i changed self to sf and the program is still working as before
