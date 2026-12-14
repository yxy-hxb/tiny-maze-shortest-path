import os
f=os.environ.get('MAKEFUN_INPUT_DIR','/input')
n,=os.listdir(f)
f=open(f+'/'+n)
o=open(os.environ.get('MAKEFUN_OUTPUT_DIR','/output')+'/'+n[:-2]+'out','w')
next(f)
for s in f:
 r,c=map(int,s.split())
 c+=1
 s=f.read(r*c)
 b=[-(i in '.E') for i in s]+[0]*c
 a=[s.find('S')]
 for i in a:
  for j in i-c,i+c,i-1,i+1:
   if b[j]<0:b[j]=b[i]+1;a+=[j]
 print(b[s.find('E')],file=o)
