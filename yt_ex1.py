with open('input.txt', 'r', encoding='utf-8') as infile:
    content = infile.read()
reversed_content = content.rstrip('\n')[::-1] + '\n'
with open('output.txt', 'w', encoding='utf-8') as outfile:
    outfile.write(reversed_content)