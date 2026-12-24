import os,sys
I=os.getenv('MAKEFUN_INPUT_DIR') or os.getenv('INPUT_DIR') or '/input'
O=os.getenv('MAKEFUN_OUTPUT_DIR') or os.getenv('OUTPUT_DIR') or '/output'
_TABLES={}
def _tables(W):
    t=_TABLES.get(W)
    if t is None:
        full=(1<<W)-1
        eff=[(m^(m<<1)^(m>>1))&full for m in range(1<<W)]
        pop=[m.bit_count() for m in range(1<<W)]
        order=sorted(range(1<<W), key=pop.__getitem__)
        t=(eff,pop,order); _TABLES[W]=t
    return t
def solve(b,H,W):
    if W>H:
        b=[[b[y][x] for y in range(H)] for x in range(W)];H,W=W,H
    rows=[]
    for r in b:
        m=0
        for j,v in enumerate(r):
            if v:m|=1<<j
        rows.append(m)
    if not any(rows): return 0
    eff,pop,order=_tables(W)
    best=None
    for first in order:
        if best is not None and pop[first]>=best: break  # order is popcount-ascending: later masks are no better
        total=pop[first]
        if H==1:
            if rows[0]^eff[first]==0 and (best is None or total<best):best=total
            continue
        # Chase without copying rows: press[r] = rows[r-1] ^ eff[press[r-1]]
        # ^ press[r-2] (press[-1]=0). First chase step (r=1) has no press[-1]
        # term, so it is unrolled out of the loop. Final row must clear after
        # eff[press[H-1]]: rows[H-1]^eff[press[H-1]]^press[H-2]==0.
        state=rows[0]^eff[first]  # press[1]
        total+=pop[state]
        if best is not None and total>=best: continue
        if H==2:
            if rows[1]^eff[state]^first==0 and (best is None or total<best): best=total
            continue
        prev2=first; prev1=state
        for r in range(2,H):
            state=rows[r-1]^eff[prev1]^prev2
            total+=pop[state]
            if best is not None and total>=best: break
            if r==H-1:
                if rows[H-1]^eff[state]^prev1==0 and (best is None or total<best): best=total
                break
            prev2, prev1=prev1, state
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
