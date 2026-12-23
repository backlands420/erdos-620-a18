# Segunda comprobación, por fuerza bruta directa: todos los 4-subconjuntos y todos los 9-subconjuntos.
import itertools, sys
E={frozenset(map(int,l.split())) for l in open(sys.argv[1]) if l.strip()}
n=18; e=lambda a,b: frozenset((a,b)) in E
k4=sum(all(e(a,b) for a,b in itertools.combinations(q,2)) for q in itertools.combinations(range(n),4))
bad=0
for S in itertools.combinations(range(n),9):
    if not any(e(a,b) and e(a,c) and e(b,c) for a,b,c in itertools.combinations(S,3)): bad+=1
print('K4:',k4,' conjuntos de 9 sin triángulo:',bad,' de',sum(1 for _ in itertools.combinations(range(n),9)))
