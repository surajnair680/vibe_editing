"""reel-35 cut list. Points set from the 10 ms envelope (env.py) and frame strips (strips.py), snapped to 30 fps."""
import json
F=lambda t: round(t*30)/30
S=[(19.667,22.667,"60 grams of protein अगर तुमने एक ही meal में खा लिया,"),
(23.033,24.967,"तो तुमने सारा protein waste कर दिया।"),
(29.733,34.067,"क्योंकि तुम्हारा body एक meal में सिर्फ 30 grams of protein ही absorb कर सकता है।"),
(46.767,49.867,"If your trainer told you this, then he is a piece of..."),
(70.067,72.8,"ये study में इन्होंने तीन लोगों से workout कराया।"),
(75.9,79.4,"उन्हें दिया 0 grams, 25 grams and 100 grams of milk protein."),
(83.133,85.9,"In the end, muscle growth response में कोई difference ही नहीं देखा।"),
(98.367,103.567,"So basically, you can be flexible about how much protein you consume and stop trying to be so meticulous."),
(109.467,113.467,"For example, मेरे current bulk में मैं lunch में ही 70 grams of protein खा लेता हूँ,"),
(122.967,126.267,"which is the majority of protein I need to consume throughout the day."),
(132.633,134.867,"And as you can see, this shit works."),
(143.0,147.967,"Total daily protein intake is what matters, not how it is distributed throughout the day."),
(152.0,155.2,"Building an amazing physique is so simple, you don't have to complicate it."),
(155.733,156.8,"See you in the next one.")]
t=0;o=[]
for a,b,x in S:
    a,b=F(a),F(b); o.append(dict(src_in=round(a,4),src_out=round(b,4),text=x,edit_in=round(t,4))); t+=b-a
json.dump(dict(fps=30,length=round(t,4),segments=o),open('work/cut_plan.json','w'),indent=1,ensure_ascii=False)
json.dump(dict(parts=["raw/take1.mp4"],offsets=[0],length=163.8333),open('work/parts.json','w'))
json.dump([dict(w=w['w'],s=w['s'],e=w['e']) for w in json.load(open('work/words.json'))],open('work/words_full.json','w'),ensure_ascii=False)
for g in o: print(f"{g['edit_in']:6.2f}  {g['src_in']:.2f}-{g['src_out']:.2f}  {g['text']}")
print('length',t)
