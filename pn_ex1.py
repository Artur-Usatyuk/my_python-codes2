def first_and_last(numbers):
    return [numbers[0], numbers[-1]]
user_input = input().split()
nums = [int(x) for x in user_input]
result = first_and_last(nums)
print(result)