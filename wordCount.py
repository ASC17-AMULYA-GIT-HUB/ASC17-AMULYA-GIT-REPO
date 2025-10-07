def word_count(text):
    words = text.split()
    return len(words)

input_text = "Sum of 12 and 20 is 32"
print("Word Count:", word_count(input_text))
