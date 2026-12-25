## class - 
            in class doesnt need comma , 

# ------------------------ Example ------------------------------------ #
class student:
    name = 'sahil'
    language = 'cpp'
    salary = 20000

# object 
get_student_info = student()
print(get_student_info.name, get_student_info.salary)

# create an object 
 
# object name = class name ()



# ------------------------------- function ----------------------------------------- #

class emp:
    salary = 12000
    name ='Sahil'
    surname = 'kamble'

    def getInfo(self):
        print(f'The name is : {self.name} and the last name is : {self.surname}')

sahil = emp()
print(sahil.salary, sahil.surname)

## there are two type of call function in class 

# ------------------------------- IMP --------------------------------- # 

self - this is important keyword in function (self)


# object_name.function_name()
sahil.getInfo()

# className.function_namr(object )
emp.getInfo(sahil)

# ------------------------------ static method --------------------------- # 

static method  - it method doesn't required self . it run without self


class student:
    language = 'python'
    name = 'Sahil Kamble'
    age = 18

    @staticmethod
    def getInfo(message):
        print(f'Good {message}')

s1 = student()
s1.getInfo('Morning')

