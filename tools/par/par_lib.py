import json,os,re
R=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..'))
SKIPK={'id','color','lang','type'}
def flat(o,p,out):
    if isinstance(o,str): out.append((tuple(p),o))
    elif isinstance(o,dict):
        for k,v in o.items(): flat(v,p+[k],out)
    elif isinstance(o,list):
        for i,v in enumerate(o): flat(v,p+[i],out)
def isverse(o): return isinstance(o,dict) and set(o.keys())=={'ref','text'}
def items(kind):
    """list of (path,text) to translate; verse objects excluded"""
    src=json.load(open(R+'/%s.en.json'%('content' if kind=='c' else 'lang') if kind=='c' else R+'/lang-en.json'))
    out=[]
    def w(o,p):
        if isverse(o): return
        if isinstance(o,str):
            if p and p[-1] in SKIPK and kind=='c': return
            out.append((tuple(p),o))
        elif isinstance(o,dict):
            for k,v in o.items(): w(v,p+[k])
        elif isinstance(o,list):
            for i,v in enumerate(o): w(v,p+[i])
    w(src,[])
    return src,out
def setp(root,path,val):
    for k in path[:-1]: root=root[k]
    root[path[-1]]=val
