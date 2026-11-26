def sort_by_length(text):
    words = text.split()
    sorted_words = sorted(words, key=len)
    return " ".join(sorted_words)
user_text = input()
print(sort_by_length(user_text))