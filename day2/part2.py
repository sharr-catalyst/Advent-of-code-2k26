from collections import Counter

order = "roygbv"
cnt = Counter(open("input2.txt").read().strip())
pos = total = 0
for _ in range(sum(cnt.values())):
    dist = lambda c: (order.index(c) - pos) % 6 or 6
    best = max((c for c in cnt if cnt[c] > 0), key=dist)
    total += dist(best)
    pos = order.index(best)
    cnt[best] -= 1
print(total)

'''o/p
6463'''
