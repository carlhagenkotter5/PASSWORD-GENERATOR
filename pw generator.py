import random
import sys
import os
import colorama 
from colorama import Fore, Style 

colorama.init()
def clear_screen():
     os.system("cls")


 
def generate_password():
    letters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
    numbers = "0123456789"
    symbols = "!@#$%^&*?"
# ask the user
    while True:
        length = int(input("how many characters should your password be?"))

        if length < 8:
            print("password length too small, try again")
        elif length > 24: 
            print("password too long, please try again")
        else:
            break

    use_symbols= input("Use symbols? (y/n)")
    use_numbers= input("Use numbers? (y/n)")

    characters = letters
 
    if use_symbols == "y":
            characters += symbols
    if use_numbers == "y":
      characters += numbers
    password = ""

    for i in range(length):
        password += random.choice(characters)
    print(Fore.YELLOW + "Generated Password:")
    print(Fore.GREEN + password + Style.RESET_ALL)
    input("Press Enter to return to the menu...")

while True:
    clear_screen()

    print ("===========================")
    print (Style.BRIGHT + Fore.CYAN + "    Password Generator  " + Style.RESET_ALL )
    print ("===========================")
    
    print (Fore.GREEN +"1. Generate Password")
    print (Fore.RED +"2. Exit")

    choice = input(Fore.WHITE +"Choose an option:")
    if choice == "1":
        generate_password()
    elif choice == "2":
        print("goodbye.")
    else:
        print("invalid option.")
        

        print("generating password...")

