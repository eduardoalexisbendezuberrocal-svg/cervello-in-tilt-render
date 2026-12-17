import os; D=os.path.dirname(os.path.abspath(__file__)); HUMAN_PY=D+"/human.py"; TIMING=D+"/timing.json"
exec(open(D+"/lib.py").read())
tROOF=W("r15","ultimo")-0.4
NK=[(0,0),(tROOF-0.1,0),(tROOF,0.45)]
sky(NK)
# ===== elevator cabin at origin (interior x -0.8..0.8, y -0.8..0.8, z 0..2.4); door on -y side =====
steel=mat("steel",(0.75,0.75,0.78),0.3,0.9); woodp=mat("cabwood",(0.45,0.3,0.18),0.5); flo=tiles("cabfloor",(0.2,0.2,0.22),(0.3,0.3,0.32),4,0.4)
box((0,0,-0.02),(1.8,1.8,0.04),flo)
box((0,0.85,1.2),(1.8,0.1,2.4),mat("mirror",(0.85,0.88,0.9),0.02,1.0))
for s in (-1,1): box((s*0.85,0,1.2),(0.1,1.8,2.4),woodp); box((s*0.79,0,0.95),(0.04,1.4,0.05),steel)
box((0,0,2.45),(1.8,1.8,0.1),steel)
cl=box((0,0,2.39),(1.0,1.0,0.02),mat("cablight",(1,1,1),0.3,emit=(1,0.97,0.9),es=4))
bpy.ops.object.light_add(type="AREA",location=(0,0,2.3)); CL=bpy.context.object; CL.data.size=1.2; CL.data.energy=120
for s in (-1,1): box((s*0.65,-0.85,1.2),(0.3,0.1,2.4),steel)     # door jambs
box((0,-0.85,2.32),(1.6,0.1,0.16),steel)
doors=[]
for s in (-1,1):
    d=box((s*0.25,-0.9,1.1),(0.5,0.04,2.2),steel); doors.append((d,s))
# floor display above door (inside face, facing +y)
box((0,-0.79,2.05),(0.5,0.02,0.24),mat("dispbg",(0.02,0.02,0.02),0.3))
red=mat("led",(1,0.1,0.05),0.3,emit=(1,0.1,0.03),es=2)
DIG={}
for lab in ["T","1","2","3","4","5","6","12","27","38","40","41","42"]:
    t=text(lab,(0,-0.775,2.05),0.17,red,rot=(R(90),0,R(180)),extrude=0.002); DIG[lab]=t
def disp(seq):
    for k,(t0,lab) in enumerate(seq):
        t1=seq[k+1][0]-1/FPS if k+1<len(seq) else DUR+1
        show_between(DIG[lab],t0,t1)
# panel buttons
box((0.78,-0.5,1.2),(0.02,0.18,0.5),steel)
for k in range(6): sph((0.765,-0.5,1.0+k*0.07),(0.01,0.025,0.025),mat("btn",(0.9,0.9,0.8),0.3,emit=(1,0.9,0.6),es=0.5),8)
# ===== lobby (group) =====
bpy.ops.object.empty_add(location=(0,0,0)); LOB=bpy.context.object; LOB.name="LOBBY"
lp=[]
marble=tiles("marble",(0.92,0.9,0.86),(0.82,0.8,0.76),1.2,0.15)
lp.append(box((0,-5,-0.02),(12,8.4,0.04),marble))
lw=mat("lobbywall",(0.55,0.42,0.32),0.8)
lp.append(box((0,-0.95,2.0),(12,0.1,4),lw)); lp.append(box((-6,-5,2),(0.1,8.4,4),lw)); lp.append(box((6,-5,2),(0.1,8.4,4),lw))
lp.append(box((0,-5,4),(12,8.4,0.1),mat("lobbyceil",(0.95,0.95,0.93),0.8)))
lp.append(box((0,-9.2,2),(12,0.1,4),lw))
for x in (-2.2,2.2): lp.append(box((x,-1.0,1.15),(1.5,0.06,2.3),steel))   # other elevator doors
pot=mat("pot",(0.55,0.33,0.2),0.7); leaf=mat("leaf",(0.2,0.45,0.18),0.8)
for x in (-4.5,4.5): lp.append(cyl((x,-1.8,0.4),0.35,0.8,pot)); lp.append(sph((x,-1.8,1.4),(0.6,0.6,0.9),leaf,12))
for x in (-3,0,3):
    l_=box((x,-5,3.94),(1.2,1.2,0.02),mat("lobbylamp",(1,1,1),0.3,emit=(1,0.95,0.85),es=4)); lp.append(l_)
