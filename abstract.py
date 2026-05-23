from abc import ABC, abstractmethod
class Animal(ABC):
    def move(self):
        pass
class Giraffe(Animal):
    def move(self):
        print("I gallop")

class Horse(Animal):
    def move(self):
        print("I canter")

class Fish(Animal):
    def sleep(self):
        print("I am sleeping")
g = Giraffe()
g.move()
h = Horse()
h.move()
f = Fish()
f.sleep()