# Optional offline viewer. Generate after build.py --mesh
import json,base64,gzip,trimesh as tm,numpy as np,csv
from pathlib import Path
from gears import *
rows=list(csv.DictReader(open(root/'placement.csv')))
data=bytearray();meta={}
for name in dict.fromkeys(r['ID'] for r in rows):
    m=tm.load_mesh(root/'_mesh'/(name+'.stl'))
    assert len(m.vertices)<65536
    meta[name]=[len(data),len(m.vertices),m.faces.size]
    data+=np.array(m.vertices,dtype='<f4').tobytes()+np.array(m.faces,dtype='<u2').tobytes()
    data+=b'\0'*(-len(data)%4)
out=Path(__file__).with_name('viewer.in').read_text(encoding='utf-8-sig').replace('__METADATA__',json.dumps(meta)).replace('__ROWS__',json.dumps(rows)).replace('__BYTES__',base64.b64encode(gzip.compress(data,6)).decode())
h=194.4
keys={'NAME':model,'COUNT':len(rows),'RED':ratio,'RANGE':360*ratio,'LAST':len(stages)+1,'PATH':len(stages)+2,'CENTERS':[z+5+w/2 for tag,s,p,N,m,w,z in stages],'CENTER':41.2,'WIDE':int(h*.9+68),'SUN':'A_carrier','CLIP':-14.6,'OPTIONS':''.join(f'<option>{chr(65+i)} · {r}:1</option>' for i,r in enumerate(ratios))}
for k,v in keys.items():out=out.replace('__'+k+'__',str(v))
(root/'Viewer.html').write_text(out,encoding='utf-8')
