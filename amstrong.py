# Armstrong Number Checker
print("===== ARMSTRONG NUMBER CHECKER =====")

# TODO 1
number = input("Enter a number: ")

# TODO 2
digit_count = len(number)
print(f"Number of digits: {digit_count}")

total = 0

# TODO 3
for digit in number:
    power = int(digit) ** digit_count
    print(f"{digit} to the power {digit_count} = {power}")
    total += power

# TODO 4
print(f"Sum of the powers = {total}")

if total == int(number):
    print(f"{number} is an Armstrong number.")
else:
    print(f"{number} is not an Armstrong number.")