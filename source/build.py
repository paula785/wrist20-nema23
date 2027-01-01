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
ties=pattern(4,36.3)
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
    for q in ties:s=join(s,cyl(4.5,0,h,q))
    return s
def landed(s,h,front=True,rear=True):
    # Short locating bosses concentric with the tie bolts
    if front:
        for q in ties:s=join(s,cyl(2.95,h,2.2 if h==9 else 1.2,q))
    if rear:s=bore(s,ties,3.015,-.2,1.6)
    return bore(s,ties,1.65,-1,h+4)
def planet(i,j=lash):
    tag,s,p,N,m,w,H=stages[i]
    return cut(gear(p,m,0,w-3.4,j=j),cyl(5+seat/2,-1,w))
def nose(g,h):
    return join(join(g,cyl(3.2,h,.4)),cyl(2.48,h+.4,4.8))
def input_sun(clearance):
    g=cut(cyl(10.35,0,7.4),hexprism(12+clearance,-1,7.2))
    return nose(join(g,gear(12,1.25,7.4,10.3)),17.7)
def output(clearance):
    f=cut(cyl(22.9,0,9.4),hexprism(14+clearance,-1,6.2))
    f=bore(bore(f,pattern(4,17.5,pi/4),2.18,-1,14),[0],2.67,-1,14)
    f=bore(f,pattern(4,20.5),7.1,-1,12)
    f=cut(f,cyl(4.6,9,5))
    return recess(f,pattern(4,17.5,pi/4),7.24,-1,6)
