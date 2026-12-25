# constructor

class student:
    language = 'python'
    name = 'Sahil Kamble'
    age = 18

    @staticmethod
    def getInfo(message):
        print(f'Good {message}')

    def __init__(self):
        print('Hello from constructor')



s1 = student()
s1.getInfo('Morning')