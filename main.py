import pyttsx3

def speak(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()


print("Welcome to GenZ bank!")
speak("Welcome to GenZ bank!")


def show_balance():
    print(f"Your current balance is: ${balance:.2f}")
    speak(f"Your current balance is: ${balance:.2f}")

def deposit(balance):
    amount = print("Enter the amount to deposit: ")
    speak("Enter the amount to deposit: ")
    amount = float(input())

    if amount > 0:
        print(f"You have deposited ${amount:.2f}")
        speak(f"You have deposited ${amount:.2f}")
        return amount
    else:
        print("Invalid amount. Please enter a positive number.")
        speak("Invalid amount. Please enter a positive number.")
        return 0

def withdraw(balance):
    amount = print("Enter the amount to withdraw: ")
    speak("Enter the amount to withdraw: ")
    amount = float(input())

    if amount > balance:
        print("Insufficient funds. Please try again.")
        speak("Insufficient funds. Please try again.")
        return 0
    elif amount <= 0:
        print("Invalid amount. Please enter a positive number.")
        speak("Invalid amount. Please enter a positive number.")
        return 0
    else:
        print(f"You have withdrawn ${amount:.2f}")
        speak(f"You have withdrawn ${amount:.2f}")
        return amount

balance = 0
running=True
while running:
    print("What would you like to do?")
    print("1. Check balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")

    choice = print("Enter your choice: ")
    speak("What would you like to do? \n1. Check balance, \n2. Deposit, \n3. Withdraw, \n4. Exit")
    choice = input()

    if choice == "1":
        show_balance()
    elif choice == "2":
        balance += deposit(balance)
    elif choice == "3":
        balance -= withdraw(balance)
    elif choice == "4":
        print("Thank you for banking with GenZ bank!")
        speak("Thank you for banking with GenZ bank!")
        running = False
    else:
        print("Invalid choice. Please try again.")
        speak("Invalid choice. Please try again.")