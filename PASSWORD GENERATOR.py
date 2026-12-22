import random

def generate_password(length):
    characters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ123456789&@#!$%()"
    password = ""

    for i in range(length):
        password += random.choice(characters)

    return password


def main():
    print("=" * 45)
    print("          PASSWORD GENERATOR")
    print("=" * 45)

    print("\n[1] Generate Password")
    print("[2] Exit")

    choice = input("\nSelect Option: ")

    if choice == "1":
        length = int(input("\nEnter Password Length: "))

        password = generate_password(length)

        print("\n" + "-" * 45)
        print("Generated Password:", password)
        print("-" * 45)

    elif choice == "2":
        print("\nExiting Password Generator...")

    else:
        print("\nInvalid Option!")


if __name__ == "__main__":
    main()

input()




