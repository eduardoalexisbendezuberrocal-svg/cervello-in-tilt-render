import os; D=os.path.dirname(os.path.abspath(__file__)); HUMAN_PY=D+"/human.py"; TIMING=D+"/timing.json"
exec(open(D+"/lib.py").read())
# Reel 11 - "Cosa fare se ti siedi al tavolo sbagliato"
# Locations: pizzeria terrace at dusk (street, y~5.4) -> karaoke club at night (room centred at (0,-28))
NK=[(0,0.45)]
sky(NK)
street({0:dict(name="PIZZERIA",interior=True)},90,NK)
SW=0.15                      # sidewalk height
TX,TY=0.0,5.4                # long family table
chk=tiles("checker11",(0.1,0.45,0.2),(0.97,0.95,0.92),10,0.7)
box((TX,TY,0.92),(2.6,0.95,0.04),chk)
tlm=mat("tleg",(0.15,0.15,0.15),0.4,0.6)
for dx in (-1.15,1.15):
    for dy in (-0.38,0.38): box((TX+dx,TY+dy,0.53),(0.05,0.05,0.76),tlm)
bpy.ops.object.light_add(type="AREA",location=(TX,TY,3.2)); L=bpy.context.object; L.data.size=3.0; L.data.energy=260; L.data.color=(1,0.82,0.6)
chm=mat("chairw",(0.25,0.15,0.08),0.6)
SEAT={"DAD":((-0.55,TY+0.6),0),"GIU":((0.55,TY+0.6),0),"M":((-0.55,TY-0.6),180),"NON":((1.62,TY),-90),"MOM":((-1.62,TY),90)}
for k,((x,y),rz) in SEAT.items():
    dx=-0.12*math.cos(R(rz-90)); dy=-0.12*math.sin(R(rz-90))
    chair((x+dx,y+dy,SW),R(rz+90),chm)
# pizzas, glasses
pz_base=mat("pizzabase",(0.9,0.68,0.35),0.7); pz_tom=mat("pizzatom",(0.75,0.12,0.06),0.6); pz_moz=mat("pizzamoz",(0.98,0.95,0.85),0.5)
for px in (-0.6,0.15,0.9):
    cyl((px,TY,0.95),0.22,0.02,pz_base,24); cyl((px,TY,0.962),0.19,0.01,pz_tom,24)
    for j in range(5): sph((px+0.11*math.cos(j*1.3),TY+0.11*math.sin(j*1.3),0.97),(0.035,0.035,0.01),pz_moz,8)
glassm_=glassm("wineglass",(0.6,0.1,0.15),0.35)
for gx,gy in ((-0.3,TY-0.3),(-0.35,TY+0.3),(0.7,TY+0.3),(1.3,TY-0.15),(-1.3,TY+0.15)):
    cyl((gx,gy,1.0),0.035,0.14,glassm_,12)
# birthday cake (appears in r7)
cake=cyl((TX-0.15,TY,1.02),0.2,0.16,mat("cake",(0.98,0.85,0.88),0.6),24)
ct=cyl((0,0,0.085),0.205,0.02,mat("icing",(0.95,0.95,0.98),0.4),24); ct.parent=cake
c90=text("90",(0,-0.21,0.02),0.12,mat("cake90",(0.85,0.1,0.3),0.5)); c90.parent=cake
for j,cx in enumerate((-0.07,0.07)):
    cd=cyl((cx,0,0.16),0.012,0.12,mat("candle",(0.97,0.95,0.85),0.6),8); cd.parent=cake
    fl=sph((cx,0,0.24),(0.012,0.012,0.025),mat("flame",(1,0.7,0.3),0.3,emit=(1,0.6,0.2),es=25),8); fl.parent=cake
