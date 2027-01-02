"""Wrist20 R2. Units are mm and radians. Internal contours bound the empty space."""
import numpy as np, shapely as sh
from math import pi,cos,sin
from pathlib import Path
from functools import lru_cache
import sys
base=Path(__file__).resolve().parents[1]
model='Wrist20-R2'
root=base
ratios=[5,4];ratio=20
# stage, teeth, planet count, module, cage opening, rear cage z
stages=[('A',12,18,3,1.34,14.4,35.),('B',12,12,4,1.78,19.4,75.6)]
def pressure(m):return np.deg2rad(22.)
def addm(n):return .91 if n<32 else -.78
def ded(m):return 1.15
def bias(n):return 0.
lash=.10
def pattern(n,r,phi=0):
    return [complex(r*np.exp(1j*(2*pi*k/n+phi))) for k in range(n)]
def inv(a):return np.tan(a)-a
@lru_cache(None)
def shape(n,m,internal=False,j=lash):
    alpha=pressure(m)
    rp=n*m/2;rb=rp*cos(alpha)
    lo=rp+m*(addm(n) if internal else -ded(m))
    hi=rp+m*(ded(m) if internal else addm(n))
    rs=np.linspace(max(rb,lo),hi,24)
    a=pi/(2*n)+bias(n)/(2*rp)+(inv(alpha)-inv(np.arccos(np.minimum(1,rb/rs))))-(-1 if internal else 1)*j/(4*rp)
    # Internal tooth spaces centered offset by parity for odd planets.
    if lo<rb:rs=np.r_[lo,rs];a=np.r_[a[0],a]
    assert a.min()>0 and a.max()<pi/n
    def arc(r,p,q):return r*np.exp(1j*np.linspace(p,q,10,endpoint=False)[1:])
    one=np.r_[rs*np.exp(-1j*a),arc(hi,-a[-1],a[-1]),(rs*np.exp(1j*a))[::-1],arc(lo,a[0],2*pi/n-a[0])]
    pts=np.hstack([one*np.exp(1j*(k*2+int(internal and n%2==0))*pi/n) for k in range(n)])
    g=sh.Polygon(np.c_[pts.real,pts.imag])
    assert g.is_valid
    # Rounded valleys and tooth tips. Check the resulting contour independently.
    if internal:g=g.buffer(-.28,quad_segs=6).buffer(.28,quad_segs=6).buffer(.085,quad_segs=5).buffer(-.085,quad_segs=5)
    else:g=g.buffer(.28,quad_segs=6).buffer(-.28,quad_segs=6).buffer(-.085,quad_segs=5).buffer(.085,quad_segs=5)
    g=g.simplify(.003,preserve_topology=True)
    assert g.is_valid and g.geom_type=='Polygon'
    return g
def phase(i,s,p,N):return ((1+p%2)*pi/p+2*pi*i/N*(1+s/p))%(2*pi/p)
