def reverse_words(text):
    words = text.split()
    reversed_words = words[::-1]
    print(" ".join(reversed_words))
user_text = input()
reverse_words(user_text)