# ===== karaoke club =====
KX,KY=0.0,-28.0
kw=mat("karwall",(0.12,0.08,0.18),0.8); kf=tiles("karfloor",(0.08,0.06,0.1),(0.25,0.1,0.3),3,0.3)
room(KX,KY,9,8,3.6,kw,kf,"kar",skip=("n",))
box((-1.25,-24.0,1.8),(6.5,0.1,3.6),kw); box((3.75,-24.0,1.8),(1.5,0.1,3.6),kw); box((2.5,-24.0,3.0),(1.0,0.1,1.2),kw)
box((KX,-31.0,0.2),(9,2,0.4),mat("stage",(0.18,0.1,0.06),0.5))
box((KX,-30.0,0.41),(9,0.06,0.02),mat("stageedge",(1,0.85,0.3),0.3,emit=(1,0.8,0.3),es=4))
text("KARAOKE",(KX,-31.9,2.7),0.55,mat("neon",(1,0.2,0.7),0.3,emit=(1,0.15,0.6),es=12),rot=(R(90),0,R(180)))
scr=box((-3.0,-31.92,1.7),(1.6,0.05,1.0),mat("screen",(0.1,0.3,0.9),0.3,emit=(0.2,0.45,1),es=3))
ball=sph((KX,KY,3.15),(0.25,0.25,0.25),mat("disco",(0.9,0.9,0.95),0.05,1.0),16)
kanim(ball,"rotation_euler",[(0,(0,0,0)),(DUR,(0,0,R(720)))])
for cx,col,tgt in ((-2.2,(1,0.2,0.7),(-0.5,-30.9,1.6)),(2.2,(0.2,0.7,1),(0.5,-30.9,1.6)),(0,(1,0.85,0.4),(0,-30.9,1.2))):
    bpy.ops.object.light_add(type="SPOT",location=(cx,-27.0,3.4)); sp=bpy.context.object
    sp.data.energy=900; sp.data.color=col; sp.data.spot_size=R(40); sp.data.spot_blend=0.4
    d=Vector(tgt)-Vector((cx,-27.0,3.4)); sp.rotation_euler=d.to_track_quat("-Z","Y").to_euler()
for px,col in ((-3.5,(0.8,0.1,1)),(3.5,(0.1,0.6,1)),(0,(1,0.3,0.5))):
    bpy.ops.object.light_add(type="POINT",location=(px,-26.0,2.6)); pl=bpy.context.object; pl.data.color=col; pl.data.shadow_soft_size=0.4
    for j in range(int(DUR/0.5)): pl.data.energy=150 if j%2 else 420; pl.data.keyframe_insert("energy",frame=F(j*0.5))
bpy.ops.object.light_add(type="AREA",location=(KX,-27.0,3.45)); L2=bpy.context.object; L2.data.size=5; L2.data.energy=220; L2.data.color=(0.8,0.7,1)
# string of bulbs inside the club
bulbk=mat("bulbk",(1,1,1),0.3,emit=(1,0.6,0.9),es=6)
for j in range(24): u=j/23; sph((-4.3+8.6*u,-24.4,3.3-0.4*math.sin(math.pi*u)),(0.06,0.06,0.06),bulbk,8)
# ===== characters =====
M=human("marco","Marco"); G=human("giulia","Giulia"); NON=human("nonna","Nonna")
BAM=human("bambino","Bambino"); DAD=human("signore","Papa"); MOM=human("elegantea","Mamma")
ALL=(M,G,NON,BAM,DAD,MOM)
init_pose(ALL)
SZ=-0.42+SW
def snap(rig,t):
    """freeze every channel of rig at time t (keys at F(t))"""
    f=F(t)
    for fc in fcurves(rig): fc.keyframe_points.insert(f,fc.evaluate(f))
def jump(rig,t,new):
    """teleport: keep everything as it is up to the frame before t, then new (x,y,z,rz) at t"""
    snap(rig,t-1/FPS)
    x,y,z,rz=new; KO(rig,t,x=x,y=y,z=z,rz=rz)
def seat_at(rig,t,k):
    (x,y),rz=SEAT[k]; sit(rig,t); KO(rig,t,x=x,y=y,z=SZ,rz=rz)
    K_(rig,"upperarm01.R",t,x=35,z=25); K_(rig,"lowerarm01.R",t,x=-45); K_(rig,"upperarm01.L",t,x=-35,z=-25); K_(rig,"lowerarm01.L",t,x=-45)
def stand(rig,t,x,y,rz):
    for s in "LR": K_(rig,"upperleg01."+s,t,x=0); K_(rig,"lowerleg01."+s,t,x=0)
    KO(rig,t,x=x,y=y,z=SW,rz=rz)
