numbers = open('nums.txt', 'r').read().splitlines()

reportList = []

for n in numbers:
    reportList.append([int(x) for x in n.split()])

matches = 0
for l in reportList:
    differences = []
    for n in range(1, len(l)):
        differences.append(l[n] - l[n-1])

    if all(-3 <= n < 0 for n in differences):
        matches += 1
    elif all(0 < n <= 3 for n in differences):
        matches += 1

print(matches)
