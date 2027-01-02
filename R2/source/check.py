from gears import *
import csv, trimesh as tm
from shapely.affinity import rotate,translate
from OCP.STEPControl import STEPControl_Reader
from OCP.TopAbs import TopAbs_SOLID
from OCP.TopExp import TopExp_Explorer
from OCP.BRepCheck import BRepCheck_Analyzer
log=[]
def say(t):print(t,flush=True);log.append(t)
for folder in ['print','fit','selection']:
    for f in sorted((root/folder).glob('*.stl')):
        mesh=tm.load_mesh(f)
        assert mesh.is_volume and mesh.body_count==1 and abs(mesh.bounds[0,2])<.0001, f
        say(f'{f.stem:24} closed, one solid   {mesh.extents.round(2)} mm')
def stepcheck(f,expected):
    reader=STEPControl_Reader();reader.ReadFile(str(f));reader.TransferRoots()
    it=TopExp_Explorer(reader.OneShape(),TopAbs_SOLID);n=0
    while it.More():
        assert BRepCheck_Analyzer(it.Current()).IsValid(),(f,n)
        n+=1;it.Next()
    assert n==expected,(f,n,expected)
    say(f'{f.name}: {n} STEP solids valid after re-import')
rows=list(csv.DictReader(open(root/'placement.csv')))
if '--fast' not in sys.argv:stepcheck(root/'assembly'/(model+'.step'),len(rows))
if '--fast' not in sys.argv:
    for folder in ['step','selection']:
        for f in sorted((root/folder).glob('*.step')):stepcheck(f,1)
def section(name,h,inside=False):
    mesh=tm.load_mesh(root/'print'/(name+'.stl'))
    sec=mesh.section([0,0,1],[0,0,h])
    v=sorted([sh.Polygon(p[:,:2]) for p in sec.discrete],key=lambda x:-x.area)
    x=v[int(inside)].simplify(.00001)
    assert x.is_valid and len(x.exterior.coords)>180
    return x
def rot(g,t):return rotate(g,t,origin=(0,0),use_radians=True)
say('Exported STL midplanes and all installed phases. Rotation is in the carrier frame.')
for i,(tag,s,p,N,m,w,z) in enumerate(stages):
    r=s+2*p
    ring=section(tag+'_ring',10,True)
    sun=section('A_carrier',26) if i else section('A_sun',10)
    pos=[v for v in rows if v['ID']==tag+'_planet']
    assert len(pos)==N and (r+s)%N==0
    assert abs((1+r/s)-ratios[i])<1e-8
    for j in [.10,.08,.15]:
        g=section(tag+'_planet' if j==lash else '../selection/'+tag+f'_planet_{j:.2f}',3.3)
        a=b=100
        for v in pos:
            x,y,q=[float(v[n]) for n in ('X','Y','theta')]
            assert abs(np.hypot(x,y)-m*(s+p)/2)<1e-7
            for t in np.linspace(0,2*pi/r,121):
                gp=translate(rot(g,q-t*r/p),x,y)
                gs=rot(sun,t*r/s)
                gr=rot(ring,-t)
                assert gs.disjoint(gp) and gr.contains(gp)
                a=min(a,gs.distance(gp));b=min(b,gr.boundary.distance(gp))
        say(f'{tag} j={j:.2f}: {N} planets x 121 samples. Min sun gap {a:.4f}, ring gap {b:.4f} mm.')
        assert min(a,b)>.025
assert np.prod(ratios)==20
bom=list(csv.DictReader(open(root/'BOM.csv')))
from collections import Counter
counts=Counter()
for r in bom:
    if r['Route']=='buy' and not r['ID'].startswith('REF_'):counts[r['Specification']]+=int(r['Qty'])
with (root/'stock.csv').open('w',newline='') as f:csv.writer(f).writerows([['Purchased item excluding motor and external fixtures','Quantity']]+sorted(counts.items()))
with (root/'prints.csv').open('w',newline='') as f:csv.writer(f).writerows([['Part','Qty','Note']]+[[r['ID'],r['Qty'],r['Specification']] for r in bom if r['Route']=='print'])
for k in ['print','buy']:
    parts=[r for r in bom if r['Route']==k and not r['ID'].startswith('REF_')]
    mass=sum(float(r['Estimated grams each'])*int(r['Qty']) for r in parts)
    say(f"{k}: {len(parts)} IDs, {sum(int(r['Qty']) for r in parts)} pieces, {mass:.2f} g estimate")
say('Excludes reference motor, brackets and external screws. Solid prints 1.03 g/cm3. Stock mass includes simplified envelopes.')
(root/'inspection'/'checks.txt').write_text('\n'.join(log))
