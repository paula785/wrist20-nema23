"""Generate temporary virtual toolpaths for analysis only. Do not print them."""
from pathlib import Path
import sys,subprocess,tempfile,csv,re
from gears import *
exe=Path(sys.argv[1]).resolve()
ini=Path(__file__).with_name('audit.ini').resolve()
path=root/'inspection'
profiles={'A_sun':(12,10),'A_planet':(18,4),'A_ring':(48,10),'A_carrier':(12,26),'B_planet':(12,6),'B_ring':(36,12)}
fine='--fine' in sys.argv
audit=[['STL','layers','bridge_paths','overhang_paths','support_paths','gear_layer_z','tooth_count','tips_visited','max_tip_radial_shortfall_mm']]
for f in sorted((root/'print').glob('*.stl'),key=lambda f:f.stem not in profiles):
    if fine and f.stem not in ('A_carrier','A_sun','B_carrier','N_flange','A_divider','A_planet','A_ring'):continue
    with tempfile.TemporaryDirectory() as tmp:
        target=Path(tmp)/'virtual.gcode'
        run=subprocess.run([exe,'--load',ini,*(['--layer-height','0.10','--first-layer-height','0.20'] if fine else []),'--export-gcode','--center','120,120','--output',target,f.resolve()],cwd=tmp,capture_output=True,creationflags=getattr(subprocess,'CREATE_NO_WINDOW',0))
        if run.returncode!=0:raise RuntimeError(str(run.stderr[-1200:]))
        layer=0;z=0;role='';bridges=overhang=support=0;pts=[];stat=['']*4
        n,goal=profiles.get(f.stem,(0,-1))
        for l in target.open(encoding='utf8',errors='replace'):
            if l.startswith(';LAYER_CHANGE'):layer+=1
            if l.startswith(';Z:'):z=float(l[3:])
            if l.startswith(';TYPE:'):role=l[6:].strip()
            if l.startswith('G1 X') and ' E' in l:
                if role=='Bridge infill':bridges+=1
                if role=='Overhang perimeter':overhang+=1
                if role.startswith('Support'):support+=1
                if n and abs(z-goal)<.01 and role=='External perimeter':
                    m=re.search(r'X([-0-9.]+) Y([-0-9.]+)',l)
                    if m:pts.append(complex(float(m[1])-120,float(m[2])-120))
        assert layer>0 and not support
        if n:
            import trimesh as tm
            dx,dy,_=tm.load_mesh(f).bounds.mean(axis=0)
            pts=np.array(pts)+complex(dx,dy)
            assert len(pts)>n
            r=abs(pts);t=np.angle(pts);internal=n in (48,36)
            mod=1.34 if f.stem in ('A_sun','A_planet','A_ring') else 1.78
            rt=mod*(n/2+addm(n))
            err=[]
            for v in pattern(n,1,0):
                take=abs(np.angle(pts/v))<pi/n
                assert any(take)
                err.append((min(r[take])-.31-rt) if internal else (rt-max(r[take])-.31))
            stat=[goal,n,sum(x<.20 for x in err),round(max(err),3)]
        line=[f.name,layer,bridges,overhang,support]+stat
        print(line,flush=True);audit.append(line)
        with (path/('fine.csv' if fine else 'slicer.csv')).open('w',newline='') as h:csv.writer(h).writerows(audit)
