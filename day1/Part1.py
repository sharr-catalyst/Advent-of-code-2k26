from collections import Counter
from math import prod

ids = open("input.txt").read().split()
top3 = [int(i) for i, _ in Counter(ids).most_common(3)]
print(top3, prod(top3))

'''o/p
[943, 496, 122] 57062816'''
