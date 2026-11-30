import re
P='index.html'
s=open(P,encoding='utf8').read()
def rep(old,new,cnt=1):
    global s
    n=s.count(old)
    if n!=cnt: raise SystemExit('expected %d got %d: %s'%(cnt,n,old[:90]))
    s=s.replace(old,new)
HEAD="<head><script>window.KOX_ON=function(){try{var a=document.documentElement.getAttribute('lang');return a==='ko'||a==='ja'||a==='id'||a==='ceb';}catch(x){return false;}};window.XSPEAK=function(){try{var a=document.documentElement.getAttribute('lang');return a==='ko'?'ko-KR':a==='ja'?'ja-JP':a==='id'?'id-ID':a==='ceb'?'fil-PH':'';}catch(x){return '';}};window.KOT=function(e){try{var m=window.KOMAP;return m&&window.KOX_ON()&&m[e]?m[e]:e;}catch(x){return e;}};</script><style>html[lang=ko] body,html[lang=ja] body,html[lang=id] body,html[lang=ceb] body{line-height:1.65}html[lang=ko] body{word-break:keep-all;overflow-wrap:break-word;font-family:-apple-system,\"Apple SD Gothic Neo\",\"Noto Sans KR\",\"Malgun Gothic\",sans-serif}html[lang=ja] body{font-family:-apple-system,\"Hiragino Sans\",\"Noto Sans JP\",\"Yu Gothic\",Meiryo,sans-serif}html[lang=id] body,html[lang=ceb] body{font-family:-apple-system,\"Segoe UI\",Roboto,\"Helvetica Neue\",Arial,sans-serif}.langswitch button{padding-left:.35em;padding-right:.35em}</style>"
rep("<head><meta charset=\"utf-8\">",HEAD+"<meta charset=\"utf-8\">")
# switch buttons
rep('<button data-lang="en">EN</button></div>','<button data-lang="en">EN</button><button data-lang="ko">한</button><button data-lang="ja">日</button><button data-lang="id">ID</button><button data-lang="ceb">CEB</button></div>')
rep('LANGS=["zh","zs","en"]','LANGS=["zh","zs","en","ko","ja","id","ceb"]')
rep('en:["en-US-AndrewNeural","en-US-EmmaNeural","en-US-BrianNeural"]}',
 'en:["en-US-AndrewNeural","en-US-EmmaNeural","en-US-BrianNeural"],ko:["ko-KR-SunHiNeural","ko-KR-InJoonNeural","ko-KR-HyunsuMultilingualNeural"],ja:["ja-JP-NanamiNeural","ja-JP-KeitaNeural","ja-JP-DaichiNeural"],id:["id-ID-GadisNeural","id-ID-ArdiNeural","id-ID-GadisNeural"],ceb:["fil-PH-BlessicaNeural","fil-PH-AngeloNeural","fil-PH-BlessicaNeural"]}')
# helpers
rep('function isEN(){return"en"===L()}',
 'function isEN(){var l=L();return"en"===l||"ko"===l||"id"===l||"ceb"===l}function isJA(){return"ja"===L()}function isX(){var l=L();return"ko"===l||"ja"===l||"id"===l||"ceb"===l}function XS(o){return o[L()]}')
# lang attribute
rep('t.setAttribute("lang","en"===L()?"en":"zs"===L()?"zh-Hans":"zh-Hant")','t.setAttribute("lang",isX()?L():"en"===L()?"en":"zs"===L()?"zh-Hans":"zh-Hant")')
# remaining "en"===L() -> isEN()
n=s.count('"en"===L()')
s=s.replace('"en"===L()','isEN()')
print('en===L replaced',n)
# fmtBig
rep('isEN()?t>=1e9?(t/1e9).toFixed(1)+" billion":t>=1e6?(t/1e6).toFixed(1)+" million":',
 'isEN()?t>=1e9?(t/1e9).toFixed(1)+XS({ko:"십억",id:" miliar",ceb:" bilyon"}).replace(/^(?=[십])/,""):t>=1e6?(t/1e6).toFixed(1)+XS({ko:" 백만",id:" juta",ceb:" milyon"}):')
