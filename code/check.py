from math import sqrt
def parts(c,start=1):
    if not c: yield ()
    for a in range(start,c+1):
        for p in parts(c-a,a):yield (a,)+p
n=0
for c in range(2,41):
    for p in parts(c):
        if len(p)>1:
            n+=1
            t=sum(x*(c-x) for x in p)
            assert sum(x*(t-x*(c-x)) for x in p)==sum(x*(c-x)**2 for x in p)>=c*(c-1)
print(n,'partitions')
def count(v,S,dirs):
    assert sum(a!=b for a,b in zip(dirs,dirs[1:]))<=2
    if len(S)==16:return 1
    x,y=v
    return 1+sum(count(w,S|{w},dirs+([w[0]-x] if w[0]!=x else [])) for w in [(x-1,y),(x+1,y),(x,1-y)] if w not in S)
print(count((0,0),{(0,0)},[]),'prefixes including empty')
for d in range(3,81):
    z=(1+sqrt(4*d-7))/2
    for m in range(1,d):
        for c in range(m,d-m+1):
            r=d-m-c
            if r or m>=2: assert c*m*(1+r/z)**2>=z*z-1e-10
    for u in range(1,d):
        for m in range(u+1,d-u):
            for c in range(m-u,d-u-m+1):
                r=d-m-u-c
                assert min(u*(z+r)+c*m,m*(z+r)+c*u)>=z*z-1e-10
print('degree 3 through 80')
