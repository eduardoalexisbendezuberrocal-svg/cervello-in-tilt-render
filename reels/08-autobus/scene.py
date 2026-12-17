import os; D=os.path.dirname(os.path.abspath(__file__)); HUMAN_PY=D+"/human.py"; TIMING=D+"/timing.json"
exec(open(D+"/lib.py").read())
NK=[(0,0),(S_("r13")-0.3,0),(S_("r13"),0.35),(S_("r15")-0.3,0.35),(S_("r15"),0.75)]
sky(NK)
FL=0.35   # bus floor height
CY=300.0  # countryside y
# ================= BUS (all parts parented to BUS) =================
bpy.ops.object.empty_add(location=(0,0,0)); BUS=bpy.context.object; BUS.name="BUS"
orange=mat("busorange",(0.95,0.42,0.08),0.35,0.3); white=mat("buswhite",(0.95,0.95,0.93),0.4); grey=mat("busgrey",(0.35,0.36,0.38),0.6)
bglass=glassm("busglass",(0.4,0.5,0.55),0.1); blk=mat("tire",(0.03,0.03,0.03),0.7)
parts=[]
L_=11.0; W_=2.5; H_=3.1
parts.append(box((0,0,FL/2+0.1),(L_,W_,FL),grey))               # floor block
parts.append(box((0,0,H_),(L_,W_,0.1),white))                    # roof
for s in (-1,1):
    y=s*W_/2
    parts.append(box((0,y,(FL+1.15)/2+0.1),(L_,0.08,1.15-FL+0.2),orange))   # lower panel
    parts.append(box((0,y,2.65),(L_,0.08,0.9),white))                        # upper panel
    for x in [-5.45+k*1.36 for k in range(9)]:
        parts.append(box((x,y,1.65),(0.12,0.08,1.0),white))
    parts.append(box((0,y,1.65),(L_,0.03,1.0),bglass))
for x,m in ((-L_/2,orange),):
    parts.append(box((x,0,1.7),(0.08,W_,2.8),m))
parts.append(box((L_/2,0,0.75),(0.08,W_,0.8),orange)); parts.append(box((L_/2,0,2.0),(0.03,W_,1.7),bglass)); parts.append(box((L_/2,0,2.95),(0.08,W_,0.25),orange))
sign=box((L_/2+0.05,0,2.95),(0.02,1.6,0.2),mat("busled",(1,0.6,0.1),0.3,emit=(1,0.55,0.05),es=3)); parts.append(sign)
for x in (3.6,-3.4):
    for s in (-1,1): parts.append(cyl((x,s*1.2,0.48),0.48,0.3,blk,20,rot=(R(90),0,0)))
inner=mat("businner",(0.85,0.85,0.82),0.7); parts.append(box((0,0,FL+0.2),(L_-0.2,W_-0.2,0.02),mat("busfloor",(0.25,0.27,0.3),0.8)))
parts.append(box((0,0,H_-0.08),(L_-0.2,W_-0.2,0.04),inner))
lightm=mat("buslight",(1,1,1),0.3,emit=(1,0.97,0.9),es=3)
for x in range(-4,5,2): parts.append(box((x,0,H_-0.12),(1.2,0.25,0.03),lightm))
pole=mat("buspole",(0.9,0.8,0.1),0.3,0.6)
for x in (2.7,-1.3,-3.3):
    for s in (-1,1): parts.append(cyl((x,s*0.3,1.7),0.025,2.7,pole,10))
seatm=mat("busseat",(0.15,0.25,0.55),0.7)
ROWS=[3.2,2.2,1.2,0.2,-1.8,-2.8,-3.8]
SEATS={}
for x in ROWS:
    for y in (-1.0,-0.5,0.5,1.0):
        s_=box((x,y,FL+0.45+0.2),(0.42,0.44,0.08),seatm); b_=box((x-0.22,y,FL+0.8+0.2),(0.06,0.44,0.55),seatm); parts+= [s_,b_]
        SEATS[(x,y)]=(x,y)
