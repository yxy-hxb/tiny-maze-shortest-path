import os
a=os.environ.get('MAKEFUN_INPUT_DIR','/input')
b,=os.listdir(a)
r=open(a+'/'+b)
next(r)
s=open(os.environ.get('MAKEFUN_OUTPUT_DIR','/output')+'/'+b[:-2]+'out','w')
for e in r:
  c,i=map(int,e.split());i+=1;e=r.read(c*i)
  n=[-(d in'S.')for d in e+i*' '];k=[e.find('E')]
  for j in k:
    for d in j+i,j-i,j-1,j+1:
      if n[d]<0:n[d]=n[j]+1;k+=[d]
  print(n[e.find('S')], file=s)