def clap(rig,t0,t1):
    j=0; t=t0
    while t<t1:
        o=j%2
        K_(rig,"upperarm01.R",t,x=50,z=(8 if o else 24)); K_(rig,"lowerarm01.R",t,x=-75)
        K_(rig,"upperarm01.L",t,x=-50,z=-(8 if o else 24)); K_(rig,"lowerarm01.L",t,x=-75)
        t+=0.16; j+=1
    K_(rig,"upperarm01.R",t+0.3,x=0,z=38); K_(rig,"lowerarm01.R",t+0.3,x=-8); K_(rig,"upperarm01.L",t+0.3,x=0,z=-38); K_(rig,"lowerarm01.L",t+0.3,x=-8)
def sway(rig,t0,t1,amp=8,per=0.5,bone="spine03"):
    j=0; t=t0
    while t<t1: K_(rig,bone,t,y=(amp if j%2 else -amp)); t+=per; j+=1
    K_(rig,bone,t,y=0)
def raise_glass(rig,t,arm="R"):
    if arm=="R": K_(rig,"upperarm01.R",t-0.3,x=35,z=25); K_(rig,"upperarm01.R",t,x=105,z=20); K_(rig,"lowerarm01.R",t,x=-25)
def lower_arm(rig,t):
    K_(rig,"upperarm01.R",t,x=35,z=25); K_(rig,"lowerarm01.R",t,x=-45)
# ---- pizzeria: family seated from the start
for rig,k in ((DAD,"DAD"),(NON,"NON"),(MOM,"MOM")): seat_at(rig,0,k)
stand(BAM,0,0.55,TY-0.75,180)
K_(BAM,"upperarm01.R",0,x=60,z=20); K_(BAM,"lowerarm01.R",0,x=-90)     # holds a slice near the mouth
for j in range(int(12.8/0.3)): K_(BAM,"jaw",j*0.3,x=(10 if j%2 else 0))  # chewing...
K_(BAM,"jaw",12.85,x=6); K_(BAM,"jaw",13.0,x=14)                       # ...stops, mouth open
K_(BAM,"head",12.9,x=0); K_(BAM,"head",13.2,x=-6)
KO(G,0,x=-70,y=-40,z=0,rz=0)                                          # Giulia off stage until the club
# family looks at each other / chatting
for rig,amt in ((DAD,15),(MOM,-12)):
    for j in range(8): K_(rig,"head",j*0.9,y=(amt if j%2 else -amt*0.3))
    K_(rig,"head",8.3,y=0)