# driver cabin
parts.append(box((4.6,0.65,FL+0.65),(0.45,0.5,0.1),seatm)); parts.append(cyl((5.05,0.65,FL+1.15),0.2,0.04,blk,20,rot=(0,R(60),0)))
parts.append(box((5.2,0,FL+0.75),(0.4,W_-0.3,0.7),grey))
for p in parts: p.parent=BUS
bpy.ops.object.light_add(type="AREA",location=(0,0,H_-0.3)); BL=bpy.context.object; BL.data.size=8; BL.data.shape="RECTANGLE"; BL.data.size_y=2; BL.data.color=(1,0.95,0.85); BL.parent=BUS
for t,v in NK: BL.data.energy=250+500*v; BL.data.keyframe_insert("energy",frame=F(t))
# ================= city scenery (scrolls past the bus, parented to CITY) =================
bpy.ops.object.empty_add(location=(0,0,0)); CITY=bpy.context.object; CITY.name="CITY"
cp=[]
asph=mat("asphalt",(0.16,0.16,0.17),0.85); cp.append(box((0,0,-0.05),(600,16,0.1),asph))
side=tiles("sidewalk",(0.72,0.7,0.66),(0.64,0.62,0.58),1.5,0.8)
for s in (-1,1): cp.append(box((0,s*6.5,0.08),(600,3,0.16),side))
palette=[(0.93,0.75,0.55),(0.85,0.55,0.45),(0.95,0.85,0.65),(0.75,0.6,0.5),(0.9,0.68,0.42),(0.8,0.78,0.7),(0.88,0.5,0.38)]
awc=[(0.85,0.15,0.15),(0.1,0.45,0.3),(0.15,0.35,0.7),(0.95,0.65,0.1)]
wglass=mat("wglass",(0.08,0.1,0.12),0.05,0.3)
V=6.0
t_w0=S_("r9")-0.6; t_w1=E_("r9")+0.3   # stopped in front of a wall
WALLX=V*t_w0
for s in (-1,1):
    x=-60
    while x<300:
        if s<0 and abs(x-WALLX)<12: x+=6; continue
        h=random.choice([8,10,12,14]); c=palette[random.randrange(7)]
        cp.append(box((x,s*11,h/2),(5.9,6,h),mat(f"cf{c}",c,0.85)))
        for fl in range(1,int(h/3)):
            for wx in (-1.6,0,1.6): cp.append(box((x+wx,s*7.98,1.6+fl*3),(0.9,0.06,1.4),wglass))
        cp.append(box((x,s*7.6,2.6),(5,1.0,0.06),stripes(f"caw{x%4}{s}",awc[int(x/6)%4],(0.97,0.96,0.92),5),rot=(-s*R(20),0,0)))
        x+=6
for x in range(-60,300,15):
    for s in (-1,1):
        cp.append(cyl((x,s*5.3,2.5),0.07,5,mat("pole",(0.12,0.13,0.12),0.4,0.7),10))
cp.append(box((WALLX,-4.2,2.5),(26,0.4,5),mat("greywall",(0.55,0.55,0.53),0.95)))
for p in cp: p.parent=CITY
t_go=E_("r10")-0.4
def cityx(t):
    if t<t_w0: return -V*t
    if t<t_w1: return -V*t_w0
    if t<t_go: return -V*t_w0-V*(t-t_w1)
    return -V*t_w0-V*(t_go-t_w1)
for f in range(1,F(S_("r11"))+2,6):
    CITY.location.x=cityx((f-1)/FPS); CITY.keyframe_insert("location",frame=f)
JUMPC=S_("r11")-0.3
CITY.location=(CITY.location.x,0,0); CITY.keyframe_insert("location",frame=F(JUMPC)-1)
CITY.location=(0,-1000,0); CITY.keyframe_insert("location",frame=F(JUMPC))
# ================= countryside at y=CY =================
grass=mat("field",(0.32,0.5,0.18),0.95); road=mat("croad",(0.2,0.2,0.21),0.85)
box((0,CY,-0.06),(400,300,0.1),grass); box((0,CY,-0.0),(400,7,0.04),road)
for x in range(-120,121,4): box((x,CY,0.025),(2,0.12,0.01),mat("paint",(0.92,0.92,0.9),0.6))
hill=mat("hill",(0.28,0.45,0.16),0.95)
for k in range(12): sph((-150+k*28,CY+60+random.uniform(-10,10),-10),(25,18,18+random.uniform(0,8)),hill,24)
fence=mat("fence",(0.5,0.35,0.2),0.8)
for x in range(-40,41,3):
    box((x,CY-5,0.5),(0.08,0.08,1.0),fence)
