numbers = open('nums.txt', 'r').read().splitlines()

reportList = []

for n in numbers:
    reportList.append([int(x) for x in n.split()])

matches = 0
for l in reportList:
    for i in range(len(l)):
        modified = l[:i] + l[i + 1:]
        differences = []
        for n in range(1, len(modified)):
            differences.append(modified[n] - modified[n-1])

        if all(-3 <= n < 0 for n in differences):
            matches += 1
            break
        elif all(0 < n <= 3 for n in differences):
            matches += 1
            break



print(matches)
