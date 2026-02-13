import random
from dataclasses import dataclass

@dataclass
class Die:
    __value:int = 1
    def getValue(self):
      return self.__value
    def roll(self):
        self.__value = random.randrange(1, 7)

               
class Dice:
    __sum:int = 0
    # use explicit initializer because @dataclass doesn't allow
    # attributes with a default value that's mutable (like list)
    def __init__(self):
        self.list = []

    def addDie(self, die):
        self.list.append(die)
                
    def rollAll(self):
        for die in self.list:
            die.roll()

    def getSum(self):
        total = 0
        for die in self.list:
            total += die.getValue()   
        return total

        
