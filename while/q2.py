age = int(input('Enter your age : '))

while(age < 0):
    print('Your age cant be negative ')

    if age == ' ':
        print('You do not entered your age !!')
        age = int(input('Enter your age : '))

print(f'Your age is {age}')