sheet = {}
while True:
    try:
        line = input().strip()
        if not line:
            break
        cell, value = line.split(maxsplit=1)
        col = cell[0]
        row = cell[1:]
        sheet[(col, row)] = value
    except EOFError:
        break
for key, value in sheet.items():
    print(key, value)