import os
import bisect
file = os.listdir('/input')[0]
f = open('/output/' + file[:-2] + 'out', 'w')
for line in list(open('/input/' + file))[2::2]:
    a = []
    for x in map(int, line.split()):
        i = bisect.bisect_left(a, x)
        a[i:i + 1] = x,
    print(len(a), file=f)
