"""Extra tracks for the timeline page: visuals and captions -> work/timeline_extra.json"""
import json
G=[(0,4.9333,'Chicken clip, you on top'),(4.9333,9.2667,'30 gram rule graphic'),(9.2667,12.4,'Only you (joke)'),(12.4,21.1667,'Study + 0 / 25 / 100 g'),(21.1667,26.3667,'Gym mirror clip'),
(26.3667,27.1,'Only you'),(27.1,31.3667,'Your lunch'),(31.3667,33.6667,'Only you'),(33.6667,37.3,'Before / after photos'),(37.3,40.8667,'Only you'),(40.8667,45.1333,'Belt squat clip')]
P=json.load(open('work/phrases.json'))
json.dump({"tracks":[{"id":"gfx","label":"Visuals","items":[dict(id=f'g{i+1}',label=l,start=a,end=b,anchor='edit',detail=f'on screen {b-a:.1f} s') for i,(a,b,l) in enumerate(G)]},
{"id":"hook","label":"Text hook","items":[dict(id="h1",label="You're wasting your PROTEIN",start=0,end=4.9333,anchor="edit")]},
{"id":"cap","label":"Captions","items":[dict(id=f'p{i+1}',label=p['t'],start=p['s'],end=p['off'],anchor='edit') for i,p in enumerate(P)]}]},open('work/timeline_extra.json','w'),indent=0,ensure_ascii=False)