box((0,CY-5,0.85),(81,0.05,0.07),fence); box((0,CY-5,0.5),(81,0.05,0.07),fence)
leaf=mat("leaf",(0.2,0.45,0.18),0.8); trunk=mat("trunk",(0.3,0.2,0.12),0.8)
for x,y in [(-20,CY-12),(15,CY-16),(30,CY+10),(-35,CY+9),(5,CY+14)]:
    cyl((x,y,1.5),0.15,3,trunk,10); sph((x,y,3.8),(1.8,1.8,2.2),leaf,14)
# bus stop sign
STX=-2.0
cyl((STX,CY-3.9,1.3),0.05,2.6,mat("pole",(0.12,0.13,0.12)),10)
box((STX,CY-3.9,2.6),(0.6,0.04,0.6),mat("stopsign",(0.1,0.4,0.8),0.5)); text("FERMATA",(STX,CY-3.93,2.6),0.11,mat("white2",(1,1,1),0.4,emit=(1,1,1),es=0.3))
# cow
def cow(loc,rz):
    wh=mat("cowwhite",(0.95,0.95,0.93),0.8); bk=mat("cowblack",(0.05,0.05,0.05),0.8); pink=mat("cowpink",(0.95,0.6,0.6),0.6)
    bpy.ops.object.empty_add(location=loc,rotation=(0,0,rz)); r=bpy.context.object; r.name="COW"
    ps=[sph((0,0,1.15),(0.95,0.42,0.42),wh,20)]
    for (x,y,z,sx) in ((0.3,0.38,1.25,0.25),(-0.4,-0.38,1.1,0.3),(-0.1,0.0,1.55,0.22),(0.55,-0.3,1.0,0.18)): ps.append(sph((x,y,z),(sx,0.08,sx*0.8),bk,12))
    for dx in (-0.6,0.6):
        for dy in (-0.25,0.25): ps.append(cyl((dx,dy,0.45),0.09,0.9,wh,10))
    ps.append(cyl((-0.98,0,1.0),0.03,0.6,wh,8,rot=(0,R(20),0)))
    ps.append(sph((0.35,0,0.75),(0.18,0.15,0.1),pink,10))
    for p in ps: p.parent=r
    bpy.ops.object.empty_add(location=(0.95,0,1.45)); hp=bpy.context.object; hp.parent=r; hp.name="COWHEAD"
    hs=[sph((0.2,0,0),(0.32,0.22,0.24),wh,16),sph((0.45,0,-0.1),(0.16,0.2,0.14),pink,12)]
    for s in (-1,1):
        hs.append(sph((0.12,s*0.27,0.12),(0.06,0.14,0.05),wh,10)); hs.append(cyl((0.08,s*0.15,0.27),0.03,0.2,mat("horn",(0.9,0.85,0.7),0.4),8,rot=(R(-s*30),0,0)))
        hs.append(sph((0.36,s*0.12,0.08),(0.035,0.035,0.035),bk,10)); hs.append(sph((0.52,s*0.06,-0.1),(0.02,0.02,0.02),bk,8))
    for p in hs: p.parent=hp
    return r,hp
COW,CH=cow((-4.0,CY-2.8,0),R(-20))
# ================= characters =================
M=human("marco","Marco"); SG=human("elegantea","Signora"); SN=human("signore","Signore"); GI=human("giulia","Giulia"); SP=human("sportivo","Ragazzo"); CH_=human("chiara","Chiara"); AU=human("operaio","Autista")
PASS=[(SG,(2.2,1.0)),(SN,(1.2,-1.0)),(GI,(1.2,0.5)),(SP,(-1.8,-0.5)),(CH_,(-2.8,1.0))]
ALLR=[M,AU]+[p for p,_ in PASS]; init_pose(ALLR)
SZ=FL-0.42+0.2
def BUSC(rig,_):
    c=rig.constraints.new("CHILD_OF"); c.target=BUS; c.inverse_matrix=Matrix.Identity(4); c.name="BUSC"; return c
