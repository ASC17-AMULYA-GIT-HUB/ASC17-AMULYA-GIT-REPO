def multiplication_table(n):
    print("Using for loop:")
    for i in range(1, 11):
        print(f"{n} x {i} = {n * i}")

    print("\nUsing while loop:")
    i = 1
    while i <= 10:
        print(f"{n} x {i} = {n * i}")
        i += 1

    print("\nUsing do-while simulation:")
    i = 1
    while True:
        print(f"{n} x {i} = {n * i}")
        i += 1
        if i > 10:
            break

# Example usage
number = int(input("Enter a number: "))
multiplication_table(number)