# ---- r1-r2 Marco comes back from the bathroom, sits, takes a slice
KO(M,0,x=-1.6,y=7.9,z=SW,rz=0)
tsi=W("r2","siedi")
walk_to(M,1.4,4.0,(-1.6,7.9,SW),(-2.3,4.3,SW),-14,0.45,24)
walk_to(M,4.0,tsi-0.15,(-2.3,4.3,SW),(-0.55,4.45,SW),90,0.42,22)
KO(M,tsi-0.05,rz=180)
seat_at(M,tsi+0.15,"M")
tf=W("r2","fetta")
K_(M,"upperarm01.R",tf-0.2,x=35,z=25); K_(M,"upperarm01.R",tf+0.25,x=55,z=10); K_(M,"lowerarm01.R",tf+0.25,x=-110)
for j in range(4): K_(M,"jaw",tf+0.3+j*0.3,x=(9 if j%2==0 else 0))
K_(M,"jaw",S_("r3"),x=0)
# r3 looks up, freezes
K_(M,"head",S_("r3"),x=12); K_(M,"head",S_("r3")+0.3,x=-8)
for j,yy in enumerate((0,-30,30,-20,0)): K_(M,"head",W("r3","non")+j*0.25,y=yy,x=-8)
# r4 nonna stares
tn=W("r4","nonna")
K_(NON,"head",tn-0.2,x=0,y=0); K_(NON,"head",tn+0.2,x=-4,y=-12)
# r5 smile (open grin + head tilt)
ts=W("r5","sorridi")
K_(M,"jaw",ts-0.1,x=0); K_(M,"jaw",ts+0.15,x=7); K_(M,"head",ts+0.15,x=-5,z=10)
K_(M,"jaw",E_("r5")+0.3,x=7); K_(M,"jaw",E_("r5")+0.6,x=0); K_(M,"head",E_("r5")+0.6,x=0,z=0,y=0)
K_(M,"upperarm01.R",tf+1.5,x=55,z=10); K_(M,"lowerarm01.R",tf+1.5,x=-110); K_(M,"upperarm01.R",tf+1.9,x=35,z=25); K_(M,"lowerarm01.R",tf+1.9,x=-45)
# r6 toast: Marco raises the glass, then everybody
ta=W("r6","alza")
raise_glass(M,ta+0.3)
tc=W("r6","al")
for rig in (DAD,MOM,NON): raise_glass(rig,tc+0.2)
for rig in (M,DAD,MOM,NON): K_(rig,"upperarm01.R",E_("r6")+0.2,x=105,z=20); lower_arm(rig,E_("r6")+0.6)
# r7 cake: everybody looks at the nonna; she smiles
tk=W("r7","compleanno")
for rig,yy in ((DAD,30),(MOM,-35)): K_(rig,"head",tk,y=0); K_(rig,"head",tk+0.4,y=yy)
for rig in (DAD,MOM): K_(rig,"head",E_("r7")+0.5,y=yy if False else 0)
K_(NON,"head",tk,x=-4,y=-12); K_(NON,"head",tk+0.4,x=8,y=0); K_(NON,"jaw",tk+0.4,x=6)
K_(NON,"jaw",E_("r7"),x=6); K_(NON,"jaw",E_("r7")+0.3,x=0)
# r8 speech: Marco stands up and gestures; nonna cries
t8=S_("r8")
snap(M,t8-0.25); stand(M,t8+0.1,-0.55,TY-1.1,180)
for s in "LR": K_(M,"upperleg01."+s,t8-0.2,x=-85); K_(M,"lowerleg01."+s,t8-0.2,x=85)
for j in range(7):
    t=t8+0.5+j*0.5
    if j%2==0: K_(M,"upperarm01.R",t,x=65,z=0); K_(M,"lowerarm01.R",t,x=-40); K_(M,"upperarm01.L",t,x=0,z=-38); K_(M,"lowerarm01.L",t,x=-10)
    else: K_(M,"upperarm01.L",t,x=-65,z=0); K_(M,"lowerarm01.L",t,x=-40); K_(M,"upperarm01.R",t,x=20,z=30); K_(M,"lowerarm01.R",t,x=-20)
    K_(M,"head",t,y=(15 if j%2 else -15),x=0)
