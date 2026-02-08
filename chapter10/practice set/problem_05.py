# Write a Class ‘Train’ which has methods to book a ticket, get status (no of seats) 
# and get fare information of train running under Indian Railways. 

# making use of the 'from' keyword in python which is used to import data or modules for python program use 

from random import randint

class Train:
    @staticmethod
    def greet():
        print("Welcome to Indian Railways!!\n")

    # when we do this, trainNo is now a part of the object, as the train no is the primary deciding factor for the route, availability and fare
    # so trainNo will be activated and ready to use as soon as the object is createdt
    def __init__(self, trainNo):
        self.trainNo = trainNo

    def bookTicket(self, fro, to):
        print(f"The ticket is booked for train no {self.trainNo} from {fro} to {to}.\n")

    def getStatus(self):
        print(f"The total no of seats available in the train no {self.trainNo} is {randint(0,24)} and is running on time\n")

    def getFareInfo(self, fro, to):
        print(f"The ticket fare for train no {self.trainNo} is {randint(200,7000)}\n")

t = Train(12493)
t.greet()
t.bookTicket("Pune", "Hazrat Nizamuddin")
t.getStatus() # equivalent to Train.getStatus(t)
t.getFareInfo("Pune", "Hazrat Nizamuddin")
        

# obviously we can amp up the code in the future which we will do ofc 