def main():
    # Reference motor with its rotating shaft as a separate envelope
    motor_body=prism([(-28.6,-28.6),(28.6,-28.6),(28.6,28.6),(-28.6,28.6)],0,56)
    motor_body=join(motor_body,tube(19.05,4.25,56,1.6))
    add('REF_motor',bore(motor_body,motor,2.68,-1,58),-56,'Reference only. NEMA 23 56 mm, 38.1 pilot, check your motor.',color='steel',buy=True,density=0)
    add('REF_shaft',cyl(4,0,21),0,'Included with motor. 8 mm D shaft round keep-out.',color='alloy',spin=1,buy=True,density=0)
    mount=shell(33.6,7,19.18)
    for p in motor:mount=join(mount,cyl(6.12,0,7,p))
    mount=windows(mount,8,21,29.5,.207,7,pi/8)
    mount=recess(bore(mount,motor,2.7,-1,10),motor,8.30,2.8,6)
    add('M_mount',bore(landed(mount,7,True,False),ties,2.89,-1,6.4),0,'47.14 square / 38.36 pilot. M5 nuts up.',color='case')
    nut('M_motor_nuts',5,2.8,motor)
    # Open pillars, annulus printed flat on bed
    guard=tube(33.6,23.4,13.4,3)
    for q in ties:
        guard=join(guard,cyl(4.5,0,16.4,q))
        guard=join(guard,cyl(5.6,13.4,3,q*.925))
    # Integrate rear locating seats into pillars and connect back through motor plate
    add('M_spacer',bore(landed(guard,16.4,False),ties,3.015,15,3),7,'Open service bay. Print ring down. Fit four loose registers.',color='case')
    add('H_register',tube(2.95,1.65,0,2.6),22.1,'Centre spacer to first ring. Match registers to seats.',ties,'cyan')
    hub=join(cyl(6,0,12),hexprism(12,12,6))
    hub=cut(cut(hub,cyl(4,-1,13)),cyl(2,11,9))
    add('M_hex_hub',hub,10,'Brass wheel hub 8 bore, round 12 x 12 then AF12 x 6. Verify at least 11.5 bore depth. Includes grub screws.',color='steel',spin=1,buy=True,density=8.45)
    add('A_sun',input_sun(hex_gap),21.8,'Slide hex socket over stock hub. Tip up, local support under socket roof.',color='cyan',spin=1)
    cap('H_tie',3,100,5.4,ties,invert=True)
    nut('H_tie_nut',3,102.4,ties)
    for i,(tag,s,p,N,m,w,H) in enumerate(stages):
        k=tag+'_'
        r=s+2*p; d=(s+p)*m/2
        speed=1/5 if i else 1
        co=speed/ratios[i];spin=co-(speed-co)*s/p
        centers=pattern(N,d);posts=pattern(N,21.7,pi/N)
        G=H+5;F=G+w
        L=29.4 if i else 23.6
        wall=33.65 if not i else 33.55
        ring=cut(shell(wall,L,27),gear(r,m,-1,L+2,True))
        # Relief outside the mesh band. Keep solid roots.
        for lo,hi in [(21.8 if i else 16.7,L+1)]:
            ring=cut(ring,cyl(31.35 if i else 31.15,lo,hi-lo))
        add(k+'ring',landed(ring,L),57.0 if i else 23.4,f'{r} internal teeth. Keep same X datum on both stages.',color='case')
        # Two plates carry each pin. Inner race supports are 4.2 OD.
        back=tube(26,12.1 if i else 10.85,0,5)
        back=bore(back,pattern(2*N,16.9 if i else 18.8,pi/(2*N)),3.5 if i else 5.0,-1,7)
        for q in centers:back=join(back,cyl(2.1,5,.5,q))
        back=bore(back,centers,1.535,2.4,5)
        for q in posts:back=join(back,cyl(4.3,5,w,q))
        back=recess(bore(back,posts,1.64,-1,25),posts,5.76,-1,3.8)
        add(k+'bridge',back,H,'Towers up. Seat M3 nuts against pocket floors.',color='blue',spin=co)
        nut(k+'cage_nut',3,H+.4,posts,co)
        cap(k+'cage_screw',3,25 if i else 20,H,posts,co)
        length=20 if i else 16
        add(k+'pin',cyl(1.5,0,length),G-2.3,f'Smooth steel dowel 3 x {length}. Select measured slip fit to bearing.',centers,'steel',co,co,buy=True)
        # Avoid a middle shoulder. Flanges face away from planet.
        for side,z in [('rear',G+.7),('front',F-4.7)]:
            b=cut(join(cyl(5,0,4),cyl(5.75,0 if side=='rear' else 3,1)),cyl(1.5,-1,6))
            add(k+'planet_bearing_'+side,b,z,'F623ZZ 3 x 10 x 4 flange 11.5 x 1.0. Verify flange width.',centers,'steel',co,co,buy=True,density=5.98)
        add(k+'planet',planet(i),G+1.7,f'{p} teeth. F623 flanges out.',centers,'brass',co,spin,[phase(j,s,p,N) for j in range(N)])
        bearing(k+'pilot',F,5,16,5,5,'625ZZ',co)
        t=7.8 if i else 6.8
        a=cyl(26,.5,t)
        for q in centers:a=join(a,cyl(2.1,0,.5,q))
        a=bore(a,centers,1.535,-1,4.1)
        a=bore(a,pattern(2*N,16.9 if i else 18.8,pi/(2*N)),3.5 if i else 5.0,-1,t+2)
        a=bore(bore(a,posts,1.64,-1,12),posts,3.0,5.1 if i else 4.1,6)
        a=cut(a,cyl(8+seat/2,-1,6.5))
        if i==0:
            a=join(a,cyl(14.1,7.3,2.2))
            a=join(a,cyl(12.47,9.5,7.0))
            a=join(a,gear(12,1.65,16.5,21.5))
            a=nose(a,38)
        else:
            a=join(a,cyl(9.75,8.3,2.6))
            a=join(a,cyl(8.47,10.9,15.6))
            a=join(a,hexprism(14,26.5,5))
            a=cut(a,hexprism(8.23,5.4,4.7))
            a=cut(a,cyl(2.7,9.8,23))
            nut('N_center_nut',5,83.6,[0j],co)
        add(k+'carrier',a,F-.5,'Pads down. Pilot pocket underneath. Use local support. Pilot seats on shoulder.',color='cyan' if not i else 'blue',spin=co)
    # Bearing blocks have a shoulder against the outer race. Front ring supplies the other shoulder.
    div=windows(shell(33.6,9,16.7),8,20.6,31.55,.315,9,pi/8)
    div=cut(div,cyl(18.53,2,9))
    add('A_divider',landed(div,9),47,'6805 from front. Seat up.',color='case')
    bearing('A_main',49,25,37,7,21,'6805')
    add('A_retainer',bore(windows(shell(33.55,1,16.6),8,20.6,31.55,.315,1,pi/8),ties,3.015,-1,3),56,'Outer race retainer. Captured by B ring.',color='case')
    frame=pattern(4,28,pi/4)
    cup=windows(shell(33.55,14,11.5),8,15.5,31.55,.312,14,pi/8)
    cup=cut(cup,cyl(13.03,2,14))
    for q in frame:cup=join(cup,cyl(5.2,0,14,q))
    cup=recess(bore(cup,frame,1.69,-1,16),frame,5.78,-1,7)
    nut('B_frame_nut',3,90,frame)
    add('B_cup',landed(cup,14),86.4,'6803 pair. Seat up.',color='case')
    for z in [88.4,95.4]:bearing('B_main',z,17,26,5,7,'6803')
    add('N_inner',tube(9.7,8.56,0,2),93.4,'Matched inner spacer',color='blue',spin=.05)
    add('N_outer',tube(12.95,11.75,0,2),93.4,'Matched outer spacer',color='case')
    lid=windows(shell(33.55,2,11.5),8,15,31.55,.31,2,pi/8)
    for q in frame:lid=join(lid,cyl(5.2,0,2,q))
    lid=bore(lid,frame,1.69,-1,5)
    add('B_lid',landed(lid,2,False),100.4,'Outer race retainer and fixed bracket seat.',color='case')
    add('N_sleeve',tube(9.75,8.56,0,3.8),100.4,'Inner race sleeve. Check actual end float.',color='blue',spin=.05)
    add('N_flange',output(0.),104.2,'45.8 OD. Nominal matched AF14, gauge first. Four M4 on 35 PCD. Hex socket up.',color='blue',spin=.05)
    nut('N_arm_nut',4,106,pattern(4,17.5,pi/4),.05)
    cap('N_center_screw',5,30,83.2,[0j],.05)
    finish()
if __name__=='__main__':main()