rest(M,E_("r8")+0.2); K_(M,"head",E_("r8")+0.2,y=0)
tp=W("r8","lei")
K_(NON,"upperarm01.R",tp-0.3,x=35,z=25); K_(NON,"upperarm01.L",tp-0.3,x=-35,z=-25)
K_(NON,"upperarm01.R",tp+0.1,x=72,z=36); K_(NON,"lowerarm01.R",tp+0.1,x=-122); K_(NON,"upperarm01.L",tp+0.1,x=-72,z=-36); K_(NON,"lowerarm01.L",tp+0.1,x=-122)
K_(NON,"head",tp-0.1,x=8,y=0); K_(NON,"head",tp+0.2,x=22)
for j in range(5): K_(NON,"spine03",tp+0.2+j*0.25,x=(10 if j%2 else 4))
# r9 everybody sings (sway), Marco sneaks away east along the south side
t9=S_("r9")
K_(NON,"upperarm01.R",t9-0.2,x=72,z=36); K_(NON,"upperarm01.L",t9-0.2,x=-72,z=-36)
K_(NON,"head",t9-0.2,x=22); K_(NON,"head",t9+0.3,x=0,y=-15)
for rig in (NON,): K_(rig,"upperarm01.R",t9+0.3,x=35,z=25); K_(rig,"lowerarm01.R",t9+0.3,x=-45); K_(rig,"upperarm01.L",t9+0.3,x=-35,z=-25); K_(rig,"lowerarm01.L",t9+0.3,x=-45)
for rig in (DAD,MOM,NON,BAM): sway(rig,t9,E_("r10")+0.5,7,0.45)
for rig in (DAD,MOM): lips(rig,"r9",10)
tw=W("r9","scivola")
walk_to(M,tw-0.2,E_("r9")+0.4,(-0.55,TY-1.1,SW),(1.55,TY-1.0,SW),90,0.4,18)
for j in range(4): K_(M,"head",tw+j*0.35,y=(25 if j%2 else -10))
# r10 nonna grabs Marco's arm (her left side faces the south)
tg=W("r10","prende")
K_(NON,"upperarm01.L",tg-0.4,x=-35,z=-25); K_(NON,"lowerarm01.L",tg-0.4,x=-45)
K_(NON,"upperarm01.L",tg,x=-45,z=25); K_(NON,"lowerarm01.L",tg,x=-15); K_(NON,"head",tg,x=0,y=25)
KO(M,tg+0.1,rz=90); KO(M,tg+0.25,rz=125)
K_(M,"upperarm01.L",tg,x=0,z=-38); K_(M,"upperarm01.L",tg+0.15,x=-25,z=-50); K_(M,"lowerarm01.L",tg+0.15,x=-10)
K_(M,"head",tg+0.2,y=30,x=10)
# ===== r11 karaoke (teleport everybody) =====
tK=S_("r11")-0.25
STG=0.4+0.0
jump(M,tK,(-0.55,-30.9,STG,180)); rest(M,tK); K_(M,"head",tK,x=0,y=0,z=0); K_(M,"jaw",tK,x=0)
jump(NON,tK,(0.55,-30.9,STG,180)); rest(NON,tK); K_(NON,"head",tK,x=0,y=0,z=0); K_(NON,"spine03",tK,y=0,x=0)
jump(DAD,tK,(-1.5,-27.2,0.0,0)); rest(DAD,tK); K_(DAD,"head",tK,x=-8,y=0); K_(DAD,"spine03",tK,y=0)
jump(MOM,tK,(-0.7,-27.4,0.0,0)); rest(MOM,tK); K_(MOM,"head",tK,x=-8,y=0); K_(MOM,"spine03",tK,y=0)
jump(BAM,tK,(0.2,-27.0,0.0,0)); rest(BAM,tK); K_(BAM,"head",tK,x=-12,y=0); K_(BAM,"jaw",tK,x=0); K_(BAM,"spine03",tK,y=0)
# mics to mouth
for rig in (M,NON): K_(rig,"upperarm01.R",tK,x=30,z=28); K_(rig,"lowerarm01.R",tK,x=-130)
lips(M,"r11",12); lips(NON,"r11",14)
# r12 audience applauds; nonna dances, Marco stiff
clap(DAD,S_("r12"),E_("r12")); clap(MOM,S_("r12"),E_("r12")); clap(BAM,S_("r12")+0.1,E_("r12"))
td=W("r12","nonna")
t=S_("r12"); j=0
while t<E_("r13"):
    K_(NON,"spine03",t,y=(12 if j%2 else -12),z=(8 if j%2 else -8)); K_(NON,"head",t,y=(-15 if j%2 else 15))
    t+=0.32; j+=1
wave(NON,"L",td-0.2,E_("r13"),0.32)
for j in range(int((E_("r13")-S_("r12"))/0.32)): KO(NON,S_("r12")+j*0.32,x=0.55+(0.06 if j%2 else -0.06))
lips(NON,"r12",14)
K_(M,"head",td,y=0); K_(M,"head",td+0.3,y=-35)
# r13 Giulia enters through the door
tG=S_("r13")-0.3
jump(G,tG,(2.5,-23.2,0.0,-15))
walk_to(G,tG+0.05,W("r13","amica")+0.2,(2.5,-23.2,0.0),(1.5,-25.8,0.0),-20,0.45,22)
KO(G,W("r13","amica")+0.5,rz=0)
tq=W("r13","quella")
K_(M,"head",tq-0.3,y=-35,x=0); K_(M,"head",tq,y=20,x=-5)
K_(M,"jaw",tq,x=0); K_(M,"jaw",tq+0.2,x=12)
K_(M,"upperarm01.R",tq+0.1,x=30,z=28); K_(M,"lowerarm01.R",tq+0.1,x=-130); K_(M,"upperarm01.R",tq+0.4,x=20,z=35); K_(M,"lowerarm01.R",tq+0.4,x=-30)   # mic drops to the side
# r14 Giulia, arms crossed
tx=S_("r14")-0.3
for a,sg in (("R",1),("L",-1)):
    K_(G,f"upperarm01.{a}",tx-0.3,x=0,z=sg*38)
    K_(G,f"upperarm01.{a}",tx,x=0,z=sg*38); K_(G,f"lowerarm01.{a}",tx,x=-8)