for p in lp: p.parent=LOB
bpy.ops.object.light_add(type="AREA",location=(0,-5,3.8)); LL=bpy.context.object; LL.data.size=8; LL.data.energy=250; LL.parent=LOB
# ===== rooftop (group), hidden far until tROOF =====
bpy.ops.object.empty_add(location=(0,0,-500)); ROOF=bpy.context.object; ROOF.name="ROOF"
rp=[]
rp.append(box((0,-8,-0.05),(20,16,0.1),mat("roofconc",(0.55,0.54,0.52),0.9)))
hm=mat("roofhut",(0.7,0.68,0.64),0.85)
for x in (-1.0,1.0): rp.append(box((x,-0.95,1.6),(0.6,0.1,3.2),hm))
rp.append(box((0,-0.95,2.85),(1.4,0.1,0.7),hm))
for x in (-1.6,1.6): rp.append(box((x,0,1.6),(0.8,2,3.2),MATS["roofhut"]))
rail=mat("rail",(0.2,0.2,0.22),0.4,0.7)
for x in range(-9,10): rp.append(box((x,-15.9,0.55),(0.05,0.05,1.1),rail))
rp.append(box((0,-15.9,1.1),(19,0.06,0.06),rail))
bl=mat("skyline",(0.15,0.15,0.2),0.9); wl=mat("winlit",(0.12,0.14,0.17),0.1,0.3,emit=(1,0.78,0.45),es=2.0)
for k in range(26):
    x=-70+k*5.5+random.uniform(-1,1); h=random.uniform(-30,10); y=-50-random.uniform(0,30)
    rp.append(box((x,y,h/2-30),(4.5,4.5,h+60),bl))
    for fl in range(6):
        if random.random()<0.6: rp.append(box((x+random.uniform(-1.4,1.4),y+2.27,h-2-fl*3),(0.7,0.05,1.0),wl))
for p in rp: p.parent=ROOF
kanim(LOB,"location",[(0,(0,0,0)),(tROOF-1/24,(0,0,0)),(tROOF,(0,0,-500))])
kanim(ROOF,"location",[(0,(0,0,-500)),(tROOF-1/24,(0,0,-500)),(tROOF,(0,0,0))])
# warm sunset key light on the roof
bpy.ops.object.light_add(type="SUN",rotation=(R(80),0,R(10))); SS=bpy.context.object; SS.data.color=(1,0.55,0.3)
kanim(SS.data,"energy",[(0,0),(tROOF-0.05,0),(tROOF,3.0)])
# ===== characters =====
M=human("marco","Marco"); S=human("elegante","Sconosciuto")
init_pose((M,S))
MP=(-0.25,0.2); SP_=(0.2,0.12)
# doors
def door_anim(keys):   # keys: list of (t,open 0/1)
    for d,s in doors:
        for t,o in keys:
            d.location=(s*(0.25+0.5*o),-0.9,1.1); d.keyframe_insert("location",frame=F(t))
tin=S_("r2")+1.4
t_close=S_("r4")+2.6
door_anim([(0,1),(t_close,1),(t_close+0.8,0),(tROOF+0.2,0),(tROOF+1.0,1)])
# r2: Marco enters looking at phone
walk_to(M,S_("r2")-1.5,tin,(-0.1,-4.0,0),(MP[0],MP[1],0),180,0.5,22)
KO(M,tin,rz=180); KO(M,tin+0.5,rz=0)
def phone_pose(rig,t):
    K_(rig,"upperarm01.R",t,x=50,z=25); K_(rig,"lowerarm01.R",t,x=-95); K_(rig,"head",t,x=25)
