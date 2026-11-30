import sys,os,re,json,glob
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from par_lib import *
B=os.environ.get('BIBLE','/home/claude/spch321-sudo/bible')
NK={'ko':'ko','ja':'ja','id':'idn','ceb':'cbn'}
def books(l):
    s=open('%s/lang-%s.js'%(B,l),encoding='utf8').read()
    m=re.search(r'P\.books = (\{.*?\});\n',s,re.S) or re.search(r'P\.books = (\{.*?\})\s*;',s,re.S)
    d=json.loads(m.group(1)); return {k:v[NK[l]] for k,v in d.items()}
_BK={}
def bk(l):
    if l not in _BK:
        t={}
        for part in ['law','hist','poet','proph','nt']: t.update(json.load(open('%s/bible.%s.%s.json'%(B,l,part))))
        _BK[l]=t
    return _BK[l]
def verses_of(l,book,ch):
    out={};cur=None
    for para in bk(l)[book][ch-1]:
        i=1 if (para and isinstance(para[0],str)) else 0
        while i+1<len(para):
            n,t=para[i],para[i+1]
            if isinstance(n,int) and isinstance(t,str):
                if n>0: cur=n
                if cur is not None and (n>0 or para[0]!='d'): out.setdefault(cur,[]).append(t)
                i+=2
            else: i+=1
    return out
def verse(l,ref):
    m=re.match(r'^(.+?) (\d+):(\d+)(?:-(\d+))?$',ref)
    b,c,v1,v2=m.group(1),int(m.group(2)),int(m.group(3)),m.group(4)
    key=b.replace(' ','')
    if key=='Psalm': key='Psalms'
    vs=verses_of(l,key,c)
    rng=range(v1,int(v2 or v1)+1)
    txt=' '.join(' '.join(x.strip() for x in vs.get(v,[])) for v in rng).strip()
    bn=books(l)[key]
    lab=bn+' '+str(c)+':'+str(v1)+('-'+v2 if v2 else '')
    return lab,txt
def dec(t): return t.replace('⏎','\n').replace('⇥','\t')
def build(l,kind):
    src,its=items(kind)
    tr={}
    for f in sorted(glob.glob('tr/%s/%s*.txt'%(l,kind))):
        for ln in open(f,encoding='utf8').read().split('\n'):
            if not ln.strip(): continue
            i,t=ln.split('\t',1); tr[int(i)]=dec(t)
    miss=[i for i in range(len(its)) if i not in tr]
    if miss: raise SystemExit('missing %s %s: %s'%(l,kind,miss[:10]))
    out=json.loads(json.dumps(src))
    for i,(p,t) in enumerate(its): setp(out,p,tr[i])
    if kind=='c':
        out['lang']=l
        def w(o):
            if isverse(o):
                lab,txt=verse(l,o['ref']); o['ref']=lab; o['text']=txt
            elif isinstance(o,dict):
                for v in o.values(): w(v)
            elif isinstance(o,list):
                for v in o: w(v)
        w(out)
    return out
if __name__=='__main__':
    l=sys.argv[1]
    c=build(l,'c'); json.dump(c,open(R+'/content.%s.json'%l,'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
    print('content',l,'ok')
