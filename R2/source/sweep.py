"""Conservative annular envelopes of vertical prismatic mesh slices, independently of viewer."""
from gears import *
import csv, trimesh as tm
from itertools import combinations
rows=list(csv.DictReader(open(root/'placement.csv')))
@lru_cache(None)
def sections(name):
    t=tm.load_mesh(root/'_mesh'/(name+'.stl'))
    heights=np.unique(t.vertices[:,2].round(4))
    result=[]
    for lo,hi in zip(heights,heights[1:]):
        seg=tm.intersections.mesh_plane(t,[0,0,1],[0,0,(lo+hi)/2])[:,:,:2]
        line=sh.linestrings(seg)
        # Inner envelope is valid for centred bores only. Test origin parity.
        a,b=seg.transpose((1,0,2))
        ix=(a[:,1]>.000013)!=(b[:,1]>.000013)
        c=a[ix];v=b[ix]-c
        inside=(np.count_nonzero(c[:,0]+(.000013-c[:,1])*v[:,0]/v[:,1]>0)%2)
        mn=0 if inside else float(sh.distance(line,sh.Point(0,0)).min())
        mx=float(np.linalg.norm(a,axis=1).max())
        result.append((lo,hi,mn,mx))
    return result
def pair(r):
    name=r['ID'];z=float(r['Z']);spin=float(r['spin']);p=complex(float(r['X']),float(r['Y']))
    return name,z,p,float(r['orbit']) if abs(p)>1e-5 else spin,spin
logs={};rigid=0;contacts=0;tested=0
for x,y in combinations(map(pair,rows),2):
    a,z,p,u,sa=x;b,f,q,v,sb=y
    if u==v and sa==sb==u:rigid+=1;continue
    for l,h,i,o in sections(a):
        for k,t,j,r in sections(b):
            if min(z+h,f+t)-max(z+l,f+k)<.0001:continue
            if (a.endswith('_planet') and b in [a[0]+'_ring','A_sun' if a[0]=='A' else 'A_carrier']) or (b.endswith('_planet') and a in [b[0]+'_ring','A_sun' if b[0]=='A' else 'A_carrier']):
                contacts+=1;continue
            # Centre distance bounds with either identical orbit or unconstrained relative rotation.
            low,high=(abs(p-q),abs(p-q)) if u==v else (abs(abs(p)-abs(q)),abs(p)+abs(q))
            gap=max(low-r-o,i-high-r,j-high-o)
            if a.endswith('_bridge') and b in (a[0]+'_planet',a[0]+'_spool'):
                # Material in the overlapping slice is individual rotating posts, never a continuous annulus.
                assert u==v and l>=5.5
                n=3 if a[0]=='A' else 4
                axes=pattern(n,22.4 if n==3 else 24.4,pi/n)
                bridge=tm.load_mesh(root/'_mesh'/(a+'.stl'))
                xy=tm.intersections.mesh_plane(bridge,[0,0,1],[0,0,(l+h)/2])[:,:,:2]
                verts=xy[:,:,0]+1j*xy[:,:,1]
                assert all(any(np.max(abs(edge-axis))<=4.301 for axis in axes) for edge in verts)
                gap=min(abs(q-axis) for axis in axes)-4.301-r
            tested+=1
            key=(a,b)
            logs[key]=min(gap,logs.get(key,1e3))
with open(root/'inspection'/'envelopes.csv','w',newline='') as file:
    w=csv.writer(file);w.writerow(['first','second','radial_bound_mm'])
    for key in sorted(logs,key=logs.get):w.writerow([*key,round(logs[key],5)])
print(rigid,tested,contacts)
print(sorted(logs.items(),key=lambda kv:kv[1])[:10])
assert min(logs.values())>=-.0001
(root/'inspection'/'envelopes.txt').write_text(f'{rigid} rigid instance pairs covered by static check. {tested} relative-motion slice pairs bounded. {contacts} gear slice pairs assigned to the separate tooth sweep. Minimum non-mesh envelope gap {min(logs.values()):.4f} mm, ideal CAD only.\n')

