"""Check axial insertion envelopes directly on production STL coordinates."""
from gears import *
import trimesh as tm
import csv
rows=[['object','insertion_from','feature_above_local_Z_mm','swept_OD_mm','bore_mm','diametral_margin_mm']]
def slide(part,start,hole,label):
    v=tm.load_mesh(root/'print'/(part+'.stl')).vertices
    # All changes are prismatic. Include vertices on the entry side of each shoulder.
    od=2*np.linalg.norm(v[v[:,2]>start+.001,:2],axis=1).max()
    rows.append([part,label,start,round(od,5),hole,round(hole-od,5)])
    assert hole-od>.02,rows[-1]
slide('A_sun',23.8,5,'625 front')
slide('A_sun',4.2,20.2,'rear bridge')
slide('A_carrier',7.6,25,'6805 front incl B sun')
slide('A_carrier',14.6,25.4,'B bridge incl B sun')
slide('A_carrier',40.5,5,'625 front')
slide('B_carrier',7.8,25,'both 6805 from output')
slide('B_carrier',7.8,25.1,'sleeve from output')
with (root/'inspection'/'install.csv').open('w',newline='') as f:csv.writer(f).writerows(rows)
for row in rows:print(row)
# Stock fasteners are modelled with smooth shanks. Validate axial overlap with full nut.
parts=list(csv.DictReader(open(root/'placement.csv')))
def group(id):return [r for r in parts if r['ID']==id]
report=[['bolt','qty','length_mm','nut_depth_mm','past_nut_mm']]
for a,b,L,inv in [('H_rear','H_rear_nut',70,True),('H_front','H_front_nut',60,False),('A_cage_screw','A_cage_nut',25,False),('B_cage_screw','B_cage_nut',30,False),('N_bench','N_arm_nut',30,False)]:
    assert len(group(a))==len(group(b))>0
    for x,y in zip(group(a),group(b)):
        assert all(x[k]==y[k] for k in ['X','Y','orbit'])
        lo=float(x['Z']);nut=float(y['Z'])
        assert lo<=nut and lo+L>=nut+2.4
    report.append([a,len(group(a)),L,2.4,round(lo+L-nut-2.4 if inv else nut-lo,2)])
with (root/'inspection'/'engagement.csv').open('w',newline='') as f:csv.writer(f).writerows(report)
