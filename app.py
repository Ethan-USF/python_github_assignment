print("Welcome to my Python program!")

money = input("How much money do you make? ")

try:
    money = float(money)
    more_money = money * 2
    print(f" If you double your money, you get: {more_money}")
except ValueError:
    print("Please enter a valid number for money.")
    exit()