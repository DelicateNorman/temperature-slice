"""Initial-jet ambiguity by direct scalar differentiation; sample and growth controls."""
from fractions import Fraction as Q
import sympy as s
if not __debug__:raise ValueError("enable assertions")
x,z,kap,nu,mu,gam=s.symbols("x z kappa nu mu gamma",positive=True)
S=z+s.sin(x)
theta=-gam*s.sin(x)
vel=s.Matrix([-s.sin(S),s.sin(S)*s.cos(x)])
def lap(a):return a.diff(x,2)+a.diff(z,2)
def adv(a,f):return a[0]*f.diff(x)+a[1]*f.diff(z)
def force(a):return kap*lap(theta)-adv(a,theta)+gam*a[1]
assert vel[0].diff(x)+vel[1].diff(z)==0
T=force(vel/2)
assert s.simplify(T-force(-vel/2))==0
assert s.simplify(T+kap*theta)==0
# The common initial nonlinear and buoyancy terms cancel.
wt=nu*lap(vel)-mu*vel
diff=-adv(vel,T)-adv(wt,theta)+gam*wt[1]
at=diff.subs({x:s.pi/4,z:-s.sqrt(2)/2})
assert s.simplify(at+nu*gam)==0
print("first derivative agrees, second derivative difference =",s.simplify(at))

# Unit third derivative bound: first differences on the second derivative
# use two successive box averages. Compare with an exact cubic for sharpness.
t,h,a,b,c=s.symbols("t h a b c",positive=True)
f=a+b*t+c*t**2+t**3/6
def at(t0):return f.subs(t,t0)
dd=(at(2*h)-2*at(h)+at(0))/h**2
assert s.expand(dd-2*c)==h
# Dropping the middle frame or misnormalizing the second difference is not valid.
bad=t*(t-2*h)
assert bad.subs(t,0)==bad.subs(t,2*h)==0 and bad.diff(t,2)==2
assert s.limit(h*dd,h,0)==0
print("cubic remainder = h; two-endpoint and scaling controls detected")

def density():
    tests=0
    for K in [Q(1,7),Q(2),Q(11),Q(5,9)]:
        for rho in [Q(1,1000),Q(2,17),Q(1,2),Q(1)]:
            L=2*K/rho
            for m in range(1,101):
                least=-((-m*rho)//2)
                assert least>=1 and (least-1)*2<m*rho<=least*2
                assert (m-least)*K-least*L<=-K*rho*m/2
                tests+=1
    print(tests,"exact block count comparisons")
density()
