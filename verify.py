# Verificador independiente: grafo sin K4 y todo conjunto de 9 vértices contiene un triángulo.
import sys, itertools
n=int(sys.argv[2]); s=int(sys.argv[3])
adj=[0]*n
for line in open(sys.argv[1]):
    if line.strip():
        a,b=map(int,line.split()); assert a!=b; adj[a]|=1<<b; adj[b]|=1<<a
E_=sum(bin(x).count('1') for x in adj)//2
# sin K4
for a,b in itertools.combinations(range(n),2):
    if adj[a]>>b&1:
        c=adj[a]&adj[b]
        for v in range(n):
            if c>>v&1 and adj[v]&c: sys.exit('hay K4')
# mayor conjunto sin triángulos, por búsqueda exhaustiva con poda
best=0
def tri_free_add(S,v):
    m=adj[v]&S
    while m:
        u=(m&-m).bit_length()-1
        if adj[u]&m: return False
        m&=m-1
    return True
def rec(S,size,cand):
    global best
    if size>best: best=size
    if size+bin(cand).count('1')<=best: return
    while cand:
        v=(cand&-cand).bit_length()-1; cand&=cand-1
        if tri_free_add(S,v): rec(S|1<<v,size+1,cand)
        if size+bin(cand).count('1')<=best: return
rec(0,0,(1<<n)-1)
print('n',n,'aristas',E_,'sin K4: sí','mayor conjunto sin triángulos:',best,'-> todo conjunto de',s,'tiene triángulo:',best<s)
