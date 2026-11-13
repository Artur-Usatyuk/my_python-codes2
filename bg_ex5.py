words = input().split()
lengths = {}
for word in words:
    length = len(word)
    lengths[length] = lengths.get(length, 0) + 1
for length in sorted(lengths):
    print(f"{length}: {lengths[length]}")