print("---Multiplication Table Generator---")

while True:
    # Get the number
    text = input("\nEnter a number (0 to exit): ")

    # Validate input
    if not text.isdigit():
        print("Please enter a valid positive number.")
        continue

    number = int(text)

    # Exit condition
    if number == 0:
        print("Goodbye!")
        break

    # Get the range
    limit_text = input("Up to which number? (press Enter for 10): ")

    if limit_text == "":
        limit = 10
    elif limit_text.isdigit() and int(limit_text) > 0:
        limit = int(limit_text)
    else:
        print("Invalid range. Please try again.")
        continue

    # Print the table
    print("\nMultiplication table of", number)
    print("-" * 25)
    for i in range(1, limit + 1):
        print(number, "x", i, "=", number * i)
    print("-" * 25)
