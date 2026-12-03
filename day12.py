from collections import Counter
import math

list_of_IDs = []
with open('input.txt', 'r') as file:
    for line in file:
        list_of_IDs.append(int(line))

counts = Counter(list_of_IDs)
least_list = counts.most_common()[:-4:-1]
bottom_three = [n for n, c in least_list]
print(bottom_three, math.prod(bottom_three))