import bisect,glob
f=glob.glob('/input/*')[0]
w=open(f'/output/{f[7:-2]}out','w')
for s in[*open(f)][2::2]:
 d=[]
 for v in map(int,s.split()):i=bisect.bisect_left(d,v);d[i:i+1]=v,
 print(len(d),file=w)