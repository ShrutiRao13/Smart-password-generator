import random
print("\n🔐 SMART PASSWORD GENERATOR")
print("----------------------------")

letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '*', '+']

attempts = 0
max_attempts = 3
while attempts < max_attempts:
    mode = input("Choose mode (Custom / Auto): ").strip().lower()

    if mode == "custom":
        nr_letters = int(input("How many letters would you like in your password?\n"))
        nr_numbers = int(input("How many numbers would you like in your password?\n"))
        nr_symbols = int(input("How many symbols would you like in your password?\n"))
        break

    elif mode == "auto":
        strength_attempts = 0
        max_strength_attempts = 3
        valid = False
        while strength_attempts < max_strength_attempts:
            strength = input("Choose password strength: Weak / Medium / Strong: ").lower()
            if strength == "weak":
                nr_letters, nr_numbers, nr_symbols = 5, 1, 1
                valid = True
                break

            elif strength == "medium":
                nr_letters, nr_numbers, nr_symbols = 8, 2, 2
                valid = True
                break

            elif strength == "strong":
                nr_letters, nr_numbers, nr_symbols = 12, 3, 3
                valid = True
                break

            else:
                strength_attempts += 1
                print("Invalid strength. Try again.")
                print(f"Attempts left: {max_strength_attempts - strength_attempts}")

        if not valid:
            print("Too many invalid attempts. Defaulting to Medium password.")
            nr_letters, nr_numbers, nr_symbols = 8, 2, 2
        break

    else:
        attempts += 1
        print("Invalid mode")
        print(f"Attempts left: {max_attempts - attempts}")

else:
    print("Too many invalid attempts. Please try again some other time.")
    exit()

passwd = (random.choices(letters, k=nr_letters) +
    random.choices(numbers, k=nr_numbers) +
    random.choices(symbols, k=nr_symbols))
random.shuffle(passwd)
password = "".join(passwd)
print(f"Your generated password is: {password}")