def phone_ear(rig,t):
    K_(rig,"upperarm01.R",t,x=30,z=-60); K_(rig,"lowerarm01.R",t,x=-140); K_(rig,"head",t,x=0,y=0)
phone_pose(M,S_("r2")-1.4)
K_(M,"upperarm01.R",S_("r2")-1.8,x=0,z=38)
# r3 phone dies: shock
t0=W("r3","zero")
K_(M,"head",t0,x=25); K_(M,"head",t0+0.4,x=10); K_(M,"spine03",t0+0.4,x=-6)
# r4 stranger enters and stands too close
KO(S,0,x=-30,y=-4,z=0,rz=180)
JUMP(S,S_("r4")-0.8,(-30,-4,0,180),(0.6,-3.5,0,180))
walk_to(S,S_("r4")-0.8,S_("r4")+1.6,(0.6,-3.5,0),(SP_[0],SP_[1]-0.1,0),170,0.5,22)
KO(S,S_("r4")+1.6,rz=170); KO(S,S_("r4")+2.0,rz=0)
tv=W("r4","troppo")
KO(S,tv,x=SP_[0],y=SP_[1]-0.1); KO(S,tv+0.4,x=0.08)
KO(M,tv,x=MP[0]); KO(M,tv+0.4,x=-0.4)
K_(M,"head",tv+0.3,y=0); K_(M,"head",tv+0.6,y=-25)   # side glance
# phone screen material (on/off)
phm=mat("phscreen",(0.1,0.1,0.12),0.2,emit=(0.6,0.75,1),es=1.5)
pins=phm.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
keyval(pins,[(0,1.5),(t0-0.05,1.5),(t0,0.0)])
tON=W("r17","accendi")+0.3; tOFF=W("r17","rispegni")+0.3
keyval(pins,[(tON-0.05,0.0),(tON,1.8),(tOFF-0.05,1.8),(tOFF,0)])
phone=box((0,0,0),(0.08,0.012,0.16),mat("phone",(0.03,0.03,0.035),0.3,0.5))
scr=box((0,-0.008,0),(0.07,0.004,0.14),phm); scr.parent=phone
wp=wrist_pos(M,"wrist.R",S_("r2")+0.5)
hold(phone,M,"wrist.R",S_("r2")+0.5,(wp.x+0.02,wp.y-0.04,wp.z+0.04),(R(60),0,R(10)))
# r5-r6 staring at the numbers
t5=S_("r5")
for rig in (M,S): K_(rig,"head",t5,x=0,y=0); K_(rig,"head",t5+0.5,x=-25,y=0)
K_(M,"upperarm01.R",t5,x=50,z=25); K_(M,"upperarm01.R",t5+0.4,x=0,z=38); K_(M,"lowerarm01.R",t5+0.4,x=8)
disp([(0,"T"),(t_close+1.5,"1"),(S_("r5")+1.6,"2"),(W("r6","tre"),"3"),(W("r6","quattro"),"4"),(S_("r13")-1.0,"5"),
      (S_("r14")+0.2,"6"),(S_("r14")+0.7,"12"),(S_("r14")+1.2,"27"),(S_("r14")+1.7,"38"),(S_("r14")+2.1,"40"),(S_("r14")+2.4,"41"),(E_("r14")-0.1,"42")])
