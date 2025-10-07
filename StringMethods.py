text = "  Hello, Python World!  "
other = "hello, python world!"

# 1. Indexing
print(text[2])  
# Output: 'H' → Indexing returns the character at position 2 (whitespace is at index 0 and 1)

# 2. Membership test
print("Python" in text)  
# Output: True → Checks if 'Python' is a substring in text

# 3. len(text)
print(len(text))  
# Output: 24 → Total number of characters including spaces

# 4. find()
print(text.find("Python"))  
# Output: 9 → Returns the index where "Python" starts

# 5. Equality (==)
print(text == other)  
# Output: False → Case and whitespace differences make them unequal

# 6. Case-insensitive equality
print(text.strip().lower() == other.lower())  
# Output: True → Convert both to lowercase and remove extra spaces

# 7. join()
words = ['Join', 'these', 'words']
print(" ".join(words))  
# Output: 'Join these words' → Joins list elements with a space

# 8. rfind()
print(text.rfind("o"))  
# Output: 20 → Returns the last index where "o" appears

# 9. Slicing (text[start:end])
print(text[2:7])  
# Output: 'Hello' → Slices characters from index 2 to 6

# 10. lower()
print(text.lower())  
# Output: '  hello, python world!  '

# 11. upper()
print(text.upper())  
# Output: '  HELLO, PYTHON WORLD!  '

# 12. strip()
print(text.strip())  
# Output: 'Hello, Python World!' → Removes leading/trailing whitespace
