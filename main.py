import os,sys
I=os.getenv('MAKEFUN_INPUT_DIR') or os.getenv('INPUT_DIR') or '/input'
O=os.getenv('MAKEFUN_OUTPUT_DIR') or os.getenv('OUTPUT_DIR') or '/output'
def solve(b,H,W):
    if W>H:
        b=[[b[y][x] for y in range(H)] for x in range(W)];H,W=W,H
    rows=[]
    for r in b:
        m=0
        for j,v in enumerate(r):
            if v:m|=1<<j
        rows.append(m)
    full=(1<<W)-1
    best=None
    for first in range(1<<W):
        st=rows[:]
        st[0]^=(first^(first<<1)^(first>>1))&full
        if H>1:st[1]^=first
        total=bin(first).count('1')
        for r in range(1,H):
            p=st[r-1]
            if p:
                st[r]^=(p^(p<<1)^(p>>1))&full
                if r+1<H:st[r+1]^=p
                total+=bin(p).count('1')
                if best is not None and total>=best:break
        else:
            if st[H-1]==0 and (best is None or total<best):best=total
    return -1 if best is None else best
os.makedirs(O,exist_ok=True)
for f in sorted(os.listdir(I)):
    if not f.endswith('.in'):continue
    data=open(I+'/'+f).read().split()
    it=iter(data);t=int(next(it));out=[]
    for _ in range(t):
        H=int(next(it));W=int(next(it))
        b=[[int(c) for c in next(it)] for _ in range(H)]
        out.append(str(solve(b,H,W)))
    open(O+'/'+f[:-3]+'.out','w').write('\n'.join(out)+'\n')