for rig in (M,S): K_(rig,"head",E_("r6")+0.2,x=-25); K_(rig,"head",E_("r6")+0.6,x=0)
# r7-r9 weather talk
t8=W("r8","bella")
KO(M,t8-0.3,rz=0); KO(M,t8,rz=40); K_(M,"upperarm01.R",t8,x=0,z=38); K_(M,"upperarm01.R",t8+0.3,x=45,z=10); K_(M,"lowerarm01.R",t8+0.3,x=-40)
K_(M,"upperarm01.R",E_("r8")+0.3,x=45,z=10); K_(M,"upperarm01.R",E_("r8")+0.7,x=0,z=38); K_(M,"lowerarm01.R",E_("r8")+0.7,x=8)
KO(S,S_("r9")-0.3,rz=0); KO(S,S_("r9"),rz=-25); lips(S,"r9")
KO(M,E_("r9")+0.4,rz=40); KO(M,E_("r9")+0.8,rz=0)
KO(S,E_("r9")+0.4,rz=-25); KO(S,E_("r9")+0.8,rz=0)
# r10-r12 fake phone call
t10=W("r10","fingi")
phone_ear(M,t10+0.3); K_(M,"upperarm01.R",t10,x=0,z=38)
for j in range(6): K_(M,"head",S_("r11")+j*0.45,x=(8 if j%2 else -4),y=(10 if j%2 else -5))
K_(M,"upperarm01.L",S_("r11"),x=0,z=-38); K_(M,"upperarm01.L",S_("r11")+0.4,x=-40,z=-10); K_(M,"lowerarm01.L",S_("r11")+0.4,x=40)   # gesturing
K_(M,"upperarm01.L",E_("r11"),x=-40,z=-10); K_(M,"upperarm01.L",E_("r11")+0.4,x=0,z=-38); K_(M,"lowerarm01.L",E_("r11")+0.4,x=-8)
ts=W("r12","sconosciuto")
KO(S,ts,rz=0); KO(S,ts+0.4,rz=-30); K_(S,"head",ts+0.4,x=20); K_(S,"spine03",ts+0.4,x=10)
tl=W("r12","sai")
K_(M,"head",tl,y=0); K_(M,"head",tl+0.3,y=-30)
KO(S,E_("r12")+0.3,rz=-30); KO(S,E_("r12")+0.7,rz=0); K_(S,"head",E_("r12")+0.7,x=0); K_(S,"spine03",E_("r12")+0.7,x=0)
phone_ear(M,E_("r12")); K_(M,"upperarm01.R",E_("r12")+0.5,x=0,z=38); K_(M,"lowerarm01.R",E_("r12")+0.5,x=8); K_(M,"head",E_("r12")+0.5,y=0,x=0)
show_between(phone,S_("r2")-1.3,E_("r12")+0.45)
# r13 resigned, r14 talking about everything (turned to each other), light cycles
t14=S_("r14")
KO(M,t14,rz=0); KO(M,t14+0.4,rz=60); KO(S,t14,rz=0); KO(S,t14+0.4,rz=-60)
for j in range(9):
    t=t14+0.5+j*0.4
    rig=M if j%2==0 else S; sg=1
    K_(rig,"upperarm01.R",t,x=50,z=10); K_(rig,"lowerarm01.R",t,x=-40); K_(rig,"upperarm01.R",t+0.35,x=0,z=38); K_(rig,"lowerarm01.R",t+0.35,x=8)
