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
def _solve_chase(b,H,W):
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
    if H==1:
        for first in order:
            if rows[0]^eff[first]==0: return pop[first]
        return -1
    for first in order:
        if best is not None and pop[first]>=best: break  # order is popcount-ascending: later masks are no better
        total=pop[first]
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
def _solve_gauss(b,H,W):
    n=H*W
    # Equation per cell: parity of presses on its cross == board bit.
    # Variable index: r*W+c. Gauss-Jordan over GF(2) with Python int masks.
    masks=[]; rhs=[]
    for r in range(H):
        for c in range(W):
            m=1<<(r*W+c)
            if r>0: m|=1<<((r-1)*W+c)
            if r+1<H: m|=1<<((r+1)*W+c)
            if c>0: m|=1<<(r*W+c-1)
            if c+1<W: m|=1<<(r*W+c+1)
            masks.append(m); rhs.append(b[r][c])
    pivots={}  # col -> row index (rows are in pivot order, pivot cols increasing)
    nm=len(masks)
    r=0
    for col in range(n):
        cb=1<<col
        sel=-1
        for i in range(r, len(masks)):
            if masks[i]&cb: sel=i; break
        if sel<0: continue
        if sel!=r:
            masks[r], masks[sel]=masks[sel], masks[r]
            rhs[r], rhs[sel]=rhs[sel], rhs[r]
        pivots[col]=r
        prow=masks[r]; prhs=rhs[r]
        for i in range(r+1, len(masks)):
            if masks[i]&cb:
                masks[i]^=prow; rhs[i]^=prhs
        r+=1
        if r==nm: break
    for m, v in zip(masks, rhs):
        if m==0 and v: return -1
    free=[c for c in range(n) if c not in pivots]
    # Particular solution with free vars = 0, back-substitute in reverse pivot order.
    part=0
    for col in sorted(pivots, reverse=True):
        ri=pivots[col]
        if rhs[ri] ^ ((masks[ri] & part).bit_count() & 1):
            part|=1<<col
    best=part.bit_count()
    if not free: return best
    basis=[]
    for f in free:
        vec=1<<f; fb=1<<f
        for col in sorted(pivots, reverse=True):
            ri=pivots[col]
            if (1 if masks[ri]&fb else 0) ^ (((masks[ri] & vec) & ~fb).bit_count() & 1):
                vec|=1<<col
        basis.append(vec)
    k=len(basis)
    vals=[part]*(1<<k)
    for combo in range(1, 1<<k):
        lsb=combo & -combo
        v=vals[combo ^ lsb] ^ basis[lsb.bit_length()-1]
        vals[combo]=v
        pc=v.bit_count()
        if pc<best: best=pc
    return best
def solve(b,H,W):
    if min(H,W) > 9:
        return _solve_gauss(b,H,W)
    return _solve_chase(b,H,W)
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
