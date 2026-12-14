
import mymath

while True:
    print("\n===== MATHEMATICAL FUNCTIONS =====")
    print("1. Factorial")
    print("2. Check Prime Number")
    print("3. Reverse Number")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        n = int(input("Enter a number: "))
        print("Factorial:", mymath.factorial(n))

    elif choice == "2":
        n = int(input("Enter a number: "))
        if mymath.is_prime(n):
            print(n, "is a prime number")
        else:
            print(n, "is not a prime number")

    elif choice == "3":
        n = int(input("Enter a number: "))
        print("Reversed number:", mymath.reverse_number(n))

    elif choice == "4":
        print("Program closed.")
        break

    else:
        print("Invalid choice!")
