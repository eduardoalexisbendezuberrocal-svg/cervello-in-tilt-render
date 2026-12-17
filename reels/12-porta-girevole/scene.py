import os; D=os.path.dirname(os.path.abspath(__file__)); HUMAN_PY=D+"/human.py"; TIMING=D+"/timing.json"
exec(open(D+"/lib.py").read())
# Reel 12 - "Cosa fare se resti bloccato nella porta girevole"
# Hotel with a revolving door at (0,8): street side y<8, lobby y>8. Day until r12, night after.
T12=S_("r13")
NK=[(0,0.0),(T12-0.25,0.0),(T12-0.2,1.0)]
sky(NK)
street({0:dict(name="HOTEL",interior=True)},90,NK)
SW=0.15
# remove the shop's flat glass panes: the revolving door goes in the opening
for o in [o for o in bpy.data.objects if o.type=="MESH" and o.active_material and o.active_material.name.startswith("clearglass") and abs(o.location.y-8.02)<0.05 and abs(o.location.x)<3]:
    bpy.data.objects.remove(o,do_unlink=True)
for o in [o for o in bpy.data.objects if abs(o.location.x)<0.01 and 7.3<o.location.y<8.0 and 2.6<o.location.z<3.2]:
    bpy.data.objects.remove(o,do_unlink=True)
box((0,7.93,4.1),(3.0,0.06,0.55),mat("signh",(1,1,1),0.4,emit=(1,0.95,0.85),es=1.5))
text("HOTEL",(0,7.88,4.1),0.38,mat("signtxt2",(0.5,0.35,0.1),0.4,0.8))
DX,DY=0.0,8.0; RD=1.0
metal=mat("doormetal",(0.75,0.62,0.3),0.25,1.0)
dglass=glassm("doorglass",(0.5,0.6,0.62),0.12)
cyl((DX,DY,0.16),RD+0.05,0.03,mat("doorfloor",(0.3,0.3,0.32),0.3,0.5),40)
for k in range(28):
    a=k*360/28
    if -40<=((a+180)%360-180)<=40 or 140<=a<=220:
        ar=R(a); box((DX+RD*math.cos(ar),DY+RD*math.sin(ar),1.35),(0.23,0.025,2.4),dglass,rot=(0,0,ar+R(90)))
for zz in (0.16,2.55):
    bpy.ops.mesh.primitive_torus_add(major_radius=RD,minor_radius=0.04,location=(DX,DY,zz)); tr=bpy.context.object; tr.data.materials.append(metal)
cyl((DX,DY,2.58),RD,0.04,dglass,40)
bpy.ops.object.empty_add(location=(DX,DY,0)); ROT=bpy.context.object; ROT.name="Rotor"
post_=cyl((0,0,1.35),0.06,2.4,metal,12); post_.parent=ROT
for k in range(4):
    a=R(k*90)
    w=box((0.5*RD*math.cos(a),0.5*RD*math.sin(a),1.35),(0.95*RD,0.03,2.3),dglass,rot=(0,0,a)); w.parent=ROT
    for zz in (0.25,2.45): b=box((0.5*RD*math.cos(a),0.5*RD*math.sin(a),zz),(0.95*RD,0.05,0.05),metal,rot=(0,0,a)); b.parent=ROT
    h=box((0.75*RD*math.cos(a),0.75*RD*math.sin(a),1.1),(0.3,0.06,0.03),metal,rot=(0,0,a)); h.parent=ROT
# rotor angle A(t) in degrees (wings at A+0/90/180/270; Marco's compartment centre = A-135)
AK=[(0,-11.4),(9.4,45),(10.71,84),(17.5,84),(19.3,90),(20.58,92),(22.2,405),(22.83,585),(23.52,765),(24.86,1125),(25.5,1485),(26.32,2565),
    (27.98,2925),(31.9,3160),(39.6,3853),(43.45,4005),(47.2,4230),(51.5,4365),(52.5,4545),(55.0,4626),(60.3,4785),(DUR+0.5,5600)]
