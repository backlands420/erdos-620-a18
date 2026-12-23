import itertools,time,threading
from pysat.solvers import Solver
from pysat.card import CardEnc,EncType
import sys
def run(n,s,T,fixdeg=None):
    ids={}; nv=[0]
    def new(): nv[0]+=1; return nv[0]
    x={}
    for p in itertools.combinations(range(n),2): x[p]=new()
    X=lambda a,b:x[(min(a,b),max(a,b))]
    C=[[-X(a,b) for a,b in itertools.combinations(q,2)] for q in itertools.combinations(range(n),4)]
    t={}
    for c in itertools.combinations(range(n),3):
        t[c]=new()
        for a,b in itertools.combinations(c,2): C.append([-t[c],X(a,b)])
    for S in itertools.combinations(range(n),s): C.append([t[c] for c in itertools.combinations(S,3)])
    L0=len(C)
    for i in range(n-1):
        cols=[k for k in range(n) if k not in(i,i+1)]
        eq=None
        for k in cols:
            a,b=X(i,k),X(i+1,k); g=[] if eq is None else [-eq]
            C.append(g+[-a,b]); e=new()
            C.append(g+[-a,-b,e]); C.append(g+[a,b,e]); eq=e
    C_lex=len(C)-L0
    if fixdeg is not None:
        d=fixdeg; C[:]=[c for c in C]
        C[:]=C[:len(C)-C_lex]
        for j in range(1,n): C.append([X(0,j)] if j<=d else [-X(0,j)])
        for S0 in itertools.combinations(range(d+1,n),s-1): C.append([t[c] for c in itertools.combinations(S0,3)])
        for a,b,c in itertools.combinations(range(1,d+1),3): C.append([-t[(a,b,c)]])
        card=CardEnc
        for v in range(1,n):
            enc=CardEnc.atmost([X(v,u) for u in range(n) if u!=v],bound=d,top_id=nv[0],encoding=EncType.seqcounter)
            nv[0]=max(nv[0],enc.nv); C.extend(enc.clauses)
        for i in range(1,n-1):
            if i==d: continue
            eq=None
            for k in range(n):
                if k in(i,i+1): continue
                a,b=X(i,k),X(i+1,k); g=[] if eq is None else [-eq]
                C.append(g+[-a,b]); e=new(); C.append(g+[-a,-b,e]); C.append(g+[a,b,e]); eq=e
    with Solver(name='cd195',bootstrap_with=C) as S:
        t0=time.time(); r=S.solve()
        if r:
            m=set(l for l in S.get_model() if l>0); E=[p for p,v in x.items() if v in m]
            open(f'graph_{n}_{s}_{fixdeg}.txt','w').write('\n'.join(f'{a} {b}' for a,b in E)+'\n')
        print(n,s,fixdeg,{True:'SAT',False:'UNSAT',None:'timeout'}[r],round(time.time()-t0,1),S.accum_stats().get('conflicts'),flush=True)
for d in map(int,sys.argv[3:]): run(int(sys.argv[1]),int(sys.argv[2]),0,d)
