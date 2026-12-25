userInput = input('Enter a value :')

for i in userInput:
    if userInput == ' ':
        print('You did not entered a value !!!! ')
        userInput = input('Enter a value :')


print(f'Hello {userInput}')