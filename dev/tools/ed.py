import sys
import os
P=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','src.html')
s=open(P,encoding='utf-8').read()
def r(a,b,n=1):
    global s
    c=s.count(a)
    if c<1 or (n and c>1 and n==1): print('!!',c,a[:90]); 
    s=s.replace(a,b)
exec(open(sys.argv[1],encoding='utf-8').read())
open(P,'w',encoding='utf-8').write(s)