def A(t):
    for (t0,a0),(t1,a1) in zip(AK,AK[1:]):
        if t0<=t<=t1: return a0+(a1-a0)*(t-t0)/(t1-t0)
    return AK[-1][1]
t=0.0
while t<=DUR+0.2:
    ROT.rotation_euler=(0,0,R(A(t))); ROT.keyframe_insert("rotation_euler",index=2,frame=F(t)); t+=1/FPS
# ---- lobby
carpet=mat("carpet",(0.6,0.05,0.08),0.9)
box((0,10.1,0.13),(1.2,2.2,0.01),carpet); box((0,5.8,0.155),(1.2,2.8,0.01),carpet)
desk=mat("desk",(0.28,0.16,0.08),0.4)
box((0,11.3,0.7),(2.6,0.6,1.1),desk); box((0,11.3,1.27),(2.7,0.7,0.05),mat("deskTop",(0.9,0.88,0.85),0.2))
text("RECEPTION",(0,10.98,0.85),0.18,mat("gold",(0.9,0.72,0.3),0.25,1.0))
bell=sph((0.6,11.2,1.32),(0.06,0.06,0.04),MATS["gold"],12)
chand=mat("chand",(1,1,1),0.2,emit=(1,0.85,0.6),es=6)
for cx in (-1.2,1.2):
    for j in range(6): sph((cx+0.25*math.cos(j),10.2+0.25*math.sin(j),3.0-0.1*(j%2)),(0.06,0.06,0.09),chand,8)
    bpy.ops.object.light_add(type="POINT",location=(cx,10.2,2.8)); lp=bpy.context.object; lp.data.energy=120; lp.data.color=(1,0.85,0.6)
pot=mat("pot2",(0.85,0.85,0.8),0.4); leaf=mat("leaf2",(0.15,0.45,0.2),0.8)
for px in (-2.4,2.4):
    cyl((px,9.0,0.45),0.25,0.6,pot); sph((px,9.0,1.3),(0.45,0.45,0.7),leaf,12)
# luggage trolley outside
for px in (-2.2,2.2): cyl((px,7.6,0.6),0.2,0.9,mat("bush",(0.1,0.35,0.12),0.8),16)
# ===== characters =====
M=human("marco","Marco"); REC=human("elegantea","Receptionist"); MAN=human("elegante","Direttore"); GU=human("signore","Ospite")
_,TUR=make("Turista",1.0,0.4,0.5,0.5,0.68,{"asian":0.9,"caucasian":0.1,"african":0.0},"young_asian_male/young_asian_male.mhmat","short01/short01.mhclo","eyebrow001/eyebrow001.mhclo",["male_casualsuit04/male_casualsuit04.mhclo","fedora_cocked/fedora_cocked.mhclo"],"shoes06/shoes06.mhclo",0,0)
for o in bpy.data.objects:
    for m_ in o.modifiers:
        if m_.type=="SUBSURF": m_.render_levels=0
ALL=(M,REC,MAN,GU,TUR)
init_pose(ALL)
def snap(rig,t):
    f=F(t)
    for fc in fcurves(rig): fc.keyframe_points.insert(f,fc.evaluate(f))
def clap(rig,t0,t1):
    j=0; t=t0
    while t<t1:
        o=j%2
        K_(rig,"upperarm01.R",t,x=50,z=(8 if o else 24)); K_(rig,"lowerarm01.R",t,x=-75)
        K_(rig,"upperarm01.L",t,x=-50,z=-(8 if o else 24)); K_(rig,"lowerarm01.L",t,x=-75)
        t+=0.16; j+=1
    K_(rig,"upperarm01.R",t+0.3,x=0,z=38); K_(rig,"lowerarm01.R",t+0.3,x=-8); K_(rig,"upperarm01.L",t+0.3,x=0,z=-38); K_(rig,"lowerarm01.L",t+0.3,x=-8)
def ride(rig,t0,t1,off_fn,r=0.55,step=2):
    """carry rig around the door: polar angle = A(t)-135+off(t)"""
    f=F(t0)
    while f<=F(t1):
        t=(f-1)/FPS; th=A(t)-135+off_fn(t)
        KO(rig,t,x=DX+r*math.cos(R(th)),y=DY+r*math.sin(R(th)),z=SW+0.01,rz=th+180)
        f+=step
