"""Wrist20. Millimetres, motor face Z=0, arm along positive Z."""
from kernel import *
def nut(name,d,z,pts,co=0):
    af,h={4:(7,3.2),3:(5.5,2.4),5:(8,4),6:(10,5),8:(13,6.5)}[d]
    add(name,cut(hexprism(af,0,h),cyl(d/2,-1,h+2)),z,f'M{d} DIN 934 hex nut AF{af} height {h}',pts,'steel',co,co,buy=True)
def cap(name,d,L,z,pts,co=0,invert=False):
    r={4:3.5,3:2.75,5:4.25,6:5}[d]
    v=join(cyl(d/2,0,L),cyl(r,-d if invert else L,d))
    add(name,v,z,f'M{d} x {L} socket cap DIN 912',pts,'steel',co,co,buy=True)
def recess(body,pts,af,z,h):
    for p in pts:body=cut(body,hexprism(af,z,h,p))
    return body

# Hardware and print fits. All positive allowances are diametrical here.
seat=0.06
hex_gap=.12
rear=pattern(4,40);front=pattern(4,40,pi/4);arm=pattern(4,9.25,pi/4)
motor=[complex(x*23.57,y*23.57) for x in [-1,1] for y in [-1,1]]
def bearing(name,z,d,D,w,mass,typ,speed=0):
    add(name,tube(D/2,d/2,0,w),z,f'{typ} bearing {d} x {D} x {w}',color='steel',spin=speed,buy=True,density=mass*4000/(pi*(D**2-d**2)*w))
def windows(s,n,r,R,a,h,start=0):
    for k in range(n):
        t=np.linspace(-a,a,9)+2*pi*k/n+start
        s=cut(s,prism([(u*cos(v),u*sin(v)) for u,ang in [(r,t),(R,t[::-1])] for v in ang],-1,h+2))
    return s
def shell(R,h,inside):
    s=tube(R,inside,0,h)
    for q in ties:s=join(join(s,cyl(4.15,0,h,q)),cyl(4.45,0,h,q*.934))
    return s
def landed(s,h,front=True,rear=True):
    # Short locating bosses concentric with the tie bolts
    if front:
        for q in ties:s=join(s,cyl(2.95,h,2.2 if h==9 else 1.2,q))
    if rear:s=bore(s,ties,3.015,-.2,1.6)
    return bore(s,ties,1.65,-1,h+4)
def planet(i,j=lash):
    tag,s,p,N,m,w,H=stages[i]
    return cut(gear(p,m,0,w-1.6,j=j),cyl(6.53,-1,w))
def nose(g,h):
    return join(join(g,cyl(3.2,h,.4)),cyl(2.48,h+.4,4.8))
def driver(clearance):
    g=cut(cyl(14,0,8.4),hexprism(12+clearance,-1,7.2))
    g=join(g,cyl(5,8.4,2.8))
    return bore(cut(g,cyl(3.7,-1,14)),[10.8],.91,5,6)
def light(s,n,r,h):
    return bore(s,pattern(2*n,r,pi/(2*n)),5.7 if n==3 else 4.6,-1,h+2)
