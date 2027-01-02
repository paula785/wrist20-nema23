"""1:1 clocking diagrams from generated involutes, view toward motor."""
from gears import *
from shapely.affinity import rotate,translate
def path(poly):
    return 'M'+'L'.join('%.3f %.3f'%(x,y) for x,y in poly.exterior.coords)+'Z'
for i,(k,s,p,N,m,w,z) in enumerate(stages):
    r=s+2*p
    D=m*(s+p)/2
    ink='#18344a'
    svg=[f'<svg xmlns="http://www.w3.org/2000/svg" width="112mm" height="123mm" viewBox="0 0 112 123"><rect width="112" height="123" fill="white"/>',
         f'<g font-family="Arial,sans-serif" fill="{ink}"><text x="6" y="9" font-size="5" font-weight="700">Wrist20   /   Stage {k}    {ratios[i]}:1</text>',
         '<text x="6" y="15" font-size="3.1">View toward motor   ·   +X right   ·   print at 100%</text>',
         '<g transform="translate(56 59) scale(1 -1)" stroke="#173547" stroke-width=".09">',
         f'<circle r="36.4" fill="#204962"/><path fill="white" d="{path(shape(r,m,True))}"/>',
         f'<path fill="#56cdbd" d="{path(shape(s,m))}"/>']
    for j,q in enumerate(pattern(N,D)):
        a=phase(j,s,p,N)
        g=translate(rotate(shape(p,m),a,origin=(0,0),use_radians=True),q.real,q.imag)
        svg.extend([f'<path d="{path(g)}" fill="#f7b955"/>', f'<circle cx="{q.real}" cy="{q.imag}" r="6.5" fill="#f5f8fa"/>',
                    f'<circle cx="{q.real}" cy="{q.imag}" r="2" fill="#60788e"/>',
                    f'<path d="M{q.real+5.2} {q.imag}h{p*m/2-4.5}" stroke="#a22b29" stroke-width=".4"/>'])
    for q in pattern(N,24.4 if i else 22.4,pi/N):svg.append(f'<circle cx="{q.real}" cy="{q.imag}" r="4.3" fill="#bfd6dd"/>')
    for q in pattern(4,40,pi/4 if i else 0):svg.append(f'<circle cx="{q.real}" cy="{q.imag}" r="1.7" fill="{ink}"/>')
    svg.extend(['<path d="M0 0H10" stroke="#a22b29" stroke-width=".45"/></g>',
        '<text x="6" y="102" font-size="3.2">Sun tooth to +X. Each red planet line points to a gap.</text>',
        '<text x="6" y="107" font-size="3.2">Blue discs show cage posts. Black dots show case ties.</text>',
        '<path d="M6 113v4m0 -2h100m0 -2v4" stroke="#173547" stroke-width=".3"/>',
        '<text x="56" y="121" font-size="3" text-anchor="middle">100 mm scale check</text></g></svg>'])
    (root/'inspection'/(k+'_phase.svg')).write_text(''.join(svg),encoding='utf8')
