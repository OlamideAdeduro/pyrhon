
number = input("Enter a number: ")

digit_count = len(number)

total = 0

for digit in number:
    power = int(digit) ** digit_count
    total = total + power

if total == int(number):
    print(number, "is an Armstrong number")
else:
    print(number, "is not an Armstrong number")
