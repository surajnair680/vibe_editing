import sys; sys.path.insert(0,'.')
exec(open('annotate2.py').read().split("L1='0:00")[0])
L1='0:00 to 0:04\n"Gym mein sabse badi galti hai\nhar din bade goal ko dekhna"\n'
L2='0:04 to 0:06\n"kyunki wo goal\nitna door lagta hai"\n'
L3='0:06 to 0:08\n"ki tum beech mein hi\nquit kar dete ho"\n'
def e1(d):
    boxtext(d,(77,48,330,98),'Biggest gym mistake',30)
board('hook3_p1.png','hook3_p1_board.png','Hook 3, Package 1: staircase to the goal',e1,
 [L1+'Glowing dream you on top, you at\nthe bottom looking up',L2+'Camera pulls back, stairs stretch\nup forever',L3+'You sit down halfway and stop'])
def e2(d):
    pill(d,300,80,'Stop staring at the goal',30,(255,255,255),(200,40,40))
board('hook3_p2.png','hook3_p2_board.png','Hook 3, Package 2: frame collapse',e2,
 [L1+'Your training clip, full screen',L2+'Clip shrinks to a tiny box, giant\ngoal silhouette behind it',L3+'Box goes black'])
def e3(d):
    pill(d,310,75,'Your goal is too far',30,(255,255,255),(200,40,40))
board('hook3_p3.png','hook3_p3_board.png','Hook 3, Package 3: the goal that runs away (vertigo zoom)',e3,
 [L1+'You facing the goal poster',L2+'Vertigo zoom, hallway stretches,\nposter shrinks far away',L3+'You turn and walk away'])
def e4(d):
    for x in (62,557,1057):
        boxtext(d,(x,74,x+190,114),'Your goal',28); boxtext(d,(x,510,x+190,548),'You, today',28)
board('hook3_p4.png','hook3_p4_board.png','Hook 3, Package 4: split, the goal drifts away',e4,
 [L1+'Top: glowing goal. Bottom: you\nlooking up',L2+'Goal drifts up and shrinks',L3+'Goal is a dot, you walk out'])
