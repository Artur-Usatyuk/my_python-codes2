def combine_and_sort(seq1, seq2):
    combined = seq1 + seq2
    return sorted(combined)
list1 = [int(x) for x in input().split()]
list2 = [int(x) for x in input().split()]
result = combine_and_sort(list1, list2)
print(*result)