"""Sensitivity, not capacity. mm, N, MPa. No assumption of fatigue life."""
from gears import *
import csv
def table(dest,data):
    with (root/'inspection'/dest).open('w',newline='') as f:csv.writer(f).writerows(data)
torques=[2.65,3.07,4.61,6,8]
loads=[['output_Nm','stage','active_planets','input_Nm','tooth_Ft_N','normal_N','pitch_Hertz_MPa','pin_stress_MPa','sun_root_proxy_MPa','pin_seat_MPa']]
for T in torques:
    for i,(k,s,p,n,m,w,h) in enumerate(stages):
        b=(w-3.4)*.70
        a=pressure(m)
        rp=s*m/2;rr=p*m/2
        R=sin(a)/(1/rp+1/rr)
        E=4500/(2*(1-.35**2))
        rs=rp-m*ded(m)
        chord=2*rs*sin(pi/(2*s)+inv(a)-lash/(4*rp))
        tin=T/((4*.85) if i else (20*.85**2))
        for active in range(n,0,-1):
            ft=1000*tin/rp/active
            fn=ft/cos(a)
            hertz=np.sqrt(fn*E/(pi*b*R))
            # Simply supported pin, conservative single central force equal to 2Fn.
            sig=(2*fn)*(w+2.3)/4*32/(pi*3**3)
            root_sig=6*ft*(addm(s)+ded(m))*m/(b*chord**2)
            loads.append([T,k,active]+[round(v,3) for v in (tin,ft,fn,hertz,sig,root_sig,fn/(3*2.3))])
table('loads.csv',loads)
table('motor.csv',[['output_Nm','assumed_efficiency','motor_Nm','motor_Nm_plus25pct','motor_rpm']]+[[t,e,round(t/(20*e),4),round(1.25*t/(20*e),4),200] for t in torques for e in [.55,.65,.7225,.8]])
def hexplay(af,g):
    return 2*(pi/6-np.arccos(cos(pi/6)*(af+g)/af))
t=[['mesh_mm','input_af_slack_mm','output_af_slack_mm','mesh_deg','input_at_output_deg','flange_deg','total_deg','arc250_mm','arc300_mm']]
for j in [.09,.13,.18]:
    for go in [0,.04,.12]:
        mesh=j/(18.75*4)+j/19.8
        x=hexplay(12,.12)/20;y=hexplay(14,go)
        a=x+y+mesh
        t.append([j,.12,go]+[round(np.rad2deg(v),4) for v in (mesh,x,y,a)]+[round(a*r,3) for r in (250,300)])
table('reversal.csv',t)
for tag,s,p,N,m,w,z in stages:
    a=pressure(m);rs=s*m/2;rp=p*m/2
    def run(n,r):return np.sqrt((r+addm(n)*m)**2-(r*cos(a))**2)
    cr=(run(s,rs)+run(p,rp)-(rs+rp)*sin(a))/(pi*m*cos(a))
    print(tag,'nominal external contact ratio',round(cr,3))
