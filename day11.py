from collections import Counter
import math

list_of_IDs = []
with open('input.txt', 'r') as file:
    for line in file:
        list_of_IDs.append(int(line))

counts = Counter(list_of_IDs).most_common(3)
top_three = [n for n, c in counts]
print(top_three, math.prod(top_three))