s=s.replace('("zs"===L()?" 亿":" 億")','("zs"===L()?" 亿":" 億")')
rep('t>=1e4?(t/1e4).toFixed(1)+("zs"===L()?" 万":" 萬")','t>=1e4?(t/1e4).toFixed(1)+("zs"===L()||isJA()?" 万":" 萬")')
# native lang
rep('function nativeLang(){return isEN()?"en-US":isZS()?"zh-CN":"zh-TW"}','function nativeLang(){return window.XSPEAK()||(isEN()?"en-US":isZS()?"zh-CN":"zh-TW")}')
# ttsRef
rep('if(isEN())return e.replace(/\\.$/,"")+" chapter "+a+(n?" verses "+s+" to "+n:" verse "+s);',
 'if(isJA())return e+a+"章"+s+(n?"節から"+n+"節":"節");if(isEN()){var k=L();if("ko"===k)return e+" "+a+"장 "+s+(n?"절부터 "+n+"절":"절");if("id"===k)return e+" pasal "+a+(n?" ayat "+s+" sampai "+n:" ayat "+s);if("ceb"===k)return e+" kapitulo "+a+(n?" bersikulo "+s+" hangtod "+n:" bersikulo "+s);return e.replace(/\\.$/,"")+" chapter "+a+(n?" verses "+s+" to "+n:" verse "+s)}')
# ttsPrep ja: skip TTS_FIX
rep('eachA(TTS_FIX,(function(t){e=e.replace(t[0],t[1])}))','isJA()||eachA(TTS_FIX,(function(t){e=e.replace(t[0],t[1])}))')
# secLead
rep('isEN()?"If you want to think further, consider this. ":"如果想更多一點，可以這樣想。"','isEN()?KOT("If you want to think further, consider this. "):isJA()?"もう少し考えてみましょう。":"如果想更多一點，可以這樣想。"')
rep('isEN()?"Let us pray together. ":"讓我們一起禱告。"','isEN()?KOT("Let us pray together. "):isJA()?"一緒にお祈りしましょう。":"讓我們一起禱告。"')
rep('isEN()?"Next: "+n+". ":"接下來是「"+n+"」。"','isEN()?({ko:"다음은 "+n+"입니다. ",id:"Berikutnya: "+n+". ",ceb:"Sunod: "+n+". "}[L()]||"Next: "+n+". "):isJA()?"次は「"+n+"」です。":"接下來是「"+n+"」。"')
# sleep
rep("(isEN() ? ' min' : ' 分鐘')","XS({ko:'분',ja:'分',id:' menit',ceb:' ka minuto'})||(isEN() ? ' min' : ' 分鐘')")
# mdSpeak fillers
rep('var s=[e?"我們用一個對照來整理。":"Let us lay this out side by side."]','var s=[isJA()?"対比で整理してみましょう。":e?"我們用一個對照來整理。":KOT("Let us lay this out side by side.")]')
# XZ2 init
rep('lang:function(){return L()},aud:','lang:function(){var l=L();return"ko"===l||"ja"===l||"id"===l||"ceb"===l?"en":l},aud:')
rep('qsLabel:["對象範例題","对象范例题","Examples for me"]','qsLabel:["對象範例題","对象范例题",window.KOT("Examples for me")]')
# loadPack: sync maps
rep('function loadPack(t,e){','function syncX(){var p=I18N[L()]||{};window.KOMAP=p.TOOLS||null;window.KOXZ=p.XZ2||null}function loadPack(t,e){')
rep('(I18N[t]=a,e())','(I18N[t]=a,syncX(),e())')
# applyChrome: find start
m=re.search(r'function applyChrome\(\)\{',s); assert m
s=s[:m.end()]+'syncX();'+s[m.end():]
# lang321 map
rep('ko:"en",ja:"en",id:"en",ceb:"en"','ko:"ko",ja:"ja",id:"id",ceb:"ceb"')
# k3m lang
rep('if(/^en/.test(s))return"en"','if(/^(en|ko|ja|id|ceb)/.test(s))return"en"')
# version
s=re.sub(r'(var APPVER="[^"]*?)(")',r'\1-px1130\2',s,1)
open(P,'w',encoding='utf8').write(s)
print('ok')
