class employee:
    company = 'Microsoft'
    def show_info(self):
        print(f'Employee name is {self.name} and Employee salary is {self.salary}')

# class Programmer:  
#      company = 'Google'
#      def show_info(self):
#             print(f'Employee name is {self.name} and Employee salary is {self.salary}')

#      def show_language(self):
#           print(f'The name is {self.name} and he is good with {self.language} language')

class Programmer(employee):
    company = 'Google'
    def show_language(self):
          print(f'The name is {self.name} and he is good with {self.language} language')


a = employee()
b = Programmer()

b.name = 'sahil'
b.language = 'python'
print(a.company, b.company)
b.show_language()
