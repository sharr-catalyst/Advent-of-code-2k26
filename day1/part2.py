from collections import Counter
from math import prod

counts = Counter(open("input.txt").read().split())
bottom3 = [int(i) for i, _ in counts.most_common()[-3:]]
print(bottom3, prod(bottom3))

'''o/p
[631, 279, 926] 163021374'''