def busc_keys(rig,ranges,end):
    c=rig.constraints["BUSC"]; c.influence=0; c.keyframe_insert("influence",frame=1)
    for a,b in ranges:
        c.influence=1; c.keyframe_insert("influence",frame=max(1,F(a)))
        c.influence=0; c.keyframe_insert("influence",frame=F(b))
    for fc in fcurves(rig):
        if "influence" in fc.data_path:
            for kp in fc.keyframe_points: kp.interpolation="CONSTANT"
def seatpose(rig,t):
    sit(rig,t); K_(rig,"upperarm01.R",t,x=35,z=30); K_(rig,"lowerarm01.R",t,x=-40); K_(rig,"upperarm01.L",t,x=-35,z=-30); K_(rig,"lowerarm01.L",t,x=40)
for rig,(x,y) in PASS:
    rig.parent=BUS; KO(rig,0,x=x,y=y,z=SZ,rz=90); seatpose(rig,0.05)
MS=(0.2,-1.0)
BUSC(M,[(0.0,None)]); KO(M,0,x=MS[0],y=MS[1],z=SZ,rz=90); seatpose(M,0.05)
BUSC(AU,[(0.0,None)]); KO(AU,0,x=4.6,y=0.65,z=SZ,rz=90); sit(AU,0.05)
K_(AU,"upperarm01.R",0.05,x=55,z=20); K_(AU,"upperarm01.L",0.05,x=-55,z=-20); K_(AU,"lowerarm01.R",0.05,x=-30); K_(AU,"lowerarm01.L",0.05,x=30)
# bored passengers
for rig,_ in PASS: K_(rig,"head",0.1,x=15)
# r3-r4 Marco remembers and laughs
t3=W("r3","ridi")
K_(M,"head",S_("r3"),x=0,y=0); K_(M,"head",S_("r3")+1.0,x=-10,y=20)
for j in range(12):
    t=t3+j*0.25; K_(M,"spine03",t,x=(14 if j%2 else -6)); K_(M,"head",t,x=(-20 if j%2 else 5),y=0)
K_(M,"upperarm01.L",t3,x=-35,z=-30); K_(M,"upperarm01.L",t3+0.4,x=-60,z=-20); K_(M,"lowerarm01.L",t3+0.4,x=-110)  # hand over nose
K_(M,"upperarm01.L",E_("r4")+0.2,x=-60,z=-20); K_(M,"upperarm01.L",E_("r4")+0.6,x=-35,z=-30); K_(M,"lowerarm01.L",E_("r4")+0.6,x=40)
K_(M,"spine03",E_("r4")+0.6,x=0); K_(M,"head",E_("r4")+0.6,x=0,y=0)
# r5 everyone turns (twist bodies), signora grabs bag
t5=W("r5","dodici")
for j,(rig,(x,y)) in enumerate(PASS):
    tt=t5+0.15*j; KO(rig,tt,rz=90); KO(rig,tt+0.3,rz=90+(60 if y>MS[1] else -60) if x>MS[0] else 90+(-30 if y>0 else 30)); K_(rig,"head",tt+0.3,x=0)
bag=box((0,0,0),(0.35,0.15,0.28),mat("bag",(0.45,0.12,0.1),0.4)); bag.parent=BUS
kanim(bag,"location",[(0,(2.45,1.0,FL+0.9)),(W("r5","signora"),(2.45,1.0,FL+0.9)),(W("r5","borsa"),(2.35,1.0,FL+1.15))])
# r6 cough
t6=W("r6","trasforma")
K_(M,"upperarm01.R",t6,x=35,z=30); K_(M,"upperarm01.R",t6+0.3,x=60,z=20); K_(M,"lowerarm01.R",t6+0.3,x=-110)
for j in range(10): K_(M,"spine03",t6+0.4+j*0.3,x=(25 if j%2==0 else 5))
K_(M,"upperarm01.R",E_("r6")+0.3,x=60,z=20); K_(M,"upperarm01.R",E_("r6")+0.7,x=35,z=30); K_(M,"lowerarm01.R",E_("r6")+0.7,x=-40); K_(M,"spine03",E_("r6")+0.7,x=0)
# r7 neighbours slide away
t7=S_("r7")+0.3
for rig,(x,y),dst in ((SN,(1.2,-1.0),(3.2,-1.0)),(GI,(1.2,0.5),(3.2,0.5)),(SP,(-1.8,-0.5),(-3.8,-0.5))):
    KO(rig,t7,x=x,y=y,rz=math.degrees(rig.rotation_euler[2])); KO(rig,t7+0.25,z=SZ+0.1,rz=90); KO(rig,t7+1.2,x=dst[0],y=dst[1],z=SZ+0.1); KO(rig,t7+1.4,z=SZ)
    K_(rig,"head",t7+1.4,x=0); K_(rig,"head",t7+1.8,y=(-50 if dst[1]<0 else 50) if False else 0)
