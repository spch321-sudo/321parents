import re,sys
def patch(path,reps):
    s=open(path,encoding='utf8').read()
    for old,new,cnt in reps:
        n=s.count(old)
        if n!=cnt: raise SystemExit('%s: expected %d got %d: %s'%(path,cnt,n,old[:80]))
        s=s.replace(old,new)
    open(path,'w',encoding='utf8').write(s)
patch('xz2.js',[
("    if (/^en/i.test(v)) return 'en';","    if (/^(en|ko|ja|id|ceb)/i.test(v)) return 'en';",1),
("  const L3 = (a, b, c) => { const l = lg(); return l === 'en' ? c : (l === 'zs' ? b : a); };",
"  const isKo = () => { try { return /^(ko|ja|id|ceb)$/.test(document.documentElement.getAttribute('lang')); } catch (e) { return false; } };\n  const L3 = (a, b, c) => { const l = lg(); return l === 'en' ? (window.KOT ? window.KOT(c) : c) : (l === 'zs' ? b : a); };\n  const KX = (k, t) => { const o = window.KOXZ; return (isKo() && o && o[k]) ? o[k] : null; };",1),
("  X.audName = k => (D.NAME[lg()] || D.NAME.zh)[k];","  X.audName = k => ((KX('NAME') || D.NAME[lg()] || D.NAME.zh))[k];",1),
("  X.audHint = k => (D.HINT[lg()] || D.HINT.zh)[k];","  X.audHint = k => ((KX('HINT') || D.HINT[lg()] || D.HINT.zh))[k];",1),
("  X.lenName = k => (D.LENNAME[lg()] || D.LENNAME.zh)[k];","  X.lenName = k => ((KX('LENNAME') || D.LENNAME[lg()] || D.LENNAME.zh))[k];",1),
("  X.skName = k => (D.SKNAME[lg()] || D.SKNAME.zh)[k];","  X.skName = k => ((KX('SKNAME') || D.SKNAME[lg()] || D.SKNAME.zh))[k];",1),
("    if (a === 'seeker') { const b = D.QBANK20SK[X.skbg()]; if (b) return b[l] || b.zh; }\n    const q = D.QBANK20[a]; return q ? (q[l] || q.zh) : [];",
 "    if (a === 'seeker') { const b = D.QBANK20SK[X.skbg()]; const kb = KX('QBANK20SK'); if (b) return (kb && kb[X.skbg()]) || b[l] || b.zh; }\n    const q = D.QBANK20[a]; const kq = KX('QBANK20'); return q ? ((kq && kq[a]) || q[l] || q.zh) : [];",1),
("  X.followups = () => { const l = lg(); return ((D.FU[l] || D.FU.zh)[X.aud()]) || []; };","  X.followups = () => { const l = lg(); return (((KX('FU') || D.FU[l] || D.FU.zh))[X.aud()]) || []; };",1),
])
patch('xzm.js',[
("    if (l === 'en') return en;","    if (l === 'en') return window.KOT ? window.KOT(en) : en;",1),
("    lang: function () { var l = g(function () { return L(); }, 'zh'); return l === 'en' ? 'en' : (l === 'zs' ? 'sc' : 'tc'); },",
 "    lang: function () { var l = g(function () { return L(); }, 'zh'); return (l === 'en' || l === 'ko' || l === 'id' || l === 'ceb') ? 'en' : (l === 'zs' ? 'sc' : 'tc'); },",1),
("    lang: function () { var l = document.documentElement.lang || ''; return /^en/i.test(l) ? 'en' : (/Hans|CN/i.test(l) ? 'sc' : 'tc'); },",
 "    lang: function () { var l = document.documentElement.lang || ''; return /^(en|ko|id|ceb)/i.test(l) ? 'en' : (/Hans|CN/i.test(l) ? 'sc' : 'tc'); },",1),
("        u.lang = l === 'en' ? 'en-US' : (l === 'zs' ? 'zh-CN' : 'zh-TW'); u.rate = 1;",
 "        u.lang = (window.XSPEAK && window.XSPEAK()) ? window.XSPEAK() : l === 'en' ? 'en-US' : (l === 'zs' ? 'zh-CN' : 'zh-TW'); u.rate = 1;",1),
("t += (t && /^en/i.test(document.documentElement.lang || '') ? ' ' : '') + X.sentText(all[j]);","t += (t && /^(en|ko|id|ceb)/i.test(document.documentElement.lang || '') ? ' ' : '') + X.sentText(all[j]);",1),
])
print('ok')