# staff positions
KO(REC,0,x=0,y=11.85,z=SW,rz=0); KO(MAN,0,x=1.9,y=11.0,z=SW,rz=-35); KO(GU,0,x=-2.0,y=10.2,z=SW,rz=35)
for j in range(10): K_(GU,"head",j*1.1,y=(10 if j%2 else -10))
# ---- r1-r2 Marco arrives with suitcase and sunglasses
KO(M,0,x=-6.5,y=5.2,z=SW,rz=90)
walk_to(M,2.0,7.9,(-6.5,5.2,SW),(-0.1,6.4,SW),90,0.5,24)
KO(M,8.1,rz=180)
K_(M,"head",7.1,x=0,z=0); K_(M,"head",7.4,x=-12,z=8)       # chin up, a star
walk_to(M,8.5,9.4,(-0.1,6.4,SW),(0,7.45,SW),180,0.4,20)
K_(M,"head",8.6,x=0,z=0)
# r3-r4 inside the door: carried until it stops, stuck
tin=9.4
ride(M,tin,T12-0.3,lambda t: (-18*min(1,max(0,(t-27.4)/0.6)) if t<43.4 else 0))
# r4 the reception stares
tr4=W("r4","reception")
for rig in (REC,MAN,GU): K_(rig,"head",tr4-0.3,y=0,x=0); K_(rig,"head",tr4,y=0,x=-4)
K_(GU,"head",tr4,y=-20); K_(MAN,"head",tr4,y=-25)
K_(M,"head",tr4,y=0); K_(M,"head",tr4+0.4,y=-40); K_(M,"head",E_("r4"),y=-40); K_(M,"head",E_("r4")+0.3,y=0)
# r5 push calmly (elegantly)
tp=W("r5","spingi")
K_(M,"upperarm01.L",tp-0.3,x=0,z=-38); K_(M,"lowerarm01.L",tp-0.3,x=-8)
push(M,tp,"L"); push(M,E_("r5")+0.3,"L"); push(M,E_("r5")+0.6,"L",on=False)
K_(M,"head",tp,x=-10,z=6)
for j in range(4): K_(M,"spine03",tp+j*0.4,x=(8 if j%2==0 else 2))
# r6-r7 spinning: stiff, arms out, head turning
t6=S_("r6")+0.5
for a,sg in (("R",1),("L",-1)): K_(M,f"upperarm01.{a}",t6-0.2,x=0,z=sg*38); K_(M,f"upperarm01.{a}",t6+0.2,x=0,z=sg*-50); K_(M,f"lowerarm01.{a}",t6+0.2,x=-10)
K_(M,"jaw",t6,x=0); K_(M,"jaw",t6+0.3,x=14)
for j in range(10): K_(M,"head",t6+0.3+j*0.65,y=(25 if j%2 else -25),x=-5)
for a,sg in (("R",1),("L",-1)): K_(M,f"upperarm01.{a}",E_("r7")+0.3,x=0,z=sg*-50); K_(M,f"upperarm01.{a}",E_("r7")+0.8,x=0,z=sg*38); K_(M,f"lowerarm01.{a}",E_("r7")+0.8,x=-8)
K_(M,"jaw",E_("r7")+0.5,x=14); K_(M,"jaw",E_("r7")+0.8,x=0); K_(M,"head",E_("r7")+0.8,y=0,x=0)
# r8 the Japanese tourist joins the compartment, takes photos
ttu=W("r8","turista")
KO(TUR,0,x=-60,y=0,z=0,rz=0)
JUMP(TUR,ttu-0.9,(-60,0,0,0),(0.3,5.6,SW,180))
walk_to(TUR,ttu-0.85,27.98,(0.3,5.6,SW),(0.17,7.48,SW),180,0.4,20)
ride(TUR,27.98,T12-0.3,lambda t: 18)
tph=W("r8","fa")
K_(TUR,"upperarm01.R",tph-0.4,x=0,z=38); K_(TUR,"upperarm01.R",tph,x=55,z=10); K_(TUR,"lowerarm01.R",tph,x=-112)
K_(TUR,"upperarm01.R",E_("r10"),x=55,z=10); K_(TUR,"upperarm01.R",E_("r10")+0.4,x=0,z=38); K_(TUR,"lowerarm01.R",E_("r10")+0.4,x=-8)
K_(TUR,"head",ttu,y=0); K_(TUR,"head",tph-0.3,y=0,x=0)
# r9-r10 Marco waves to the reception at every turn; she waves back
wave(M,"R",W("r9","saluta")-0.2,E_("r10")+0.4,0.3)
K_(M,"upperarm01.R",E_("r10")+0.7,x=0,z=38); K_(M,"lowerarm01.R",E_("r10")+0.7,x=-8)
wave(REC,"L",W("r10","saluta")-0.1,E_("r10")+0.5,0.3)
K_(REC,"upperarm01.L",E_("r10")+0.8,x=0,z=-38); K_(REC,"lowerarm01.L",E_("r10")+0.8,x=-8)
K_(REC,"jaw",S_("r10"),x=0); K_(REC,"jaw",S_("r10")+0.3,x=5)
# r11-r12 jump out to the street
tj=W("r12","salti")
snap(M,tj-0.35)
for s in "LR": K_(M,"upperleg01."+s,tj-0.15,x=35); K_(M,"lowerleg01."+s,tj-0.15,x=-60)
KO(M,tj-0.05,rz=180);
KO(M,tj+0.3,x=0.1,y=6.4,z=0.9,rz=180); KO(M,tj+0.7,x=0.15,y=5.5,z=SW,rz=180)
for s in "LR": K_(M,"upperleg01."+s,tj+0.3,x=50); K_(M,"lowerleg01."+s,tj+0.3,x=-80); K_(M,"upperleg01."+s,tj+0.7,x=20); K_(M,"lowerleg01."+s,tj+0.7,x=-40); K_(M,"upperleg01."+s,tj+1.0,x=0); K_(M,"lowerleg01."+s,tj+1.0,x=0)
for a,sg in (("R",1),("L",-1)): K_(M,f"upperarm01.{a}",tj,x=0,z=sg*-120); K_(M,f"upperarm01.{a}",tj+0.9,x=0,z=sg*38); K_(M,f"lowerarm01.{a}",tj+0.9,x=-8)
KO(M,tj+1.2,rz=180); KO(M,tj+1.6,rz=0)                          # turns to the camera with the wrong suitcase
K_(M,"head",tj+1.8,x=10,y=0); K_(M,"head",W("r12","valigia"),x=20,y=-30)
# tourist keeps spinning, then leaves before the night
KO(TUR,T12-0.3,x=0.2,y=7.5,z=SW); JUMP(TUR,T12-0.2,(0.2,7.5,SW,0),(-60,0,0,0))
# ===== night: r12-r13 Marco faces the door again
tn=T12-0.2
snap(M,tn-1/FPS); rest(M,tn); KO(M,tn,x=0,y=6.6,z=SW,rz=180); K_(M,"head",tn,x=0,y=0,z=0)
tbr=W("r14","respiri")
K_(M,"spine03",tbr,x=0); K_(M,"spine03",tbr+0.4,x=-6); K_(M,"spine03",tbr+0.8,x=0)
K_(M,"head",tbr,x=-5); K_(M,"head",tbr+0.4,x=-12)
te=W("r14","entri")
walk_to(M,51.0,51.5,(0,6.6,SW),(0,7.45,SW),180,0.35,20)
ride(M,51.5,52.5,lambda t:0,step=1)
walk_to(M,52.55,53.8,(0,8.55,SW),(0,10.7,SW),180,0.42,22)
K_(M,"head",53.8,x=-10)
# r14 the staff applauds
for rig in (REC,MAN,GU): clap(rig,S_("r15")-0.1,E_("r15")+0.6)
K_(GU,"head",S_("r15"),y=0); K_(MAN,"head",S_("r15"),y=0)
for a,sg in (("R",1),("L",-1)): K_(M,f"upperarm01.{a}",S_("r15")+0.3,x=0,z=sg*38); K_(M,f"upperarm01.{a}",S_("r15")+0.7,x=0,z=sg*-95); K_(M,f"lowerarm01.{a}",S_("r15")+0.7,x=-30)
for a,sg in (("R",1),("L",-1)): K_(M,f"upperarm01.{a}",E_("r15")+0.4,x=0,z=sg*-95); K_(M,f"upperarm01.{a}",E_("r15")+0.9,x=0,z=sg*38); K_(M,f"lowerarm01.{a}",E_("r15")+0.9,x=-8)
# r16 receptionist: "Benvenuto. Purtroppo siamo al completo."
lips(REC,"r16",12)
K_(REC,"head",S_("r16"),x=0,z=0); K_(REC,"head",W("r16","purtroppo"),x=8,z=-10)
K_(M,"jaw",W("r16","completo"),x=0); K_(M,"jaw",W("r16","completo")+0.3,x=13)
# r17 Marco slowly turns towards the exit... it is a revolving door
tt=W("r17","giri")
KO(M,tt-0.3,rz=180); KO(M,tt+0.9,rz=360)
K_(M,"jaw",tt,x=13); K_(M,"jaw",tt+0.5,x=0)
K_(M,"head",W("r17","girevole"),x=0,y=0); K_(M,"head",W("r17","girevole")+0.4,x=-6,y=0)
linear(ALL)
# ===== props =====
case_m=mat("suitcase",(0.35,0.2,0.1),0.5); case2_m=mat("suitcase2",(0.95,0.45,0.65),0.4)
def suitcase(m):
    bpy.ops.object.empty_add(location=(0,0,0)); c=bpy.context.object
    bd=box((0,0,0),(0.42,0.2,0.58),m); bd.parent=c; hdl=box((0,0,0.33),(0.16,0.03,0.08),MATS["doormetal"]); hdl.parent=c
    return c
