class Person():
    def __init__(self,name,idnumber):
       self.name = name
       self.idnumber = idnumber
    def display(self):
        print(self.name)
        print(self.idnumber)

class Employee(Person):
    def __init__(self,name,idnumber,salary, post):
        super().__init__(name, idnumber )
        
        self.salary = salary
        self.post = post
        

a = Employee("Kanye",48, 256000, "Manager")
a.display()