K_(G,"head",tx,x=-5,y=0,z=0); K_(G,"head",tx+0.6,x=-8,y=-12,z=12)
for j in range(4): K_(G,"upperleg01.R",E_("r14")-1.0+j*0.25,x=(6 if j%2 else 0))      # foot tapping
# r15 the nonna rushes off the stage and hugs Giulia
tr=E_("r14")-0.7
K_(NON,"upperarm01.R",tr-0.2,x=30,z=28); K_(NON,"lowerarm01.R",tr-0.2,x=-130)
snap(NON,tr-0.05)
rest(NON,tr+0.1); K_(NON,"spine03",tr+0.1,y=0,z=0,x=0); K_(NON,"head",tr+0.1,x=0,y=0)
KO(NON,tr+0.1,x=0.55)
walk_to(NON,tr+0.1,W("r15","grida")-0.1,(0.55,-30.9,STG),(1.5,-26.4,0.0),165,0.35,26)
KO(NON,W("r15","grida")+0.1,rz=180)
th=W("r15","grida")
for a,sg in (("R",1),("L",-1)):
    K_(NON,f"upperarm01.{a}",th,x=sg*70,z=sg*50); K_(NON,f"lowerarm01.{a}",th,x=-60)
K_(NON,"head",th,x=-15); lips(NON,"r15",16)
for a,sg in (("R",1),("L",-1)):
    K_(G,f"upperarm01.{a}",th-0.1,x=0,z=sg*38); K_(G,f"lowerarm01.{a}",th-0.1,x=-8)
    K_(G,f"upperarm01.{a}",th+0.3,x=sg*55,z=sg*30); K_(G,f"lowerarm01.{a}",th+0.3,x=-50)
K_(G,"head",th+0.3,x=0,y=0)
# Marco walks off the stage towards them
tm=S_("r15")+0.2
rest(M,tm-0.1)
walk_to(M,tm,E_("r15")+0.3,(-0.55,-30.9,STG),(0.55,-27.7,0.0),165,0.42,22)
KO(M,E_("r15")+0.5,rz=150)
# r16 Giulia and Marco look at each other
t16=S_("r16")
K_(G,"head",t16,x=0,y=0); K_(G,"head",t16+0.4,x=5,y=40)
K_(M,"head",t16+0.2,x=0,y=0); K_(M,"jaw",t16,x=0); K_(M,"jaw",W("r16","eri"),x=10)
K_(NON,"head",t16,x=-15); K_(NON,"head",t16+0.5,x=-15,y=-25)
for rig in (DAD,MOM,BAM): K_(rig,"head",t16,x=-8,y=0); K_(rig,"head",t16+0.6,x=0,y=35)
K_(BAM,"head",E_("r16")+0.3,x=0,y=35)
linear(ALL)
# ===== props held in hands (after all poses are keyed) =====
slice_=cyl((0,0,0),0.09,0.012,mat("slice",(0.95,0.7,0.3),0.7),3)
wp=wrist_pos(M,"wrist.R",tf+0.3); hold(slice_,M,"wrist.R",tf+0.3,(wp.x,wp.y+0.05,wp.z),(R(15),0,0)); show_between(slice_,tf-0.05,tf+1.7)
bslice=cyl((0,0,0),0.075,0.01,MATS["slice"],3)
wp=wrist_pos(BAM,"wrist.R",0.5); hold(bslice,BAM,"wrist.R",0.5,(wp.x,wp.y+0.04,wp.z-0.01),(R(15),0,0)); show_between(bslice,0,S_("r11")-0.3)
gl=cyl((0,0,0),0.035,0.15,glassm_,12)
wp=wrist_pos(M,"wrist.R",ta+0.4); hold(gl,M,"wrist.R",ta+0.4,(wp.x,wp.y,wp.z+0.08)); show_between(gl,ta,S_("r8")-0.2)
show_between(cake,tk-0.4,S_("r11")-0.3)
micm=mat("mic",(0.1,0.1,0.1),0.3,0.8)
for rig in (M,NON):
    mic=cyl((0,0,0),0.022,0.2,micm,10); hd=sph((0,0,0.12),(0.035,0.035,0.04),mat("michead",(0.6,0.6,0.62),0.3,1.0),8); hd.parent=mic
    wp=wrist_pos(rig,"wrist.R",tK+0.3); hold(mic,rig,"wrist.R",tK+0.3,(wp.x,wp.y,wp.z+0.08),(R(-20),0,0)); show_between(mic,tK,(tr if rig is NON else tm))
