"""python3 versions/work/mattes.py k n : cut-outs for the beats the original showed without him (cache only, same recipe as work/comp.py)"""
import sys; sys.path.insert(0,'work'); import comp
k,n=int(sys.argv[1]),int(sys.argv[2]); F=list(range(1354)); import os
F=[i for i in F if not os.path.exists(f'work/matte/{i:05d}.png')]; F=F[len(F)*k//n:len(F)*(k+1)//n]
for j,i in enumerate(F):
    comp.matte(i/30)
    if j%40==0: print(j,len(F),flush=True)
