"""Fit samples and interchangeable finished alternatives. Dimensions in mm."""
from build import *
from shutil import copyfile
def save(n,v,folder='fit',flip=False):
    m=mesh(v)
    if flip:
        m.apply_transform(tm.transformations.rotation_matrix(pi,[1,0,0]))
        m.apply_translation([0,0,-m.bounds[0,2]])
    m.export(root/folder/(n+'.stl'))
(root/'selection').mkdir(exist_ok=True)
save('01_motor',recess(bore(join(tube(39.5,19.18,0,2),tube(39.5,26.8,2,5)),motor,2.7,-1,9),motor,8.30,2.8,7))
for d in [13,16,37]:
    for offset in [-.04,.06,.16]:
        save(f'seat_{d+offset:.2f}',tube(d/2+3,(d+offset)/2,0,4))
for L,af in [('motor',12)]:
    for g in [0,.04,.12,.2]:
        save(f'{L}_AF{af+g:.2f}',cut(cyl(af/2+4,0,5),hexprism(af+g,-1,7)))
    save(f'plug_AF{af}',hexprism(af,0,6))
for af in [.04,.20]:
    save(f'M_driver_AF{12+af:.2f}',driver(af),'selection')
for i,(k,s,p,n,m,w,z) in enumerate(stages):
    teeth=s+2*p
    save(k+'_sun',cut(gear(s,m,0,3),cyl(2.55,-1,6)))
    save(k+'_ring',cut(cyl(36.4,0,3),gear(teeth,m,-1,7,True)))
    for target in [.08,.10,.15]:
        # Only the planet changes. Each of the mating parts contributes half.
        j=2*target-lash
        save(k+f'_planet_{target:.2f}',cut(gear(p,m,0,3,j=j),cyl(6.53,-1,6)))
        if target!=lash:save(k+f'_planet_{target:.2f}',planet(i,j),'selection')
    # Loose hand test. Printed locating pegs are only for thin slices.
    jig=cyl(38.6,0,2.4)
    jig=join(jig,tube(38.6,36.6,2.4,2.6))
    jig=join(jig,cyl(2.48,2.4,2.6))
    for q in pattern(n,m*(s+p)/2):jig=join(jig,cyl(6.45,2.4,2.6,q))
    save(k+'_mesh_jig',jig)
for part in ['H_register','B_lid','N_clamp','M_mount','A_planet','B_planet']:
    copyfile(root/'print'/(part+'.stl'),root/'fit'/(part+'.stl'))
for side in (3,4,5):
    save(f'nut_{side}',recess(cyl(8,0,3),[0],{3:5.76,4:7.24,5:8.23}[side],-1,6))
save('pin_socket',tube(4,2.035,0,4))

for d in [1.78,1.82,1.86]:
    save(f'link_{d}',tube(4,d/2,0,4))
save('journal_check',cyl(12.47,0,4))
