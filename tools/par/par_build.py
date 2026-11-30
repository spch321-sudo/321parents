import sys,os,json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import par_asm as a
from par_lib import R
EX={
'ko':{"If you want to think further, consider this. ":"조금 더 생각해 보면 이렇습니다. ","Let us pray together. ":"함께 기도합시다. ","Let us lay this out side by side.":"비교하면서 정리해 볼게요."},
'id':{"If you want to think further, consider this. ":"Jika ingin merenung lebih dalam, pertimbangkan ini. ","Let us pray together. ":"Mari kita berdoa bersama. ","Let us lay this out side by side.":"Mari kita susun ini berdampingan."},
'ceb':{"If you want to think further, consider this. ":"Kon gusto nimong hunahunaon pa, hunahunaa kini. ","Let us pray together. ":"Mag-ampo kita nga magkauban. ","Let us lay this out side by side.":"Atong ipahimutang kini nga magkatupad."},
'ja':{}}
for l in ['ko','ja','id','ceb']:
    c=a.build(l,'c'); json.dump(c,open(R+'/content.%s.json'%l,'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
    p=a.build(l,'l')
    m=json.load(open('/home/claude/321marriagelife/lang-%s.json'%l))
    t=dict(m['TOOLS']); t.update(EX[l])
    p['TOOLS']=t; p['XZ2']=m['XZ2']
    json.dump(p,open(R+'/lang-%s.json'%l,'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
    print(l,len(json.dumps(c)),len(json.dumps(p)))
