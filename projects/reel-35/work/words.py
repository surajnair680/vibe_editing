"""Hinglish captions: Scribe words through the cut, romanised by hand -> work/words_cut.json (edit times) and phrases."""
import json
TR={'अगर':'agar','तुमने':'tumne','एक':'ek','ही':'hi','में':'mein','खा':'kha','लिया,':'liya,','तो':'toh','सारा':'saara','कर':'kar','दिया।':'diya.',
'क्योंकि':'kyunki','तुम्हारा':'tumhara','सिर्फ':'sirf','सकता':'sakta','है।':'hai.','ये':'ye','इन्होंने':'inhone','तीन':'teen','लोगों':'logon','से':'se',
'कराया।':'karaya.','उन्हें':'unhe','दिया':'diya','कोई':'koi','नहीं':'nahi','देखा।':'dekha.','मेरे':'mere','मैं':'main','लेता':'leta','हूँ,':'hoon,'}
S=json.load(open('work/cut_plan.json'))['segments']; W=json.load(open('work/words.json')); o=[]; ph=[]
# phrases set by hand, one list per cut piece: number of words per phrase
T="""60 grams of protein/agar tumne ek hi/meal mein kha liya,
toh tumne saara/protein waste/kar diya.
kyunki tumhara body/ek meal mein/sirf 30 grams/of protein hi/absorb kar sakta hai.
If your trainer/told you this,/then he is/a piece of...
ye study mein/inhone teen logon se/workout karaya.
unhe diya/0 grams,/25 grams/and 100 grams/of milk protein.
In the end,/muscle growth response/mein koi difference/hi nahi dekha.
So basically,/you can be flexible/about how much/protein you consume/and stop trying/to be so meticulous.
For example,/mere current bulk mein/main lunch mein hi/70 grams of protein/kha leta hoon,
which is the majority/of protein I need/to consume/throughout the day.
And as you can see,/this shit works.
Total daily/protein intake/is what matters,/not how it is/distributed/throughout the day.
Building an/amazing physique/is so simple,/you don't have to/complicate it.
See you/in the next one.""".split("\n")
for k,g in enumerate(S):
    ws=[w for w in W if w['s']>=g['src_in']-.06 and w['s']<g['src_out']-.05]; r=[]
    for w in ws:
        t=TR.get(w['w'],w['w']); t='which' if t=='Which' else t; assert t.isascii(),t
        r.append(dict(w=t,s=round(max(0,w['s']-g['src_in']+g['edit_in']),3),e=round(min(w['e'],g['src_out'])-g['src_in']+g['edit_in'],3)))
    o+=r; print(k+1,len(r),' '.join(x['w'] for x in r))
    n=[len(x.split()) for x in T[k].split('/')]; i=0
    assert T[k].replace('/',' ')==' '.join(x['w'] for x in r),T[k]
    for m in n: ph.append(dict(t=' '.join(x['w'] for x in r[i:i+m]),s=r[i]['s'],e=r[i+m-1]['e'],seg=k)); i+=m
for a,b in zip(ph,ph[1:]):
    a['off']=b['s'] if b['seg']==a['seg'] else S[b['seg']]['edit_in']
ph[-1]['off']=45.1334
json.dump(o,open('work/words_cut.json','w')); json.dump(ph,open('work/phrases.json','w'),indent=0)
