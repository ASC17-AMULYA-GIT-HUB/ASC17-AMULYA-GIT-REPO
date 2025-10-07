def print_digits_in_words(number):
    words = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]
    number_str = str(number)
    if len(number_str) != 3 or not number_str.isdigit():
        print("Please provide a three-digit number.")
        return
    for digit in number_str:
        print(words[int(digit)])

# Example
print_digits_in_words(345)
# Expected Output:
# three
# four
# five
