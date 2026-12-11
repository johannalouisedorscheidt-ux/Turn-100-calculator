

def show_when_100(name, age):
    year = 2026 + (100 - age)
    print(f"{name}, you will turn 100 in the year {year}.")


def main():
    name = ""
    age = 0

    while True:
        print("Welcome!")
        print("1. Enter your name and age")
        print("2. Show when you will turn 100")
        print("3. Exit")

        choice = input("> ")

        if choice == "1":
            name = input("Enter name: ")
            age = int(input("Enter age: "))

        elif choice == "2":
            if name != "":
                show_when_100(name, age)
            else:
                print("Please enter your name and age first.")

        elif choice == "3":
            print("Goodbye!")
            break

        else:
            print("Invalid choice, please try again!.")
            print("Please choose one of these numbers: 1, 2, or 3.")


main()

