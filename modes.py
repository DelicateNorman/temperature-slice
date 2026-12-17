"""Exact integer convolution tests, including tied longest modes and stripe controls."""
from collections import Counter
from itertools import combinations,product
from random import Random
if not __debug__:raise ValueError("enable assertions")
O=(0,0)
def add(k,l):return (k[0]+l[0],k[1]+l[1])
def dot(k,l):return k[0]*l[0]+k[1]*l[1]
def det(k,l):return k[0]*l[1]-k[1]*l[0]
def norm(k):return dot(k,k)
def mul(F,G):
    H=Counter()
    for i,a in F.items():
        for j,b in G.items():H[add(i,j)]+=a*b
    return {i:a for i,a in H.items() if a}
def dn(k):return -k[0],-k[1]
def test(axes,seed):
    # P_k=-i*c_k and c_{-k}=-c_k. Strip out one i from each D.
    c={}
    for h,j in enumerate(axes):
        c[j]=1+(seed+h)%5
        c[dn(j)]=-c[j]
    p0=max(c,key=norm)
    # Frequency order sufficiently close to p0, distinct on this finite support.
    om=add((100000*p0[0],100000*p0[1]),(103,1))
    weight=lambda x:dot(x,om)
    assert len(set(map(weight,c)))==len(c)
    top=lambda F:max(F,key=weight)
    k=top(c)
    assert norm(k)==norm(p0)
    g={j:(a*j[0],a*j[1]) for j,a in c.items()}
    g[O]=(0,1)
    A=Counter()
    for i,a in g.items():
        for j,b in g.items():
            A[add(i,j)]+=dot(a,b)
    def D(F):
        T=Counter()
        for i,a in g.items():
            for j,b in F.items():T[add(i,j)]+=det(a,j)*b
        return {i:a for i,a in T.items() if a}
    A={j:a for j,a in A.items() if a}
    assert top(A)==add(k,k)
    B=D(A)
    if not any(j[0] for j in c):
        assert not B
        return "vertical"
    H={j:dot(a,j) for j,a in g.items() if j!=O}
    M=D(H)
    assert M and B
    square=mul(A,A)
    assert top(square)==add(top(A),top(A))
    # A separate derivative-of-quotient route: test D(A^2 / DA) leading term.
    def cross(A,B):
        Q=Counter(mul(D(A),B))
        Q.subtract(mul(A,D(B)))
        return {i:a for i,a in Q.items() if a}
    assert cross(M,B)  # multiplier elimination possible
    num=top(cross(square,B))
    td=add(top(B),top(B))
    rat=add(num,dn(td))
    other=[j for j in c if det(k,j)]
    if not other:
        assert top(B)==top(A)==rat
        return "stripe"
    l=top(other)
    assert weight(l)>0
    assert top(B)==add(add(k,k),l)
    assert B[top(B)]==2*det(k,l)*(dot(k,l)-norm(k))*c[k]**2*c[l]
    assert rat==add(add(add(k,k),k),dn(l))
    assert weight(rat)>2*weight(k)
    return "tied" if norm(l)==norm(k) else "distinct"

if __name__=="__main__":
    axes=[(a,b) for a,b in product(range(-3,4),repeat=2) if a>0 or a==0 and b>0]
    R=Random(3304)
    rows=Counter(test(pair,k) for k,pair in enumerate(combinations(axes,2)))
    rows.update(test([j],k) for k,j in enumerate(axes))
    rows.update(test(R.sample(axes,4),k) for k in range(200))
    assert min(rows[key] for key in ("vertical","stripe","tied","distinct"))>0
    print(sum(rows.values()),"supports including controls:",dict(rows))