# r8 point out the window, r9 everyone looks at the wall
t8=W("r8","indica")
K_(M,"upperarm01.R",t8-0.2,x=35,z=30); K_(M,"upperarm01.R",t8+0.2,x=15,z=-55); K_(M,"lowerarm01.R",t8+0.2,x=0); K_(M,"head",t8+0.2,y=0,x=0)
K_(M,"upperarm01.R",E_("r9"),x=15,z=-55); K_(M,"upperarm01.R",E_("r9")+0.4,x=35,z=30); K_(M,"lowerarm01.R",E_("r9")+0.4,x=-40)
t9=S_("r9")
for j,(rig,_) in enumerate(PASS):
    KO(rig,t9+0.1*j,rz=math.degrees(rig.rotation_euler[2])); KO(rig,t9+0.1*j+0.4,rz=20)
# r10 Marco gets off: stands, walks to rear door
t10=W("r10","scendi")
rest(M,t10); KO(M,t10,x=MS[0],y=MS[1],z=SZ,rz=90); KO(M,t10+0.3,z=FL+0.2,y=-0.2,rz=-90)
walk_to(M,t10+0.4,E_("r10")-0.2,(MS[0],-0.2,FL+0.2),(-0.9,-0.6,FL+0.2),-90,0.45,22)
KO(M,E_("r10")-0.2,rz=-90); KO(M,E_("r10")+0.1,rz=0)
# ---- countryside ----
JUMP(BUS,JUMPC,(0,0,0,0),(0,CY,0,0))
tex=JUMPC+0.2
JUMP(M,tex,(-0.9,-0.6,FL+0.2,0),(-0.9,CY-1.9,0.0,0))
walk_to(M,tex+0.1,tex+1.0,(-0.9,CY-1.9,0),(-0.9,CY-2.6,0),0,0.4,18)
for rig,_ in PASS: KO(rig,JUMPC,x=rig.location.x)   # keep
t_leave=W("r11","campagna")
kanim(BUS,"location",[(t_leave,(0,CY,0)),(t_leave+4.0,(45,CY,0))])
KO(M,S_("r11")+0.2,rz=0); KO(M,W("r11","mucca"),rz=0); KO(M,W("r11","mucca")+0.4,rz=-60)
kanim(CH,"rotation_euler",[(0,(0,0,0)),(W("r11","mucca"),(0,0,0)),(W("r11","mucca")+0.5,(0,R(10),R(-25)))])
K_(M,"head",S_("r12"),x=0,y=0); K_(M,"head",W("r12","giudica"),x=10)
# r13 walk along the road laughing again
t13=S_("r13")
KO(M,t13,rz=-60); KO(M,t13+0.3,rz=-90)
walk_to(M,t13+0.3,E_("r13")+0.3,(-0.9,CY-2.0,0),(-9,CY-1.5,0),-90,0.5,22)
tl=W("r13","ridi")
for j in range(8): K_(M,"spine03",tl+j*0.25,x=(12 if j%2 else -4)); K_(M,"head",tl+j*0.25,x=(-18 if j%2 else 4))
# r14 arms open, free
t14=W("r14","finalmente")
KO(M,E_("r13")+0.3,x=-9,y=CY-1.5,rz=-90); KO(M,S_("r14")+0.2,rz=-90)
for a,sg in (("R",1),("L",-1)): K_(M,f"upperarm01.{a}",S_("r14"),x=0,z=sg*38); K_(M,f"upperarm01.{a}",t14,x=0,z=sg*-60); K_(M,f"lowerarm01.{a}",t14,x=0)
K_(M,"head",t14,x=-20)
for a,sg in (("R",1),("L",-1)): K_(M,f"upperarm01.{a}",E_("r14")+0.2,x=0,z=sg*-60); K_(M,f"upperarm01.{a}",E_("r14")+0.7,x=0,z=sg*38); K_(M,f"lowerarm01.{a}",E_("r14")+0.7,x=-8)
K_(M,"head",E_("r14")+0.7,x=0)
# r15 empty bus arrives, Marco boards and sits
for rig,_ in PASS: KO(rig,S_("r15")-0.5,x=rig.location.x); 
for rig,_ in PASS:
    rig.location=(-300,0,0); rig.keyframe_insert("location",frame=F(S_("r15")-0.5))
