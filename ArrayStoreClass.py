class ArrayStore:
    def __init__(self):
        self.numbers = []

    # 1. Accept 10 integers
    def accept_numbers(self):
        print("Enter 10 integers:")
        self.numbers = []
        while len(self.numbers) < 10:
            try:
                num = int(input(f"Enter integer {len(self.numbers) + 1}: "))
                self.numbers.append(num)
            except ValueError:
                print("Invalid input. Please enter an integer.")

    # 2a. Display all elements using a while loop
    def display_with_while(self):
        print("Displaying with while loop:")
        i = 0
        while i < len(self.numbers):
            print(self.numbers[i], end=' ')
            i += 1
        print()

    # 2b. Display all elements using a for loop
    def display_with_for(self):
        print("Displaying with for loop:")
        for num in self.numbers:
            print(num, end=' ')
        print()

    # 3. Sort the list in ascending order
    def sort_ascending(self):
        self.numbers.sort()
        print("List sorted in ascending order.")

    # 4. Count occurrences of a number
    def count_occurrences(self, number):
        count = self.numbers.count(number)
        print(f"{number} appears {count} time(s).")

    # 5. Insert a number at a specific position
    def insert_at(self, number, position):
        if 0 <= position <= len(self.numbers):
            self.numbers.insert(position, number)
            print(f"{number} inserted at position {position}.")
        else:
            print("Invalid position. Must be between 0 and", len(self.numbers))

    # 6. Return a new list containing only unique elements
    def get_unique_elements(self):
        unique = []
        for num in self.numbers:
            if num not in unique:
                unique.append(num)
        print("Unique elements:", unique)


# ------------------------
# Menu-Driven Program
# ------------------------

def main():
    store = ArrayStore()

    while True:
        print("\n=== ArrayStore Menu ===")
        print("1. Accept 10 integers")
        print("2. Display elements (while loop)")
        print("3. Display elements (for loop)")
        print("4. Sort list in ascending order")
        print("5. Count occurrences of a number")
        print("6. Insert a number at a position")
        print("7. Show unique elements")
        print("8. Show current list")
        print("9. Exit")

        choice = input("Enter your choice (1-9): ")

        if choice == '1':
            store.accept_numbers()
        elif choice == '2':
            store.display_with_while()
        elif choice == '3':
            store.display_with_for()
        elif choice == '4':
            store.sort_ascending()
        elif choice == '5':
            try:
                num = int(input("Enter number to count: "))
                store.count_occurrences(num)
            except ValueError:
                print("Please enter a valid number.")
        elif choice == '6':
            try:
                num = int(input("Enter number to insert: "))
                pos = int(input("Enter position (0-based index): "))
                store.insert_at(num, pos)
            except ValueError:
                print("Please enter valid numbers.")
        elif choice == '7':
            store.get_unique_elements()
        elif choice == '8':
            print("Current list:", store.numbers)
        elif choice == '9':
            print("Exiting program.")
            break
        else:
            print("Invalid choice. Please select from 1 to 9.")

# Run the program
if __name__ == "__main__":
    main()
