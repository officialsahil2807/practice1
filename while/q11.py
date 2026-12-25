count = 0
number = 74858

if number == 0:
    count = 1

else:
    number = abs(number)

    while number > 0:
        number = number // 10
        count +=1
print(count)