c1=suitcase(case_m); c2=suitcase(case2_m); c3=suitcase(case2_m)
for j,(sx,sz) in enumerate(((-0.1,0.1),(0.08,-0.12),(0.12,0.12))):
    s_=box((sx,-0.105,sz),(0.12,0.01,0.09),mat(f"sticker{j}",[(1,0.9,0.1),(0.1,0.6,1),(0.2,0.8,0.3)][j],0.5)); s_.parent=c2
    s2=box((sx,-0.105,sz),(0.12,0.01,0.09),MATS[f"sticker{j}"]); s2.parent=c3
wp=wrist_pos(M,"wrist.R",3.0); hold(c1,M,"wrist.R",3.0,(wp.x,wp.y-0.1,wp.z-0.3),(0,0,0))
show_between(c1,0,tj-0.05)
wp=wrist_pos(TUR,"wrist.L",ttu-0.5); hold(c2,TUR,"wrist.L",ttu-0.5,(wp.x,wp.y,wp.z-0.3),(0,0,R(90)))
show_between(c2,ttu-0.9,T12-0.25)
wp=wrist_pos(M,"wrist.R",tj+1.0); hold(c3,M,"wrist.R",tj+1.0,(wp.x-0.1,wp.y,wp.z-0.3),(0,0,R(90)))
show_between(c3,tj,T12-0.25)
bpy.ops.object.empty_add(location=(0,0,0)); camb=bpy.context.object
cbd=box((0,0,0),(0.12,0.06,0.08),mat("camera",(0.08,0.08,0.08),0.3,0.5)); cbd.parent=camb
lens_=cyl((0,-0.05,0),0.03,0.05,mat("lens",(0.2,0.2,0.25),0.1,0.8),12,rot=(R(90),0,0)); lens_.parent=camb
wp=wrist_pos(TUR,"wrist.R",tph+0.3); hold(camb,TUR,"wrist.R",tph+0.3,(wp.x,wp.y,wp.z+0.06))
show_between(camb,ttu-0.9,T12-0.25)
# photo flashes
fl=sph((0,0,0),(0.05,0.05,0.05),mat("flash",(1,1,1),0.1,emit=(1,1,1),es=60),8); fl.parent=camb; fl.location=(0,-0.08,0.06)
fl.scale=(0,0,0); fl.keyframe_insert("scale",frame=1)
for tf in (30.9,31.7,33.4,36.0,38.5):
    fl.scale=(0,0,0); fl.keyframe_insert("scale",frame=F(tf)-1); fl.scale=(1,1,1); fl.keyframe_insert("scale",frame=F(tf)); fl.scale=(0,0,0); fl.keyframe_insert("scale",frame=F(tf)+2)
