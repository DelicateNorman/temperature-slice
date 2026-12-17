"""Cross-check the slice algebra from raw velocity derivatives on exact local jets."""
import sympy as s
x,z,t=s.symbols('x z t',real=True)
if not __debug__:raise ValueError("assertions required")
def vec(a,b):return s.Matrix([a,b])
def grad(F):return vec(F.diff(x),F.diff(z))
def j(v):return vec(-v[1],v[0])
def curl(v):return v[1].diff(x)-v[0].diff(z)
def div(v):return v[0].diff(x)+v[1].diff(z)
def dot(a,b):return a.dot(b)
def adv(v,F):return v[0]*F.diff(x)+v[1]*F.diff(z)
def lap(F):return F.diff(x,2)+F.diff(z,2)
def det(v,w):return dot(j(v),w)
def small(v):return v.subs({x:0,z:0})
def exact(y):return small(s.expand(y))==0 if y.count_ops()<200 else s.cancel(small(y))==0

def check(S,T,f,h,lam,nu,mu,kappa):
    g=grad(S);b=j(g);A=dot(g,g);H=lap(S)
    D=lambda y:adv(b,y)
    e=lambda y:y.subs(t,S)
    V=j(grad(T));U=V+e(lam)*b
    q=dot(g,U);St=kappa*H-q
    w=e(f)*b
    wt=j(grad(e(f)*St))+(e(h)-mu*e(f))*b
    assert exact(div(wt)) and exact(dot(g,wt)+dot(w,grad(St)))
    raw=curl(wt+adv(U,w)+adv(w,U)-nu*lap(w)+mu*w)
    Y=D(V);B=D(b)
    L=dot(b,B);M=curl(B)
    assert exact(L-D(A)/2) and exact(M-D(H))
    C4=(kappa-2*nu)*A*H-2*nu*dot(g,grad(A))
    C5=(kappa-nu)*(H*H+2*dot(g,grad(H)))-nu*lap(A)+2*dot(b,Y)
    C6=(kappa-nu)*lap(H)+2*curl(Y)
    F=e(h.diff(t))*A+e(h)*H-nu*e(f.diff(t,3))*A**2
    F+=e(f.diff(t,2))*C4+e(f.diff(t))*C5+e(f)*C6
    F+=2*e((f*lam).diff(t))*L+2*e(f*lam)*M
    assert exact(F-raw)
    return [not exact(y) for y in (L,M,C4,C5,C6,e(f.diff(t,3)),F)]

def projection(S,T):
    U=j(grad(T));g=grad(S);b=j(g);A=dot(g,g)
    n=g/A
    D=lambda y:adv(b,y)
    N=lambda y:adv(n,y)
    v=dot(g,U)*n
    a=dot(U,b)/A
    r=-div(v)
    B=D(b);L=dot(b,B);M=curl(B)
    Y0=D(v)+r*b
    assert small(A)>0 and exact(D(a)-r)
    assert exact(D(N(a))-N(r)-div(n)*r)
    assert exact(curl(D(U))-curl(Y0)-a*M-N(a)*L-r/A*det(b,B))
    if small(L)!=0 and small(D(M/L))!=0:
        # Use the original, unreduced curl directly to recover the unknown a.
        c=s.Rational(-3,5)
        G=(curl(D(U))+c*dot(b,D(U))-curl(Y0)-c*dot(b,Y0)-r/A*det(b,B))/L
        rhs=D(G)-N(r)-div(n)*r-(c+M/L)*r
        assert exact(rhs-a*D(M/L))
        return True
    return False

if __name__=="__main__":
    rows=[];solved=0
    for a in (1,2,-3):
        S=z+a*x+x**2+2*x*z-z**2+x**3+a*z**3+x*z**2+x**4+z
        T=x+2*z+x**2*z-x*z**2+a*x**3-2*z**2
        for nu,kap in [(1,1),(1,2),(2,5)]:
            rows.append(check(S,T,1-2*t+3*t**2+t**3,2-t,1+3*t,nu,3,kap))
        solved+=projection(S,T)
    assert all(map(any,zip(*rows))) and solved>=2
    print(len(rows),"direct momentum/curl tests and",solved,"rational eliminations")
