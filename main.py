import os
from bisect import bisect_left

name = os.listdir('/input')[0]
f = open('/output/' + name[:-2] + 'out', 'w')
for line in list(open('/input/' + name))[2::2]:
    a = []
    for x in map(int, line.split()):
        i = bisect_left(a, x)
        a[i:i + 1] = [x]
    print(len(a), file=f)