# sunglasses
sg_m=mat("sunglass",(0.02,0.02,0.02),0.1,0.6)
bpy.ops.object.empty_add(location=(0,0,0)); gl=bpy.context.object
bar=box((0,-0.008,0.006),(0.15,0.01,0.012),sg_m); bar.parent=gl
for gx in (-0.035,0.035): e=sph((gx,-0.012,-0.016),(0.032,0.006,0.024),sg_m,10); e.parent=gl
sc.frame_set(F(3.0)); bpy.context.view_layer.update()
hm=M.matrix_world @ M.pose.bones["head"].matrix
hp=hm.translation
hold(gl,M,"head",3.0,(hp.x+0.15,hp.y,hp.z+0.05),(0,0,R(90)))
show_between(gl,0,T12-0.25)
# ===== cameras =====
CS={}
CS["title"]=cam("title",(3.0,0.0,8.5),(0,7.8,1.0),24)
kanim(CS["title"],"location",[(0,(3.0,0.0,8.5)),(4.6,(2.4,1.5,6.0))])
CS["arrive"]=cam("arrive",(1.6,3.7,0.35),(-1.5,5.6,1.8),18)
CS["doorFront"]=cam("doorFront",(0.4,4.5,1.5),(0,8.0,1.3),24)
CS["recPOV"]=cam("recPOV",(0.55,12.35,1.75),(0.2,7.8,1.25),26)
CS["aquarium"]=cam("aquarium",(0.6,9.9,1.6),(0.35,7.6,1.55),30)
CS["doorSide"]=cam("doorSide",(2.3,6.4,1.5),(0.4,7.8,1.35),24)
CS["top"]=cam("top",(DX+0.01,DY,3.3),(DX,DY,0),14)
CS["recCU"]=cam("recCU",(0.45,11.0,1.72),(0,11.85,1.62),35)
CS["street"]=cam("street",(-2.6,3.9,1.2),(0,6.2,1.2),22)
CS["night"]=cam("night",(3.5,2.0,2.6),(0,7.3,1.5),22)
CS["marcoCU"]=cam("marcoCU",(1.3,7.5,1.72),(0,6.6,1.6),35)
CS["lobby"]=cam("lobby",(2.4,8.9,2.2),(-0.3,11.5,1.3),20)
CS["exit"]=cam("exit",(0.45,12.5,1.95),(-0.1,8.0,1.3),24)
shots=[(0,"title"),(S_("r2")-0.1,"arrive"),(S_("r3")-0.1,"doorFront"),(S_("r4")-0.1,"recPOV"),(W("r4","come")-0.1,"aquarium"),
 (S_("r5")-0.1,"doorSide"),(S_("r6")-0.1,"doorFront"),(W("r6","sei")-0.1,"top"),(S_("r8")-0.1,"doorFront"),(W("r8","ora")-0.1,"top"),
 (S_("r9")-0.1,"recPOV"),(S_("r10")-0.1,"recCU"),(S_("r11")-0.1,"doorSide"),(tj-0.2,"street"),
 (T12-0.2,"night"),(S_("r14")-0.1,"marcoCU"),(W("r14","ce")-0.1,"doorFront"),(S_("r15")-0.1,"lobby"),(S_("r16")-0.1,"recCU"),(S_("r17")-0.1,"exit"),(W("r17","girevole")-0.1,"top")]
if "--dbg" in sys.argv:
    CS["dbg"]=cam("dbg",(hp.x+0.7,hp.y-0.2,hp.z+0.08),(hp.x,hp.y,hp.z+0.08),50); shots=[(0,"dbg")]
cut(shots,CS)
finish()
