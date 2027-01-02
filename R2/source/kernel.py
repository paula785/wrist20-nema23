from gears import *
import sys,csv
stepmode='--step' in sys.argv
if stepmode:
    from OCP.gp import gp_Pnt,gp_Vec,gp_Trsf,gp_Ax1,gp_Dir
    from OCP.BRepPrimAPI import BRepPrimAPI_MakeBox,BRepPrimAPI_MakeCylinder,BRepPrimAPI_MakePrism
    from OCP.BRepAlgoAPI import BRepAlgoAPI_Cut,BRepAlgoAPI_Fuse
    from OCP.BRepBuilderAPI import BRepBuilderAPI_Transform,BRepBuilderAPI_MakeWire,BRepBuilderAPI_MakeEdge,BRepBuilderAPI_MakeFace
    from OCP.BRep import BRep_Builder
    from OCP.TopoDS import TopoDS_Compound
    from OCP.BRepCheck import BRepCheck_Analyzer
    from OCP.Geom import Geom_BSplineCurve
    from OCP.TColgp import TColgp_Array1OfPnt
    from OCP.TColStd import TColStd_Array1OfReal,TColStd_Array1OfInteger
    from OCP.STEPControl import STEPControl_Writer,STEPControl_AsIs
    from OCP.IFSelect import IFSelect_RetDone
else:
    import manifold3d as mf,trimesh as tm
for f in ['print','fit','inspection','assembly','step']:(root/f).mkdir(exist_ok=True)
def loc(s,p=0,z=0,ang=0):
    if stepmode:
        t=gp_Trsf();t.SetRotation(gp_Ax1(gp_Pnt(0,0,0),gp_Dir(0,0,1)),float(ang));t.SetTranslationPart(gp_Vec(float(p.real),float(p.imag),float(z)))
        return BRepBuilderAPI_Transform(s,t,False).Shape()
    return s.rotate((0,0,float(ang*180/pi))).translate((float(p.real),float(p.imag),float(z)))
def cut(a,b):return BRepAlgoAPI_Cut(a,b).Shape() if stepmode else a-b
def join(a,b):return BRepAlgoAPI_Fuse(a,b).Shape() if stepmode else a+b
def cyl(r,z,L,p=0):
    s=BRepPrimAPI_MakeCylinder(float(r),float(L)).Shape() if stepmode else mf.Manifold.cylinder(L,r,-1,4*int(max(20,np.ceil(6*np.sqrt(r)))))
    return loc(s,p,z)
def tube(r,b,z,L):return cut(cyl(r,z,L),cyl(b,z-1,L+2))
def bore(a,pts,r,z,L):
    for p in pts:a=cut(a,cyl(r,z,L,p))
    return a
def prism(xy,z,L):
    xy=np.asarray(xy)
    if not sh.is_ccw(sh.LinearRing(xy)):xy=xy[::-1]
    if not stepmode:return loc(mf.CrossSection(np.ascontiguousarray(xy)).extrude(L),0,z)
    # Linear splines retain the sampled profiles exactly. Divide into short edges for exchange.
    xy=np.vstack([xy,xy[:1]])
    wire=BRepBuilderAPI_MakeWire()
    chunk=1 if len(xy)<15 else 20
    for i in range(0,len(xy)-1,chunk):
        seg=xy[i:i+chunk+1];n=len(seg)
        arr=TColgp_Array1OfPnt(1,n);kn=TColStd_Array1OfReal(1,n);mu=TColStd_Array1OfInteger(1,n)
        for k,(x,y) in enumerate(seg,1):
            arr.SetValue(k,gp_Pnt(float(x),float(y),float(z)));kn.SetValue(k,float(k));mu.SetValue(k,2 if k in (1,n) else 1)
        wire.Add(BRepBuilderAPI_MakeEdge(Geom_BSplineCurve(arr,kn,mu,1,False)).Edge())
    face=BRepBuilderAPI_MakeFace(wire.Wire(),True).Face()
    return BRepPrimAPI_MakePrism(face,gp_Vec(0,0,L)).Shape()
