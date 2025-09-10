#initialise class
class employee:
    #magic class or constructor
    def __init__(self):
        self.salary=50000
        self.id=123
        self.designation="AI Engineer"


    #creating methos
    def travel(self,destination):
        print(f"employee now travelling to {destination}")



#creating an object or instance of class
sam=employee()
print(sam.designation)

#calling a method
sam.travel("Sirsi")

#magic methods are automatically calleed as soon as object created
# what is the need?---its when you open fb app you wuill be connected to db, network ets..

