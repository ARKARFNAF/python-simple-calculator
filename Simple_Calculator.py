#Addition
while True:
    choice = input("Hello! I am coded to help you with simple calculations. A simple Calculator.Here are the calculations I can help you with.\n1.Addition (+)\n2.Subtraction (-)\n3.Multiplication (*)\n4.Division (/)\n5.Modulus (%)\n6.Exponent(**)\n7.End Program\nYour Input ---->")
    if choice == "1":
        while True:
            try:
                add_numbers = int(input("How many numbers do you want to add?\nYour Answer ---> "))
                if add_numbers < 2:
                    print("You need at least 2 numbers to add. ")
                    continue
                break
            except ValueError:
                print("Please give me a number.")

        total = 0
        for numbers in range(add_numbers):
            while True:
                try:
                    num = float(input(f"Enter your {numbers + 1} number: "))
                    break
                except ValueError:
                    print("Please give me numbers to add.")

            total += num
        print (f"\nYour total number is: {total}\n")

#Subtraction     
    elif choice == "2":
        while True:
            try:
                subtract_numbers = int(input("How many numbers do you want to subtract?\nYour Answer ---> "))
                if subtract_numbers < 2:
                    print("You need at least 2 numbers to subtract.")
                    continue
                break
            except ValueError:
                print("Please give me a number.")

        while True:
            try:
                subtracted_numbers = float(input("Enter the starting number to start subtract.\nYour Answer ---> "))
                break
            except ValueError:
                print("Please give me a number.")

        for numbers in range(subtract_numbers - 1):
            while True:
                try:
                    num = float(input(f"Enter your {numbers + 2} number: "))
                    break
                except ValueError:
                    print("Please give me numbers to subtract.")

            subtracted_numbers -= num
        print (f"\nYour remaining number is: {subtracted_numbers}\n")

#Multiplicaton
    elif choice == "3":
        while True:
            try:
                multiply_numbers = int(input("How many numbers do you want to multiply?\nYour Answer ---> "))
                if multiply_numbers < 2:
                    print("You need at least 2 numbers to multiply.")
                    continue
                break
            except ValueError:
                print("Please give me a number.")
        while True:
            try:
                multiplied_numbers = int(input("Enter the numbers you wish to multiply\nYour Answer ---> "))
                if multiplied_numbers == 0:
                    while True:
                        answer = input("Are you sure you want to multiply by 0?\nYour Answer ---> ").lower()
                        if answer == "y" or answer == "yes":
                            print("Ok then you're the boss.")
                            break
                        elif answer == "n" or answer == "no":
                            print("Enter the number again")
                            continue
                        else:
                            print("Please give me a yes or no.")
                    if answer == "n" or answer == "no":
                        continue
                break
            except ValueError:
                print ("Please give me a number.")
        for numbers in range(multiply_numbers - 1):
            while True:
                try:
                    num = float(input(f"Enter your {numbers + 2} number: "))
                    break
                except ValueError:
                    print("Please give me numbers to mulltiply.")

            multiplied_numbers *= num
        print (f"\nYour total number is: {multiplied_numbers}\n")

#Division
    elif choice == "4":
        while True:
            try:
                divide_numbers = int(input("How many numbers do you want to divide?\nYour Answer ---> "))
                if divide_numbers < 2:
                    print("You need at least 2 numbers to divide.")
                    continue
                break
            except ValueError:
                print("Please give me a number.")

        while True:
            try:
                division = float(input("Enter the number you wish to start dividing.\nYour Answer ---> "))
                if division == 0:
                    while True:
                        answer = input("Are you sure you want to divide by 0?\nYour Answer ---> ").lower()
                        if answer == "y" or answer == "yes":
                            print("Ok then you're the boss.")
                            break
                        elif answer == "n" or answer == "no":
                            print("Enter the number again")
                            continue
                        else:
                            print("Please give me a yes or no.")
                    if answer == "n" or answer == "no":
                        continue
                break
            except ValueError:
                print ("Please give me a number.")
        for numbers in range(divide_numbers - 1):
            while True:
                try:
                    num = float(input(f"Enter your {numbers + 2} number: "))
                    if num ==0:
                        print("Wait That's illegal! You cannot divide by 0. Please enter another number.")
                        continue
                    break
                except ValueError:
                    print("Please give me numbers to divide.")

            division /= num
        print (f"\nYour total number is: {division}\n")

#Modulus
    elif choice == "5":
        while True:
            try:
                modulus_numbers = int(input("How many numbers do you want to find the modulus of?\nYour Answer ---> "))
                if modulus_numbers < 2:
                    print("You need at least 2 numbers to find the modulus.")
                    continue
                break
            except ValueError:
                print("Please give me a number.")
        while True:
            try:
                modulus = float(input("Enter the number you wish to start finding the modulus of.\nYour Answer ---> "))
                break
            except ValueError:
                print ("Please give me a number.")
        for numbers in range(modulus_numbers - 1):
            while True:
                try:
                    num = float(input(f"Enter your {numbers + 2} number: "))
                    if num ==0:
                        print("Wait That's illegal! You cannot find the modulus by 0. Please enter another number.")
                        continue
                    break
                except ValueError:
                    print("Please give me numbers to find the modulus of.")
            modulus %= num
        print (f"\nYour total number is: {modulus}\n")

#Exponent
    elif choice == "6":
        while True:
            try:
                base = float(input("Enter the base number you wish to exponentiate.\nYour Answer ---> "))
                break
            except ValueError:
                print("Please give me a number.")
        while True:
            try:
                exponent = float(input("Enter the exponent number.\nYour Answer ---> "))
                break
            except ValueError:
                print("Please give me a number.")
        result = base ** exponent
        print (f"\nYour total number is: {result}\n")

#Exit Program
    elif choice == "7":
        print("Thank you for using Oose's simple calculator. Goodbye!")
        break
    
    else:
        print("Please enter number from 1- 7 please.")
