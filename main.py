import os,bisect
d="/input/";o="/output/"
f,=os.listdir(d)
a=map(int,open(d+f).read().split()[1:])
o=open(o+f[:-2]+"out","w")
for n in a:
 p=[]
 while n:n-=1;j=bisect.bisect_left(p,x:=next(a));p[j:j+1]=x,
 print(len(p),file=o)