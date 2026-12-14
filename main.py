import os
import bisect
fpath = os.listdir('/input')[0]
fh = open('/output/' + fpath[:-2] + 'out', 'w')
for line in list(open('/input/' + fpath))[2::2]:
    a = []
    for x in map(int, line.split()):
        i = bisect.bisect_left(a, x)
        a[i:i + 1] = x,
    print(len(a), file=fh)
