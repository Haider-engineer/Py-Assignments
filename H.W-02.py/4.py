number = int(input('Enter number: '))

last_digit = number % 10
remaining = number // 10

print('Last digit =', last_digit)
print('Number without last digit =', remaining)