cpow=CL.data
kanim(cpow,"color",[(t14,(1,1,1)),(t14+1.0,(1,0.6,0.35)),(t14+1.8,(0.4,0.5,1.0)),(t14+2.6,(1,0.95,0.85)),(E_("r14"),(1,1,1))])
kanim(cpow,"energy",[(t14,120),(t14+1.8,40),(E_("r14"),120)])
# r15 roof: walk out, Marco cries, stranger arm around shoulder
tw=tROOF+1.0
walk_to(M,tw,tw+1.8,(MP[0]-0.15,MP[1],0),(-0.5,-2.6,0),0,0.5,22)
walk_to(S,tw+0.2,tw+2.0,(0.08,SP_[1],0),(0.15,-2.5,0),0,0.5,22)
KO(M,tw-0.4,rz=60); KO(M,tw,rz=0); KO(S,tw-0.4,rz=-60); KO(S,tw,rz=0)
tc=W("r15","piangi")
K_(M,"upperarm01.L",tc,x=0,z=-38); K_(M,"upperarm01.L",tc+0.4,x=-60,z=-20); K_(M,"lowerarm01.L",tc+0.4,x=-110)
K_(M,"upperarm01.R",tc,x=0,z=38); K_(M,"upperarm01.R",tc+0.4,x=60,z=20); K_(M,"lowerarm01.R",tc+0.4,x=-110)
for j in range(8): K_(M,"spine03",tc+0.4+j*0.3,x=(14 if j%2 else 6)); K_(M,"head",tc+0.4+j*0.3,x=(30 if j%2 else 20))
K_(S,"upperarm01.R",tc,x=0,z=38); K_(S,"upperarm01.R",tc+0.5,x=-20,z=-130); K_(S,"lowerarm01.R",tc+0.5,x=-60)
K_(S,"head",tc+0.5,y=20)
# r16 charger
tcg=W("r16","caricatore")
K_(S,"upperarm01.R",S_("r16"),x=-20,z=-130); K_(S,"upperarm01.R",S_("r16")+0.4,x=0,z=38)
KO(S,S_("r16")+0.4,rz=0); KO(S,S_("r16")+0.8,rz=-45)
K_(S,"upperarm01.R",tcg-0.2,x=0,z=38); K_(S,"upperarm01.R",tcg+0.3,x=65,z=10); K_(S,"lowerarm01.R",tcg+0.3,x=-15)
for a,sg in (("R",1),("L",-1)): K_(M,f"upperarm01.{a}",S_("r16"),x=sg*60,z=sg*20); K_(M,f"upperarm01.{a}",S_("r16")+0.5,x=0,z=sg*38); K_(M,f"lowerarm01.{a}",S_("r16")+0.5,x=sg*8)
K_(M,"spine03",S_("r16")+0.5,x=0); K_(M,"head",S_("r16")+0.5,x=0)
KO(M,S_("r16")+0.4,rz=0); KO(M,S_("r16")+0.8,rz=45)
charger=box((0,0,0),(0.06,0.06,0.04),mat("charger",(0.97,0.97,0.97),0.4))
cab=cyl((0,0,-0.25),0.006,0.5,MATS["charger"],6); cab.parent=charger
wpS=wrist_pos(S,"wrist.R",tcg+0.5)
hold(charger,S,"wrist.R",tcg+0.5,(wpS.x,wpS.y,wpS.z-0.02))
show_between(charger,tcg+0.05,E_("r16")+1.0)
# r17: phone back in Marco's hand, lights up, he turns it off; final shrug
phone2=box((0,0,0),(0.08,0.012,0.16),MATS["phone"]); scr2=box((0,-0.008,0),(0.07,0.004,0.14),phm); scr2.parent=phone2
phone_pose(M,S_("r17")-0.2)
wp2=wrist_pos(M,"wrist.R",S_("r17")+0.3)
hold(phone2,M,"wrist.R",S_("r17")+0.3,(wp2.x+0.02,wp2.y-0.04,wp2.z+0.04),(R(60),0,R(10)))
show_between(phone2,S_("r17")-0.1,DUR+1)
K_(M,"head",tOFF+0.3,x=25); K_(M,"head",tOFF+0.8,x=-15,y=0)
K_(M,"upperarm01.R",tOFF+0.9,x=50,z=25); K_(M,"upperarm01.R",tOFF+1.4,x=0,z=38); K_(M,"lowerarm01.R",tOFF+1.4,x=8)
K_(S,"upperarm01.R",E_("r17")-0.2,x=0,z=38)
linear((M,S))
# insert prop: big phone screens (1%, black, 300 notifiche)
IP=Vector((0,-60,1.0)); props=[]
box(IP,(0.75,0.06,1.5),MATS["phone"])
s1=box(IP+Vector((0,-0.035,0)),(0.68,0.02,1.38),mat("scrw",(0.95,0.97,1),0.3,emit=(0.95,0.97,1),es=1.0))
bat=text("1%",IP+Vector((0,-0.05,0.1)),0.32,mat("redb",(0.9,0.1,0.05),0.4,emit=(1,0.1,0.05),es=1),extrude=0.002)
n3=text("300",IP+Vector((0,-0.05,0.2)),0.3,mat("darkb",(0.1,0.1,0.12),0.5),extrude=0.002)
n3b=text("notifiche",IP+Vector((0,-0.05,-0.05)),0.12,MATS["darkb"],extrude=0.002)
for o,a,b in ((s1,0,t0-0.05),(bat,0,t0-0.05),(n3,tON,tOFF-0.05),(n3b,tON,tOFF-0.05)): show_between(o,a,b)
s1.scale=(0.68,0.02,1.38); s1.keyframe_insert("scale",frame=F(tON)); s1.keyframe_insert("scale",frame=F(tOFF)-1); s1.scale=(0,0,0); s1.keyframe_insert("scale",frame=F(tOFF))
bpy.ops.object.light_add(type="AREA",location=tuple(IP+Vector((0,-1.5,0.5)))); L=bpy.context.object; L.data.energy=60; L.rotation_euler=(R(90),0,0)
# ===== cameras =====
CS={}
CS["title"]=cam("title",(-2.5,-7.8,2.8),(-0.1,-3,1.2),22)
CS["inCorner"]=cam("inCorner",(0.62,0.62,2.25),(-0.1,-1.2,1.0),16)
CS["lobbyIn"]=cam("lobbyIn",(0.4,-3.2,1.6),(0,0.3,1.35),24)
CS["phoneOS"]=cam("phoneOS",(-0.45,0.65,1.95),(MP[0]+0.05,MP[1]-0.35,1.2),28)
CS["insert"]=cam("insert",tuple(IP+Vector((0,-2.4,0))),tuple(IP),40)
CS["front"]=cam("front",(0.0,-0.72,1.55),(-0.02,0.3,1.55),16)
CS["top"]=cam("top",(0.0,0.05,2.36),(0.0,0.0,0.5),14)
CS["disp"]=cam("disp",(0.05,-0.25,1.7),(0,-0.78,2.05),35)
CS["lowUp"]=cam("lowUp",(-0.15,-0.55,1.0),(MP[0]-0.15,MP[1],1.75),18)
CS["strangerCU"]=cam("strangerCU",(-0.3,-0.6,1.75),(0.1,0.1,1.72),28)
CS["marcoCU"]=cam("marcoCU",(0.25,-0.6,1.75),(-0.4,0.2,1.72),28)
CS["roofWide"]=cam("roofWide",(3.5,-9,2.2),(0,-1.5,1.3),24)
CS["cry"]=cam("cry",(-0.9,-4.0,1.7),(-0.4,-2.5,1.6),32)
CS["charger"]=cam("charger",(1.2,-3.6,1.5),(0.0,-2.4,1.35),30)
CS["end"]=cam("end",(0,-6.5,1.8),(-0.2,-2.5,1.4),26)
kanim(CS["end"],"location",[(tOFF,(0,-6.5,1.8)),(DUR,(0,-11,4.5))])
kanim(CS["title"],"location",[(0,(-2.5,-7.8,2.8)),(S_("r2"),(-1.8,-6.5,2.3))])
shots=[(0,"title"),(S_("r2")+0.2,"lobbyIn"),(W("r2","guardi")-0.1,"insert"),(W("r2","tutto")-0.1,"lobbyIn"),(S_("r3")-0.1,"insert"),(t0+0.6,"lowUp"),
 (S_("r4")-0.2,"inCorner"),(tv-0.1,"top"),(S_("r5")-0.2,"lowUp"),(W("r5","numeri")-0.1,"disp"),(S_("r6")-0.2,"disp"),(W("r6","che")-0.1,"front"),
 (S_("r7")-0.2,"front"),(S_("r8")-0.1,"marcoCU"),(S_("r9")-0.2,"strangerCU"),(S_("r10")-0.2,"front"),(S_("r11")-0.1,"marcoCU"),
 (S_("r12")-0.2,"top"),(tl-0.1,"strangerCU"),(S_("r13")-0.2,"disp"),(W("r13","siete")-0.1,"front"),(S_("r14")-0.1,"top"),(S_("r14")+2.4,"disp"),
 (tROOF-0.6,"front"),(tw+0.3,"roofWide"),(tc-0.2,"cry"),(S_("r16")-0.2,"charger"),(S_("r17")-0.1,"cry"),(tON-0.1,"insert"),(tOFF+0.1,"end")]
cut(shots,CS)
finish()