def hexprism(AF,z,L,p=0):
    return loc(prism([[v.real,v.imag] for v in pattern(6,AF/np.sqrt(3),pi/6)],0,L),p,z)
def gear(n,m,z,L,internal=False,j=lash):return prism(list(shape(n,m,internal,j).exterior.coords)[:-1],z,L)
def save_step(s,file):
    w=STEPControl_Writer();assert w.Transfer(s,STEPControl_AsIs)==IFSelect_RetDone
    assert w.Write(str(file))==IFSelect_RetDone
def mesh(s):
    a=s.to_mesh();b=tm.Trimesh(a.vert_properties[:,:3],a.tri_verts,process=False)
    assert b.is_volume and b.body_count==1,(b.is_volume,b.body_count,s.status())
    return b
def write(name,rows):
    with (root/name).open('w',newline='',encoding='utf-8') as f:csv.writer(f).writerows(rows)
parts=[];rows=[];instances=[]
flip={'A_face','B_face','M_spacer'}
def add(name,s,z,desc,pts=(0j,),color='alloy',orbit=0,spin=0,angles=None,buy=False,density=7.85):
    print('PART',name,flush=True)
    if stepmode:
        assert BRepCheck_Analyzer(s).IsValid(),name
        if not buy:save_step(s,root/'step'/(name+'.step'))
    else:
        b=mesh(s)
        if not buy:
            assert abs(b.bounds[0,2])<.0001
            if name in flip:
                b2=b.copy();b2.apply_transform(tm.transformations.rotation_matrix(pi,[1,0,0]));b2.apply_translation([0,0,-b2.bounds[0,2]])
                b2.export(root/'print'/(name+'.stl'))
            else:b.export(root/'print'/(name+'.stl'))
        if '--mesh' in sys.argv:
            d=root/'_mesh';d.mkdir(exist_ok=True);b.export(d/(name+'.stl'))
        rows.append([name,len(pts),'buy' if buy else 'print',desc,round(b.volume*(density if buy else 1.03)/1000,2)])
    if angles is None:angles=[0]*len(pts)
    for p,a in zip(pts,angles):
        parts.append(loc(s,p,z,a))
        instances.append([name,p.real,p.imag,z,color,orbit,spin,a])
def finish():
    if stepmode:
        obj=TopoDS_Compound();build=BRep_Builder();build.MakeCompound(obj)
        for s in parts:build.Add(obj,s)
        save_step(obj,root/'assembly'/(model+'.step'))
        return
    grouped={}
    for k,q,route,info,mass in rows:
        if k not in grouped:grouped[k]=[k,0,route,info,mass]
        grouped[k][1]+=q
    write('BOM.csv',[['ID','Qty','Route','Specification','Estimated grams each']]+list(grouped.values()))
    write('placement.csv',[['ID','X','Y','Z','color','orbit','spin','theta']]+instances)
    bounds=np.array([s.bounding_box() for s in parts])
    hits=[];count=0
    for i,k in zip(*np.triu_indices(len(parts),1)):
        if np.any(np.minimum(bounds[i,3:],bounds[k,3:])-np.maximum(bounds[i,:3],bounds[k,:3])<.0001):continue
        count+=1
        v=(parts[i]^parts[k]).volume()
        if v>.0001:hits.append([instances[i][0],instances[k][0],i,k,v])
    txt=f'{len(parts)} modelled instances, {count} candidate pairs with overlapping boxes, {len(hits)} solid overlaps > 0.0001 cubic mm at home. Faceted geometry. Motor envelope included at zero mass. Thread forms, arm bracket and external mounting screws omitted.\n'
    print(txt, hits[:15])
    (root/'inspection'/'static.txt').write_text(txt+'\n'.join(map(str,hits)))
    assert not hits
