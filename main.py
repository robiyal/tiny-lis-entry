import os,bisect
f=os.listdir('/input')[0]
d=map(int,open('/input/'+f).read().split())
for _ in[0]*next(d):
 a=[]
 for x in map(next,[d]*next(d)):j=bisect.bisect_left(a,x);a[j:j+1]=x,
 print(len(a),file=open('/output/'+f[:-2]+'out','a'))