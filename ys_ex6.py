import random
def generate_numbers(n):
    return [random.randint(0, 9) for _ in range(n)]
def write_to_file(filename, numbers):
    with open(filename, 'w', encoding='utf-8') as file:
        for num in numbers:
            file.write(f"{num}\n")
filename = input()
n = int(input())
lottery_numbers = generate_numbers(n)
write_to_file(filename, lottery_numbers)