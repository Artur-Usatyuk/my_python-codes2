seq1 = set(map(int, input().split()))
seq2 = set(map(int, input().split()))
result = sorted(seq1 | seq2)
print(*result)