ta=S_("r15")
kanim(BUS,"location",[(ta-2.0,(45,CY,0)),(ta-2.0+0.01,(-60,CY,0)),(ta+1.5,(-7,CY,0))])
tb=ta+2.0
M.location=(-9,CY-1.5,0); M.keyframe_insert("location",frame=F(tb)-1)
rest(M,tb-0.1)
JUMP(M,tb,(-9,CY-1.5,0,-90),(MS[0],MS[1],SZ,90)); seatpose(M,tb)
K_(M,"head",tb,x=0,y=0)
# r16 driver laughs, r17 looks back, coughs, points; r18 stops and gets off at the cow
t16=W("r16","ride")
for j in range(10): K_(AU,"spine03",t16+j*0.25,x=(12 if j%2 else -4)); K_(AU,"head",t16+j*0.25,x=(-15 if j%2 else 3))
t17=S_("r17")
KO(AU,t17,rz=90); KO(AU,t17+0.4,rz=150); K_(AU,"head",t17+0.4,x=0)
tco=W("r17","tossisce")
K_(AU,"upperarm01.R",tco,x=55,z=20); K_(AU,"upperarm01.R",tco+0.3,x=60,z=20); K_(AU,"lowerarm01.R",tco+0.3,x=-110)
for j in range(4): K_(AU,"spine03",tco+0.3+j*0.25,x=(22 if j%2==0 else 5))
tpo=W("r17","indica")
K_(AU,"upperarm01.R",tpo,x=15,z=-55); K_(AU,"lowerarm01.R",tpo,x=0)
K_(M,"head",tpo,y=0); K_(M,"head",tpo+0.4,y=40)
# bus drives back to the cow stop during r17/r18
kanim(BUS,"location",[(ta+1.5,(-7,CY,0)),(tb+0.4,(-7,CY,0)),(W("r18","ferma"),(0,CY,0))])
t18=W("r18","scende")
rest(AU,t18-0.3)
KO(AU,t18-0.3,x=4.6,y=0.65,z=SZ,rz=150); KO(AU,t18,z=FL+0.2,x=4.6,y=0.0,rz=-90)
walk_to(AU,t18,t18+0.8,(4.6,0.0,FL+0.2),(4.3,-0.9,FL+0.2),-120,0.4,20)
AU_end=(4.3,CY-0.9,FL+0.2)
AU.location=(4.3,-0.9,FL+0.2); AU.keyframe_insert("location",frame=F(t18+0.8))
JUMP(AU,t18+0.85,(4.3,-0.9,FL+0.2,-120),(4.3,CY-1.9,0,-120))
walk_to(AU,t18+0.9,E_("r18")+0.2,(4.3,CY-1.9,0),(-2.8,CY-3.6,0),-100,0.45,22)
KO(AU,E_("r18")+0.2,rz=-100); KO(AU,E_("r18")+0.6,rz=0)
K_(AU,"upperarm01.L",E_("r18")+0.6,x=0,z=-38); K_(AU,"upperarm01.L",E_("r18")+1.0,x=-20,z=-130)   # arm around... the cow
# AU was parented to BUS from start: keys before t18+0.85 are local; fine because BUS at its location
K_(M,"head",S_("r19"),y=40); K_(M,"head",S_("r19")+0.6,y=0,x=-5)
busc_keys(M,[(0.0,tex),(tb,DUR+5)],DUR); busc_keys(AU,[(0.0,t18+0.85)],DUR)
linear(ALLR+[BUS])
# ================= cameras =================
CS={}
CS["title"]=cam("title",(-12,-3.5,10),(0,0,1.2),22)
CS["inWide"]=cam("inWide",(4.2,0.1,2.4),(-3,0,1.0),18)
CS["marcoCU"]=cam("marcoCU",(0.95,-0.12,1.75),(MS[0],MS[1],1.6),30)
CS["back"]=cam("back",(-0.6,-0.8,1.95),(3.2,0.2,1.3),22)
CS["signora"]=cam("signora",(3.7,-0.25,1.85),(2.2,1.0,1.5),28)
CS["roof"]=cam("roof",(0.7,0.0,H_-0.2),(0.5,-0.2,0.5),16)
CS["window"]=cam("window",(0.6,0.9,1.9),(0.0,-3.5,1.6),24)
CS["side"]=cam("side",(0.5,-3.6,0.7),(0.0,-1.0,2.0),18)
CS["stop"]=cam("stop",(-4.5,CY-7.5,0.6),(-1.5,CY,2.0),20)
CS["cowCU"]=cam("cowCU",(-1.5,CY-3.9,1.5),(-2.92,CY-3.19,1.45),35)
CS["marcoCow"]=cam("marcoCow",(-2.2,CY-3.9,1.6),(-0.9,CY-2.6,1.65),32)
CS["walk"]=cam("walk",(0,0,0),(0,0,0),26)
CS["drone"]=cam("drone",(-9.1,CY-1.5,6),(-9,CY-1.5,0),30)
CS["arrive"]=cam("arrive",(-14,CY-6.5,1.2),(-6,CY,1.5),24)
CS["mirror"]=cam("mirror",(5.45,0.0,1.9),(4.6,0.65,1.72),24,BUS)
CS["driverBack"]=cam("driverBack",(1.0,-0.3,1.9),(4.6,0.6,1.6),28,BUS)
CS["exit"]=cam("exit",(-0.5,CY-9.5,1.7),(-1.2,CY-2.6,1.3),24)
CS["alone"]=cam("alone",(-3.6,0,2.3),(1.5,-0.6,1.2),20,BUS)
CS["aloneCU"]=cam("aloneCU",(0.95,-0.12,1.75),(MS[0],MS[1],1.6),30,BUS)
c=CS["walk"]; t=S_("r13")
while t<=E_("r13")+0.6:
    sc.frame_set(F(t)); x=M.location.x; aim(c,(x+2.8,CY+0.3,1.4),(x,CY-1.8,1.3),t); t+=0.5
