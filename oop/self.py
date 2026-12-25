class emp:
    salary = 12000
    name ='Sahil'
    surname = 'kamble'
    weekend = 'diwali'

    def getInfo(self):
        print(f'The name is : {self.name} and the last name is : {self.surname}')


    def greet(self):
        print(f'Good {self.weekend}')

sahil = emp()
print(sahil.salary, sahil.surname)

## there are two type of call function in class 

# object_name.function_name()
sahil.getInfo()

# className.function_namr(object )
emp.getInfo(sahil)

sahil.greet()