import os,bisect
n=os.listdir('/input')[0]
d=map(int,open('/input/'+n).read().split())
for _ in[0]*next(d):
 a=[]
 for x in map(next,[d]*next(d)):i=bisect.bisect_left(a,x);a[i:i+1]=x,
 print(len(a),file=open('/output/'+n[:-2]+'out','a'))