# ===== cameras =====
CS={}
CS["title"]=cam("title",(-5,1.0,8),(0,5.6,0.8),24)
kanim(CS["title"],"location",[(0,(-5,1.0,8)),(4.3,(-3.5,2.0,5.5))])
CS["side"]=cam("side",(3.4,2.6,1.6),(-0.6,5.2,1.0),24)
CS["marcoCU"]=cam("marcoCU",(0.0,5.72,1.32),(-0.55,4.8,1.28),35)
CS["pan"]=cam("pan",(-2.25,4.58,1.7),(0,5.4,1.1),24)
for j in range(9):
    a=R(200+130*j/8); aim(CS["pan"],(TX+2.9*math.cos(a),TY+2.9*math.sin(a),2.1),(TX,TY+0.2,1.0),S_("r3")-0.1+j*(E_("r3")-S_("r3")+0.6)/8)
CS["nonnaCU"]=cam("nonnaCU",(0.85,5.28,1.3),(1.62,5.4,1.25),35)
CS["bambinoCU"]=cam("bambinoCU",(0.62,5.62,1.18),(0.55,4.65,1.05),35)
CS["top"]=cam("top",(TX+0.01,TY,4.3),(TX,TY,0.9),22)
CS["cakeCU"]=cam("cakeCU",(0.05,4.25,1.32),(-0.15,5.4,1.0),26)
CS["low"]=cam("low",(-1.2,6.5,1.0),(-0.55,4.3,1.8),20)
CS["grab"]=cam("grab",(3.3,3.4,1.45),(1.5,5.0,1.1),26)
CS["kWide"]=cam("kWide",(-1.2,-24.5,2.8),(0,-30.6,1.4),20)
CS["audience"]=cam("audience",(1.2,-30.4,2.0),(-0.6,-27.2,1.3),24)
CS["lowStage"]=cam("lowStage",(0.3,-29.2,0.45),(0,-30.9,1.9),18)
CS["door"]=cam("door",(-0.5,-29.6,1.9),(2.5,-24.0,1.4),24)
CS["marcoStage"]=cam("marcoStage",(-0.4,-29.5,1.95),(-0.55,-30.9,2.0),35)
CS["giuliaCU"]=cam("giuliaCU",(1.42,-26.95,1.65),(1.5,-25.8,1.6),35)
CS["hug"]=cam("hug",(3.4,-28.2,1.7),(1.5,-26.1,1.3),26)
CS["two"]=cam("two",(-0.15,-28.3,1.8),(1.5,-25.8,1.5),28)
CS["marcoEnd"]=cam("marcoEnd",(1.05,-26.85,1.66),(0.55,-27.7,1.62),35)
CS["endTop"]=cam("endTop",(1.0,-27.0,3.45),(1.0,-26.9,0.5),16)
shots=[(0,"title"),(tsi-0.5,"side"),(tf-0.1,"marcoCU"),(S_("r3")-0.1,"pan"),(S_("r4")-0.1,"nonnaCU"),(W("r4","bambino")-0.1,"bambinoCU"),
 (S_("r5")-0.1,"marcoCU"),(S_("r6")-0.1,"side"),(W("r6","chi")-0.15,"top"),(S_("r7")-0.1,"cakeCU"),(W("r7","ottimo")-0.1,"marcoCU"),
 (S_("r8")-0.1,"low"),(tp-0.1,"nonnaCU"),(S_("r9")-0.1,"side"),(S_("r10")-0.1,"grab"),
 (S_("r11")-0.1,"kWide"),(S_("r12")-0.1,"audience"),(td-0.1,"lowStage"),(S_("r13")-0.1,"door"),(tq-0.1,"marcoStage"),
 (S_("r14")-0.1,"giuliaCU"),(S_("r15")-0.1,"hug"),(S_("r16")-0.1,"two"),(W("r16","eri")-0.1,"marcoEnd"),(W("r16","da")-0.1,"endTop")]
cut(shots,CS)
finish()
