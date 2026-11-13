text = input()
counts = {}
for char in text:
    counts[char] = counts.get(char, 0) + 1
for char, count in counts.items():
    if count > 1:
        print(char, count)