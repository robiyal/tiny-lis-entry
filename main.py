import bisect, glob
n, = glob.glob('/input/*')
for line in list(open(n))[2::2]:
    rows = []
    for value in [int(token) for token in line.split()]:
        start = bisect.bisect_left(rows, value)
        rows[start:start + 1] = [value]
    print(len(rows), file = open(n.replace('in','out'),'a'))