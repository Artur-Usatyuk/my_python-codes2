import string
filename = input()
with open(filename, 'r', encoding='utf-8') as file:
    text = file.read().lower()
for char in string.punctuation:
    text = text.replace(char, '')
unique_words = list(set(text.split()))
print(unique_words)