import sys,os,re
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from par_lib import *
def enc(t): return t.replace('\n','⏎').replace('\t','⇥')
os.makedirs('src',exist_ok=True)
for kind,limit in (('c',28000),('l',24000)):
    s,o=items(kind)
    chunks=[];cur=[];n=0
    for i,(p,t) in enumerate(o):
        cur.append((i,t));n+=len(t)
        if n>=limit: chunks.append(cur);cur=[];n=0
    if cur: chunks.append(cur)
    for ci,ch in enumerate(chunks,1):
        with open('src/%s%d.txt'%(kind,ci),'w',encoding='utf8') as f:
            for i,t in ch: f.write('%d\t%s\n'%(i,enc(t)))
    print(kind,len(o),[len(c) for c in chunks])