kanim(CS["drone"],"location",[(S_("r14"),(-9.1,CY-1.5,6)),(E_("r14")+0.5,(-9.1,CY-1.5,22))])
kanim(CS["title"],"location",[(0,(-12,-3.5,10)),(S_("r2"),(-8,-3,6.5))])
kanim(CS["alone"],"location",[(S_("r19"),(-3.6,0,2.3)),(E_("r19")+2.5,(-4.8,0,2.5))])
shots=[(0,"title"),(S_("r2")-0.2,"inWide"),(S_("r3")-0.1,"marcoCU"),(W("r4","con"),"marcoCU"),(S_("r5")-0.2,"back"),(W("r5","signora")-0.1,"signora"),
 (S_("r6")-0.2,"marcoCU"),(S_("r7")-0.1,"roof"),(S_("r8")-0.2,"marcoCU"),(W("r9","guardano")-0.3,"window"),(W("r9","muro")-0.2,"side"),
 (S_("r10")-0.2,"inWide"),(JUMPC,"stop"),(W("r11","mucca")-0.1,"cowCU"),(S_("r12")+0.4,"marcoCow"),(W("r12","giudica")-0.1,"cowCU"),
 (S_("r13")-0.1,"walk"),(S_("r14")-0.1,"drone"),(S_("r15")-0.4,"arrive"),(tb+0.1,"aloneCU"),
 (S_("r16")-0.2,"mirror"),(S_("r17")-0.1,"driverBack"),(W("r18","scende")-0.1,"exit"),(S_("r19")-0.2,"aloneCU"),(S_("r19")+1.0,"alone")]
cut(shots,CS)
finish()
