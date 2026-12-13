import os
n,=os.listdir('/input');a=open('/input/'+n).read().split();i=1;o=[]
for _ in range(int(a[0])):
 r,c=map(int,a[i:i+2]);i+=2;s=''.join(a[i:i+r]);i+=r
 m=int(s.translate(str.maketrans('#.SE','0111'))[::-1],2)
 f=1<<s.index('S');t=1<<s.index('E');v=f;d=0
 L=int(('0'*(c-1)+'1')*r,2);R=L<<c-1
 while f and not f&t:
  f=((f&~L)>>1|(f&~R)<<1|f>>c|f<<c)&m&~v;v|=f;d+=1
 o+=str(d)if f else'-1',
os.makedirs('/output',exist_ok=1)
open('/output/'+n[:-2]+'out','w').write('\n'.join(o))
