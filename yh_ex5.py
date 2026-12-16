scores = {9: [], 10: [], 11: []}
with open('input.txt', 'r', encoding='utf-8') as infile:
    for line in infile:
        parts = line.split()
        if len(parts) >= 4:
            grade = int(parts[-2])
            score = int(parts[-2])
            if grade in scores:
                scores[grade].append(score)
winners = []
for grade in (9, 10, 11):
    max_score = max(scores[grade])
    winners.append(str(scores[grade].count(max_score)))
with open('output.txt', 'w', encoding='utf-8') as outfile:
    outfile.write(' '.join(winners) + '\n')