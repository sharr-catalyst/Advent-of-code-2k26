s = open("input2.txt").read().strip()
order = "roygbv"
pos = total = 0
for c in s:
    n = order.index(c)
    total += (n - pos) % 6 or 6
    pos = n
print(total)

'''o/p
3969'''
