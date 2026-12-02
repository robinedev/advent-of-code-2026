from collections import Counter
from math import prod

# takes every space and seperates it in list to be accounted for 
print("Enter IDs: ")

numbers = []
while True:
    line = input().strip()

    if not line:
        break

    numbers.append(int(line))
topThree = [number for number, count in Counter(numbers).most_common(3)]

print("Top 3 common::", *topThree)
print("Total Product:", prod(topThree))
