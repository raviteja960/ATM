# all-variables
passcode = 1111
attempts = 0
balance = 100.00


# Clean screen function
def cls():
    print('\n' * 10)


# Main menu function
def mainMenu():
    print("------------------------------")
    print("Select one of this options")
    print("1. Check my balance")
    print("2. Withdraw Money")
    print("3. Deposit Money ")
    print("0. Exit ")
    print("------------------------------")
    options()


def checkingBalance():
    cls()
    print("You currently have $" + str(round(balance,2)) + " in your account")
    returning()


def withdrawal():
    global balance
    cls()
    amount = float(input("How much would you like to withdraw?: $"))

    if balance >= amount:
        if amount > 0:
            balance = balance - amount
            print(" ")
            print("----------------------")
            print("Please take your money")
            print("----------------------")
            print("You currently have $" + str(round(balance,2)) + " in your account")
            returning()

        else:
            cls()
            print("------------------------------------------------------------------")
            print("Error ! Please only enter positive numbers. Returning to main menu")
            print("------------------------------------------------------------------")
            mainMenu()

    elif balance < amount:
        print(" ")
        print("--------------------------------------------------------------------")
        print("Error ! The amount you wish to withdraw is greater than your balance")
        print("--------------------------------------------------------------------")
        returning()

    else:
        print(" ")
        print(" ")
        print("I didn't understand your command")
        mainMenu()


# services function
def options():
    global balance
    selection = int(input("->: "))

    # option 1
    if selection == 1:
        checkingBalance()

    # Option 2
    elif selection == 2:
        withdrawal()

    # option 3
    elif selection == 3:
        cls()
        deposAmount = float(input("How much do you have to deposit? $"))

        if deposAmount > 0:
            balance = balance + deposAmount

            print(" ")
            print("-------------------------")
            print("You deposit was sucessful")
            print("-------------------------")
            print("You currently have $" + str(round(balance,2)) + " in your account")
            returning()

        else:
            cls()
            print("Error! Please only insert notes and coins")
            mainMenu()

    # option 4
    elif selection == 0:
        cls()
        print(" ")
        print("Thank You ! Please remove your card")
        exit()

    else:
        cls()
        print("------------------------------------------------")
        print("Error! Command not understood. Please try again")
        print("------------------------------------------------")
        mainMenu()

# Function to return to Main Menu or Removing card
def returning():
    response = input("Would you like to return to the main menu ?(Type 'yes' or 'no')").lower()

    if response == "yes":
        cls()
        mainMenu()

    elif response == "no":
        cls()
        print("Thank you ! Please remember to remove your card")
        exit()
    else:
        cls()
        print("-----> Error ! Command not understood. Please try again <-----")
        returning()

# Welcome screen
print(" ")
print("Hello ! Welcome to REBEL's bank")
print(" ")
print("Insert bank card and press any key to proceed")

input()

# passcode insertion process
while passcode == 1111:

    passcodeInsertion = input("Please insert your pin: ")
    print(" ")

    if passcodeInsertion == str(passcode):
        cls()
        passcode = False
        print("--------> Passcode Correct <-------")
        print(" ")
        mainMenu()

    elif attempts < 2:
        cls()
        print("Access Denied ! Wrong Passcode")
        attempts += 1

        print("------------------------------------------------")
        print(" ")
        print("Try again !! This is your " + str(attempts) + " attempt")

        print("------------------------------------------------")

    else:
        print(" ")
        print("Your card is unfortunately now blocked for 24hrs")
        exit()