def main():
    motor_body=prism([(-28.6,-28.6),(28.6,-28.6),(28.6,28.6),(-28.6,28.6)],0,56)
    motor_body=join(motor_body,tube(19.05,4.25,56,1.6))
    add('REF_motor',bore(motor_body,motor,2.68,-1,58),-56,'Reference only. NEMA 23 56 mm, 38.1 pilot, check your motor.',color='steel',buy=True,density=0)
    add('REF_shaft',cyl(4,0,21),0,'Included with motor. 8 mm D shaft round keep-out.',color='alloy',spin=1,buy=True,density=0)
    global ties
    ties=rear
    mount=shell(36.4,7,19.18)
    for p in motor:mount=join(mount,cyl(6.12,0,7,p))
    mount=windows(mount,8,21,32,.209,7,pi/8)
    mount=recess(bore(mount,motor,2.7,-1,10),motor,8.30,2.8,6)
    add('M_mount',bore(landed(mount,7,True,False),ties,2.94,-1,4.4),0,'47.14 square / 38.36 pilot. M5 nuts up.',color='case')
    nut('M_motor_nuts',5,2.8,motor)
    guard=tube(36.4,34.8,13,14.8)
    for q in ties:
        guard=join(guard,cyl(4.15,0,27.8,q))
        guard=join(guard,cyl(5,13,14.8,q*.94))
    add('M_spacer',bore(landed(guard,27.8,False),ties,3.015,26.4,3),7,'Ring down. Guard open motor bay externally.',color='case')
    add('H_register',tube(2.95,1.65,0,2.6),33.5,'Centre spacer to first ring.',ties,'cyan')
    hub=join(cyl(6,0,12),hexprism(12,12,6))
    hub=cut(cut(hub,cyl(4,-1,13)),cyl(2,11,9))
    add('M_hex_hub',hub,10,'Brass hub 8 bore, round 12 x 12 then AF12 x 6. Verify 11.5 bore depth. Includes grub screws.',color='steel',spin=1,buy=True,density=8.45)
    add('M_driver',driver(.12),21.8,'AF12.12 rear. Round pilot up.',color='cyan',spin=1)
    add('M_link',cyl(.875,0,6.6),27,'Unfilled nylon filament 1.75 x 6.6. Experimental sacrificial link.',[10.8],'brass',1,1,buy=True,density=1.14)
    g=bore(cut(cyl(14,0,4.2),cyl(5.06,-1,3.8)),[10.8],.91,-1,4.3)
    g=nose(join(g,gear(12,1.34,4.2,19.2)),23.4)
    add('A_sun',g,30.5,'Tip up. Check rear pilot roof.',color='cyan',spin=1)
    cap('H_rear',3,70,3.4,rear,invert=True)
    nut('H_rear_nut',3,70.6,rear)
    cap('H_front',3,60,69.2,front)
    nut('H_front_nut',3,69.6,front)
    for i,(tag,s,p,N,m,w,H) in enumerate(stages):
        k=tag+'_'
        r=s+2*p; d=(s+p)*m/2
        speed=1/5 if i else 1
        co=speed/ratios[i];spin=co-(speed-co)*s/p
        centers=pattern(N,d);posts=pattern(N,24.4 if i else 22.4,pi/N)
        G=H+5;F=G+w
        ties=front if i else rear
        L=35.8 if i else 30.2
        ring=cut(shell(35.95,L,27),gear(r,m,-1,L+2,True))
        ring=cut(ring,cyl(33.8,w+5.4,12))
        add(k+'ring',landed(ring,L),75 if i else 34.8,f'{r} internal teeth. Align +X datum.',color='case')
        back=light(tube(26.3,12.7 if i else 10.1,0,5),N,19,5)
        back=bore(back,centers,2.035,2,5)
        for q in centers:back=join(back,loc(tube(2.8,2.035,5,.6),q))
        for q in posts:back=join(back,cyl(4.3,0,5+w,q))
        back=recess(bore(back,posts,1.64,-1,27),posts,5.76,-1,4.6)
        add(k+'bridge',back,H,'Posts up. Nuts against floors.',color='blue',spin=co)
        nut(k+'cage_nut',3,H+1.2,posts,co)
        cap(k+'cage_screw',3,30 if i else 25,H+1,posts,co)
        length=30 if i else 25
        add(k+'pin',cyl(2,0,length),G-2.8,f'Smooth steel dowel 4 x {length}. Verify slip fit.',centers,'steel',co,co,buy=True)
        for side,z in [('rear',G+.8),('front',F-5.8)]:
            add(k+'planet_bearing_'+side,tube(6.5,2,0,5),z,'624ZZ 4 x 13 x 5',centers,'steel',co,co,buy=True,density=5.06)
        add(k+'spool',tube(6.48,5.52,0,w-11.6),G+5.8,'Outer race spacer. Verify shield clearance.',centers,'brass',co,spin)
        add(k+'planet',planet(i),G+.8,f'{p} teeth. Flush bearings.',centers,'brass',co,spin,[phase(j,s,p,N) for j in range(N)])
        bearing(k+'pilot',F,5,16,5,5,'625ZZ',co)
        face=light(tube(26.3,8.03,.6,5),N,19,5)
        for q in centers:face=join(face,cyl(2.8,0,.6,q))
        for q in posts:face=join(face,cyl(4.3,.6,5,q))
        face=bore(bore(face,centers,2.035,-1,9),posts,1.64,-1,9)
        add(k+'face',face,F-.6,'Pads up to print. Pilot inserts through plate.',color='blue',spin=co)
        a=light(cyl(25.4,0,5.2),N,19,5.2)
        for q in posts:a=join(a,cyl(4.5,0,5.2,q))
        a=bore(a,centers,2.035,-1,4)
        a=bore(bore(a,posts,1.64,-1,12),posts,3.0,1.6,6)
        a=join(a,cyl(14,5.2,2.6 if i else 2.4))
        if i==0:
            a=join(a,cyl(12.47,7.6,7))
            a=join(a,gear(12,1.78,14.6,25.5))
            a=nose(a,40.1)
            a=cut(a,cyl(5.1,-1,35))
        else:
            a=join(a,cyl(12.47,7.8,19.4))
            a=bore(a,arm,1.64,-1,31)
            a=recess(a,arm,5.76,-1,4)
            a=cut(a,cyl(5,-1,32))
            nut('N_arm_nut',3,105.6,arm,co)
        add(k+'carrier',a,F+5,'Journal up. Pilot backing face flat.',color='cyan' if not i else 'blue',spin=co)
    ties=rear+front
    div=windows(shell(36.4,9,16.7),8,20.6,33.6,.317,9,pi/8)
    div=cut(div,cyl(18.53,2,9))
    div=recess(recess(bore(div,ties,1.68,-1,12),rear,5.76,5.6,5),front,5.76,-1,8)
    for q in front:div=join(div,loc(tube(2.95,1.68,9,2.2),q))
    div=bore(div,rear,3.015,-1,2.4)
    add('A_divider',div,65,'6805 from front. Opposed tie pockets.',color='case')
    bearing('A_main',67,25,37,7,21,'6805')
    ties=front
    ret=bore(windows(shell(36.4,1,16.6),8,20.6,33.6,.317,1,pi/8),ties,3.015,-1,4)
    add('A_retainer',ret,74,'Outer race retainer.',color='case')
    frame=pattern(4,29)
    cup=windows(shell(35.7,16,16.7),8,20.6,33.6,.327,16,pi/8)
    cup=cut(cup,cyl(18.53,2,16))
    for q in frame:cup=join(cup,cyl(5,0,16,q))
    cup=recess(bore(cup,frame,1.69,-1,19),frame,5.78,-1,7)
    nut('B_frame_nut',3,114.4,frame)
    add('B_cup',landed(cup,16),110.8,'6805 pair. Seat up.',color='case')
    for z in [112.8,119.8]:bearing('B_main',z,25,37,7,21,'6805')
    lid=windows(shell(36.4,2.4,16.7),8,20.6,33.6,.307,2.4,pi/8)
    for q in frame:lid=join(lid,cyl(5,0,2.4,q))
    lid=bore(lid,frame,1.69,-1,5)
    add('B_lid',landed(lid,2.4,False),126.8,'Fixed bracket seat.',color='case')
    add('N_sleeve',tube(14,12.55,0,5.6),126.8,'Inner race sleeve. Select for end float.',color='blue',spin=.05)
    add('N_clamp',bore(tube(14,5,0,3),arm,1.64,-1,6),132.4,'Bench washer. Replace with rigid arm plate at least 28 OD.',color='blue',spin=.05)
    cap('N_bench',3,30,105.4,arm,.05)
    finish()
if __name__=='__main__':main()



