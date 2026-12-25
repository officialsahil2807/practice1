userName = input('Enter Your Name : ')


## while loop doesnt require else condition 
while userName == '':
    print('Your didnot enter your name !!!')
    userName = input('Enter Your Name : ')
print(f'Hello {userName}')

