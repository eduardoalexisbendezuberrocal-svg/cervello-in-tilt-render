import os; D=os.path.dirname(os.path.abspath(__file__)); HUMAN_PY=D+"/human.py"; TIMING=D+"/timing.json"
exec(open(D+"/lib.py").read())
NK=[(0,0),(S_("r13")-0.35,0),(S_("r13")-0.3,1)]
sky(NK)
# ===== A: supermarket at origin =====
wallA=mat("superwall",(0.93,0.93,0.9),0.8); floorA=tiles("superfloor",(0.9,0.9,0.88),(0.78,0.8,0.8),1.0,0.25)
room(0,0,20,14,4.2,wallA,floorA)
lampA=mat("panel",(1,1,1),0.3,emit=(1,0.98,0.94),es=6)
for x in range(-8,9,4):
    for y in (-4.5,0,4.5): box((x,y,4.12),(2.4,0.5,0.04),lampA)
for x,y in ((-5,0),(5,0),(0,-4),(0,4)):
    bpy.ops.object.light_add(type="AREA",location=(x,y,4.0)); L=bpy.context.object; L.data.size=5; L.data.energy=700; L.data.color=(1,0.97,0.92)
shelf=mat("shelfm",(0.85,0.85,0.88),0.4,0.5)
gcols=[(0.85,0.15,0.15),(0.1,0.45,0.3),(0.15,0.35,0.7),(0.95,0.65,0.1),(0.6,0.2,0.5),(0.1,0.55,0.6),(0.95,0.9,0.8)]
for y in (-2.2,-4.8):
    for x0 in (-7,1):
        box((x0+2.5,y,1.0),(5.0,0.8,2.0),shelf)
        for lv in (0.45,0.95,1.45,1.95):
            for k in range(18):
                for s in (-1,1):
                    c=gcols[(k*3+int(lv*4)+s)%7]; box((x0+0.15+k*0.27,y+s*0.36,lv+0.12),(0.22,0.12,0.24),mat(f"g{(k*3+int(lv*4)+s)%7}",c,0.5))
wood=mat("crate",(0.55,0.38,0.2),0.8); tom=mat("tomato",(0.8,0.08,0.05),0.35); leafm=mat("leafg",(0.2,0.5,0.15),0.7)
for i,(x,c) in enumerate([(-1.2,tom),(0,tom),(1.2,mat("lemon",(0.95,0.85,0.1),0.4))]):
    box((x,2.2,0.45),(1.1,0.8,0.9),wood); box((x,2.2,0.92),(1.0,0.7,0.06),wood)
    for a in range(5):
        for b in range(4): sph((x-0.4+a*0.2,1.95+b*0.17,1.02),(0.085,0.085,0.075),c,10)
box((0,2.7,1.6),(3.6,0.05,0.4),mat("signboard",(0.15,0.45,0.2),0.6)); text("FRUTTA E VERDURA",(0,2.66,1.6),0.17,mat("white",(1,1,1),0.4,emit=(1,1,1),es=0.5))
cartm=mat("cart",(0.7,0.7,0.72),0.3,0.9)
box((-2.5,0.6,0.55),(0.9,0.55,0.5),cartm,rot=(0,0,R(20)))
# ===== B: parking at x=40 =====
PX=40
asph=mat("asph",(0.18,0.18,0.19),0.85); box((PX,0,-0.02),(40,40,0.04),asph)
pl=mat("pline",(0.95,0.95,0.95),0.6)
for k in range(-4,5): box((PX+k*2.8,-4.0,0.005),(0.12,4.5,0.01),pl)
for k,(c) in enumerate([(0.75,0.1,0.1),(0.15,0.3,0.6),(0.9,0.9,0.92),(0.2,0.2,0.22),(0.3,0.55,0.35)]):
    car((PX-8.4+k*2.8+ (0 if k!=2 else 0),-4.0,0),R(90),c,f"car{k}")
box((PX,12,3),(30,2,6),mat("superfac",(0.92,0.9,0.85),0.8))
box((PX,10.95,4.8),(9,0.1,1.2),mat("supsign",(0.85,0.12,0.12),0.5,emit=(1,0.2,0.2),es=0.5))
text("SUPERMERCATO",(PX,10.88,4.8),0.75,mat("white",(1,1,1)))
box((PX,10.95,1.4),(5,0.1,2.8),mat("shopglass2",(0.1,0.12,0.15),0.05,0.3))
treeL=mat("leaf",(0.2,0.45,0.18),0.8); trunk=mat("trunk",(0.3,0.2,0.12),0.8)
for x in (PX-12,PX-6,PX+6,PX+12): cyl((x,6,1.2),0.1,2.4,trunk,10); sph((x,6,2.8),(1.2,1.2,1.4),treeL,12)
# ===== C: dining room at x=-40 (night) =====
CX=-40
wallC=mat("homewall",(0.95,0.85,0.68),0.85); floorC=tiles("parquet",(0.55,0.36,0.2),(0.5,0.32,0.18),3.0,0.5)
room(CX,0,8,6,2.9,wallC,floorC,skip=("ceil",))
box((CX,0,2.95),(8,6,0.1),mat("ceilC",(0.97,0.95,0.9),0.9))
box((CX+1.5,2.94,1.6),(1.6,0.05,1.2),mat("nightwin",(0.05,0.08,0.2),0.1,emit=(0.08,0.12,0.3),es=0.8))
table_m=mat("tablewood",(0.45,0.28,0.15),0.5); cloth=mat("cloth",(0.95,0.95,0.92),0.8)
box((CX,0,0.74),(2.6,1.3,0.05),cloth)
for dx in (-1.2,1.2):
    for dy in (-0.55,0.55): box((CX+dx,dy,0.36),(0.06,0.06,0.72),table_m)
plate=mat("plate",(0.97,0.97,0.97),0.3); food=mat("food",(0.85,0.55,0.2),0.6)
seats=[("M",(CX-0.1,-0.95),180),("U",(CX+1.65,0.0),-90),("W",(CX-0.7,0.95),0),("k1",(CX+0.5,0.95),0),("k2",(CX-1.65,0.0),90),("k3",(CX+0.7,-0.95),180)]
chm=mat("chairwood",(0.4,0.25,0.12),0.6)
for nm,(x,y),rz in seats:
    chair((x+(0.12 if rz==-90 else -0.12 if rz==90 else 0),y+(-0.12 if rz==180 else 0.12 if rz==0 else 0),0),R(rz+90),chm)
    px=x+(0.45 if rz==90 else -0.45 if rz==-90 else 0)*0.0
    cyl(((x+CX)/2*0+x+(0.45 if rz==90 else -0.45 if rz==-90 else 0),y+(0.42 if rz==180 else -0.42 if rz==0 else 0),0.78),0.14,0.02,plate,20)
cake=cyl((CX,0,0.86),0.2,0.18,mat("cake",(0.6,0.35,0.2),0.6),20); cyl((CX,0,0.96),0.2,0.03,mat("cream",(0.98,0.95,0.9),0.6),20)

fridge=box((CX-3.6,2.3,0.95),(0.7,0.7,1.9),mat("fridge",(0.95,0.95,0.96),0.25,0.3))
# photo on fridge: beach picture with two figures (facing +x)
ph=box((CX-3.24,2.3,1.35),(0.01,0.3,0.22),mat("photoframe",(1,1,1),0.6))
box((CX-3.23,2.3,1.39),(0.01,0.27,0.09),mat("phsky",(0.35,0.65,0.95),0.6))
box((CX-3.23,2.3,1.3),(0.01,0.27,0.08),mat("phsand",(0.95,0.85,0.6),0.6))
for dy,c in ((-0.05,(0.15,0.1,0.08)),(0.05,(0.25,0.15,0.12))):
    box((CX-3.225,2.3+dy,1.33),(0.01,0.035,0.1),mat(f"phfig{dy}",c,0.6)); sph((CX-3.225,2.3+dy,1.395),(0.008,0.018,0.018),MATS[f"phfig{dy}"])
bpy.ops.object.light_add(type="POINT",location=(CX,0,2.2)); L=bpy.context.object; L.data.energy=500; L.data.color=(1,0.8,0.55); L.data.shadow_soft_size=0.4
bpy.ops.object.light_add(type="AREA",location=(CX,0,2.85)); L=bpy.context.object; L.data.size=4; L.data.energy=300; L.data.color=(1,0.9,0.75)
sph((CX,0,2.35),(0.3,0.3,0.2),mat("lampshade",(1,0.9,0.7),0.5,emit=(1,0.8,0.5),es=4))
# ===== characters =====
M=human("marco","Marco"); U=human("sportivo","Uomo"); G=human("giulia","Giulia"); WF=human("elegantea","Moglie")
K1=human("bambino","Figlio1"); K2=human("bambina","Figlia2"); K3=human("bambino2","Figlio3")
ALLR=(M,U,G,WF,K1,K2,K3); init_pose(ALLR)
DOG,DH=dog((CX-1.2,-1.6,0),R(30))
SZ=-0.42
def seat(rig,t,nm):
    for n_,(x,y),rz in seats:
        if n_==nm:
            sit(rig,t); KO(rig,t,x=x,y=y,z=SZ,rz=rz)
            sg=1
            K_(rig,"upperarm01.R",t,x=35,z=25); K_(rig,"lowerarm01.R",t,x=-45); K_(rig,"upperarm01.L",t,x=-35,z=-25); K_(rig,"lowerarm01.L",t,x=45)
            return (x,y,SZ,rz)
# --- supermarket ---
MY=1.25
KO(M,0,x=0,y=MY,z=0.02,rz=180)
K_(M,"head",0,x=20); K_(M,"upperarm01.R",0.8,x=0,z=38); K_(M,"upperarm01.R",S_("r2")+0.8,x=55,z=20); K_(M,"lowerarm01.R",S_("r2")+0.8,x=-20)
for j in range(4): K_(M,"lowerarm01.R",S_("r2")+1.2+j*0.5,x=(-35 if j%2 else -10))
K_(M,"head",S_("r2")+1.2,x=25,y=-10)
th=S_("r3")
walk_to(U,th-2.2,th+0.1,(-3.5,-1.5,0.02),(0,MY-0.35,0.02),150,0.45,25)
KO(U,th+0.1,rz=180)
for a,sg in (("R",1),("L",-1)):
    K_(U,f"upperarm01.{a}",th,x=0,z=sg*38); K_(U,f"upperarm01.{a}",th+0.35,x=sg*65,z=sg*-5); K_(U,f"lowerarm01.{a}",th+0.35,x=sg*-75)
K_(M,"upperarm01.R",th+0.2,x=55,z=20); push(M,th+0.45,on=False); K_(M,"head",th+0.35,x=-5,y=0)
KO(M,th+0.35,y=MY); KO(M,th+0.5,y=MY+0.08); KO(M,th+0.9,y=MY)
K_(U,"spine03",th+0.35,x=10)
t4=S_("r4")-0.6
for a,sg in (("R",1),("L",-1)): K_(U,f"upperarm01.{a}",t4,x=0,z=sg*38); K_(U,f"lowerarm01.{a}",t4,x=sg*8)
K_(U,"spine03",t4,x=0)
KO(U,t4-0.3,y=MY-0.35); KO(U,t4,y=MY-1.0)
KO(M,t4-0.3,rz=180); KO(M,t4+0.15,rz=0)
lips(U,"r4")
K_(U,"upperarm01.R",S_("r4"),x=0,z=38); K_(U,"upperarm01.R",S_("r4")+0.3,x=0,z=-120); K_(U,"upperarm01.L",S_("r4")+0.3,x=0,z=120)   # arms open
K_(U,"upperarm01.R",E_("r4")+0.3,x=0,z=38); K_(U,"upperarm01.L",E_("r4")+0.3,x=0,z=-38)
K_(M,"head",S_("r5"),x=0,y=0); K_(M,"head",W("r5","nome"),x=-5,y=0)   # blank stare
tc=W("r6","capo")
for a,sg in (("R",1),("L",-1)): K_(M,f"upperarm01.{a}",tc-0.25,x=0,z=sg*38); K_(M,f"upperarm01.{a}",tc,x=0,z=sg*-35); K_(M,f"lowerarm01.{a}",tc,x=sg*-20)
for a,sg in (("R",1),("L",-1)): K_(M,f"upperarm01.{a}",E_("r6")+0.3,x=0,z=sg*-35); K_(M,f"upperarm01.{a}",E_("r6")+0.7,x=0,z=sg*38); K_(M,f"lowerarm01.{a}",E_("r6")+0.7,x=sg*8)
tr=S_("r7")
K_(U,"upperarm01.L",tr,x=0,z=-38); K_(U,"upperarm01.L",tr+0.4,x=-80,z=-10); K_(U,"lowerarm01.L",tr+0.4,x=10)
for j in range(6): K_(U,"spine03",tr+j*0.28,x=(12 if j%2 else -4)); K_(U,"head",tr+j*0.28,x=(-15 if j%2 else 5))
K_(U,"upperarm01.L",E_("r7")+0.3,x=-80,z=-10); K_(U,"upperarm01.L",E_("r7")+0.7,x=0,z=-38); K_(U,"spine03",E_("r7")+0.7,x=0); K_(U,"head",E_("r7")+0.7,x=0)
# r8-r9 phone in Uomo's hand
t8=W("r8","fagli")
K_(M,"upperarm01.R",t8,x=0,z=38); K_(M,"upperarm01.R",t8+0.5,x=60,z=10); K_(M,"lowerarm01.R",t8+0.5,x=-30)
K_(M,"upperarm01.R",t8+1.3,x=60,z=10); push(M,t8+1.7,on=False)
K_(U,"upperarm01.R",t8+0.6,x=0,z=38); K_(U,"upperarm01.R",t8+1.1,x=50,z=25); K_(U,"lowerarm01.R",t8+1.1,x=-85); K_(U,"head",t8+1.1,x=25)
for j in range(8): K_(U,"lowerarm01.R",t8+1.3+j*0.25,x=(-85 if j%2 else -78))
K_(U,"upperarm01.R",E_("r9")+0.3,x=50,z=25); push(U,E_("r9")+0.7,on=False); K_(U,"head",E_("r9")+0.7,x=0)
phone=box((0,0,0),(0.08,0.012,0.16),mat("phone",(0.03,0.03,0.035),0.3,0.5))
scr=box((0,-0.008,0),(0.07,0.004,0.14),mat("screen",(0.2,0.3,0.4),0.2,emit=(0.6,0.75,1),es=1.5)); scr.parent=phone
wp=wrist_pos(U,"wrist.R",t8+1.3)
hold(phone,U,"wrist.R",t8+1.3,(wp.x+0.03,wp.y+0.05,wp.z+0.03),(R(60),0,0))
show_between(phone,t8+1.0,E_("r9")+0.5)
# insert prop: big phone screen "Io :)" far away
IP=(0,-40,1.0)
box(IP,(0.75,0.06,1.5),mat("phone",(0.03,0.03,0.035)))
box((IP[0],IP[1]-0.035,IP[2]),(0.68,0.02,1.38),mat("screenw",(0.95,0.97,1),0.3,emit=(0.95,0.97,1),es=1.0))
text("Contatto",(IP[0],IP[1]-0.05,IP[2]+0.5),0.09,mat("dark",(0.1,0.1,0.12),0.5),extrude=0.002)
text("Io :)",(IP[0],IP[1]-0.05,IP[2]+0.15),0.2,MATS["dark"],extrude=0.002)
text("+39 347 ...",(IP[0],IP[1]-0.05,IP[2]-0.15),0.08,MATS["dark"],extrude=0.002)
bpy.ops.object.light_add(type="AREA",location=(IP[0],IP[1]-1.5,IP[2]+0.5)); L=bpy.context.object; L.data.energy=60; L.rotation_euler=(R(90),0,0)
# --- parking (r10-r12) ---
tP=S_("r10")-0.3
JUMP(M,tP,(0,MY,0.02,0),(PX-3.0,1.5,0.0,90)); JUMP(U,tP,(0,MY-1.0,0.02,180),(PX-3.6,0.9,0.0,90))
rest(M,tP); rest(U,tP); K_(M,"head",tP,x=0,y=0)
walk_to(M,tP,tP+3.0,(PX-3.0,1.5,0),(PX-0.7,2.0,0),90,0.5,25)
walk_to(U,tP,tP+3.0,(PX-3.6,0.9,0),(PX-1.0,0.9,0),90,0.5,25)
KO(G,0,x=-80,y=0,z=0,rz=0)
JUMP(G,tP,(-80,0,0,0),(PX+3.2,2.2,0,-90+20))
walk_to(G,tP+0.5,S_("r11")-0.1,(PX+3.2,2.2,0),(PX+0.1,0.9,0),-70,0.45,22)
KO(G,S_("r11")-0.1,rz=-70,x=PX+0.1,y=0.9); KO(G,S_("r11")+0.2,rz=-90)
KO(U,S_("r11")-0.4,rz=90); KO(U,S_("r11")-0.1,rz=90)
ts=W("r11","stringe")
K_(U,"upperarm01.R",ts-0.2,x=0,z=38); K_(U,"upperarm01.R",ts+0.2,x=60,z=15); K_(U,"lowerarm01.R",ts+0.2,x=-10)
K_(G,"upperarm01.R",ts-0.2,x=0,z=38); K_(G,"upperarm01.R",ts+0.2,x=60,z=15); K_(G,"lowerarm01.R",ts+0.2,x=-10)
for j in range(4): K_(U,"lowerarm01.R",ts+0.35+j*0.2,x=(-25 if j%2 else 0)); K_(G,"lowerarm01.R",ts+0.35+j*0.2,x=(-25 if j%2 else 0))
push(U,E_("r11")+0.2,on=False); push(G,E_("r11")+0.2,on=False)
K_(M,"head",S_("r11"),y=0); K_(M,"head",S_("r11")+0.4,y=-30)
# r12: arm around Marco, points at car
t12=S_("r12")
KO(U,t12,x=PX-1.0,y=0.9,rz=110); KO(U,t12+0.5,x=PX-0.6,y=1.05,rz=90)
K_(U,"upperarm01.L",t12+0.5,x=0,z=-38); K_(U,"upperarm01.L",t12+0.9,x=-20,z=-130); K_(U,"lowerarm01.L",t12+0.9,x=60)
tcar=W("r12","invita")
KO(U,tcar,rz=90); KO(U,tcar+0.3,rz=40)
K_(U,"upperarm01.R",tcar,x=0,z=38); K_(U,"upperarm01.R",tcar+0.3,x=85,z=0); K_(U,"lowerarm01.R",tcar+0.3,x=0)
K_(M,"head",tcar,y=-30); K_(M,"head",tcar+0.4,y=30,x=5)
# --- dining (r13-r18) ---
tN=S_("r13")-0.3
pM=seat(M,tN,"M"); pU=seat(U,tN,"U"); seat(WF,tN,"W"); seat(K1,tN,"k1"); seat(K2,tN,"k2"); seat(K3,tN,"k3")
for rig,old in ((M,(PX-0.4,1.5,0,90)),(U,(PX-0.6,1.05,0,40))):
    pass
JUMP(M,tN,(PX-0.7,2.0,0,90),pM); JUMP(U,tN,(PX-0.6,1.05,0,40),pU)
KO(G,tN-0.1,x=PX+0.1); KO(G,tN,x=-120)
for rig in (WF,K1,K2,K3): KO(rig,0,x=-130,y=0,z=0); JUMP(rig,tN,(-130,0,0,0),(rig.location.x,rig.location.y,SZ,math.degrees(rig.rotation_euler[2])))
K_(M,"head",tN,x=0,y=0)
tall=W("r13","tutti")
for rig,d in ((WF,1),(K1,1),(K2,1),(K3,1)):
    wave(rig,"R",tall,tall+1.3,0.3); K_(rig,"upperarm01.R",tall+1.6,x=35,z=25)
K_(M,"head",W("r13","tu"),x=0,y=0); K_(M,"head",W("r13","tu")+0.4,x=-10,y=0)
# r14 toast to everyone incl. the dog
t14=S_("r14")
K_(M,"upperarm01.R",t14,x=35,z=25); K_(M,"upperarm01.R",t14+0.3,x=60,z=-20); K_(M,"lowerarm01.R",t14+0.3,x=-60)
for j,yy in enumerate((40,-40,0)): K_(M,"head",t14+0.3+j*0.45,y=yy)
tdg=W("r14","anche")
K_(M,"head",tdg,y=-60,x=30); K_(M,"spine03",tdg,x=20)
DH.rotation_euler=(0,0,0); DH.keyframe_insert("rotation_euler",frame=F(tdg)); DH.rotation_euler=(R(25),R(-15),0); DH.keyframe_insert("rotation_euler",frame=F(tdg+0.4))
K_(M,"spine03",E_("r14")+0.4,x=0); K_(M,"head",E_("r14")+0.4,y=0,x=0); K_(M,"upperarm01.R",E_("r14")+0.4,x=35,z=25); K_(M,"lowerarm01.R",E_("r14")+0.4,x=-45)
glass_=cyl((0,0,0),0.035,0.12,glassm("wine",(0.6,0.1,0.15),0.5),12)
wp=wrist_pos(M,"wrist.R",t14+0.6); hold(glass_,M,"wrist.R",t14+0.6,(wp.x,wp.y,wp.z+0.06)); show_between(glass_,t14+0.35,E_("r14")+0.3)
K_(M,"head",S_("r15"),y=0,x=0); K_(M,"head",S_("r15")+0.5,y=55,x=0)   # looks at fridge
# r16-r17: Uomo stands, leans to Marco's ear
t16=W("r16","lui")
rest(U,t16); KO(U,t16,x=pU[0],y=pU[1],z=SZ,rz=-90); KO(U,t16+0.3,z=0.0)
walk_to(U,t16+0.3,S_("r17")-0.2,(pU[0],0.0,0.0),(pM[0]+0.5,pM[1]-0.15,0.0),-120,0.45,20)
KO(U,S_("r17")-0.2,rz=-120); KO(U,S_("r17")+0.1,rz=-200)
K_(U,"spine03",S_("r17")-0.1,x=0); K_(U,"spine03",S_("r17")+0.3,x=35); K_(U,"head",S_("r17")+0.3,x=-15,y=0)
lips(U,"r17",8)
K_(M,"head",S_("r17"),y=0); K_(M,"head",E_("r17")+0.3,y=-35)
K_(U,"spine03",E_("r17")+0.6,x=35); K_(U,"spine03",E_("r17")+1.0,x=0)
# r18 both laugh & toast
t18=S_("r18")
for j in range(8): K_(M,"spine03",t18+j*0.3,x=(10 if j%2 else -2)); K_(U,"spine03",t18+j*0.3,x=(-6 if j%2 else 6))
K_(U,"upperarm01.L",t18,x=0,z=-38); K_(U,"upperarm01.L",t18+0.5,x=-20,z=-130); K_(U,"lowerarm01.L",t18+0.5,x=60)
K_(M,"upperarm01.R",W("r18","capo"),x=35,z=25); K_(M,"upperarm01.R",W("r18","capo")+0.3,x=0,z=-150)
K_(U,"upperarm01.R",W("r18","capo"),x=0,z=38); K_(U,"upperarm01.R",W("r18","capo")+0.3,x=0,z=-150)
linear(ALLR)
# ===== cameras =====
CS={}
CS["title"]=cam("title",(-6,-6,3.9),(0,1.5,0.6),20)
CS["tomato"]=cam("tomato",(0.2,2.0,1.08),(0,MY,1.7),18)
CS["hug"]=cam("hug",(2.8,-0.3,1.5),(0,MY-0.2,1.3),30)
CS["uomoCU"]=cam("uomoCU",(-0.35,MY-0.15,1.8),(0,MY-1.0,1.75),40)
CS["marcoCU"]=cam("marcoCU",(0.3,MY-0.9,1.84),(0,MY,1.8),45)
CS["two"]=cam("two",(2.4,0.6,1.5),(0,0.75,1.4),28)
CS["phone"]=cam("phone",(0.95,0.45,1.45),(0.0,0.5,1.3),32)
CS["insert"]=cam("insert",(IP[0],IP[1]-2.4,IP[2]),IP,40)
CS["parkLow"]=cam("parkLow",(PX-1.3,-1.5,0.35),(PX-1.2,1.4,2.0),18)
CS["shake"]=cam("shake",(PX-0.5,-1.7,1.5),(PX-0.45,1.0,1.4),26)
CS["park"]=cam("park",(PX+5,-6,3.5),(PX-0.5,1,1.0),24)
CS["table"]=cam("table",(CX+0.01,0.0,2.75),(CX,0,0.6),18)
CS["dining"]=cam("dining",(CX-3.3,-2.6,1.9),(CX+0.2,0.1,0.8),20)
CS["toast"]=cam("toast",(CX+1.0,0.9,1.4),(CX-0.1,-0.95,1.05),30)
CS["dogCU"]=cam("dogCU",(CX+0.3,-2.3,0.75),(CX-1.1,-1.5,0.5),28)
CS["fridge"]=cam("fridge",(CX-2.5,2.3,1.38),(CX-3.24,2.3,1.35),45)
CS["whisper"]=cam("whisper",(CX+0.9,-2.2,1.35),(CX+0.1,-1.0,1.15),32)
CS["end"]=cam("end",(CX-1.4,-2.4,1.7),(CX+0.3,-0.9,1.1),24)
kanim(CS["marcoCU"],"location",[(S_("r5"),(0.3,MY-1.0,1.84)),(E_("r5"),(0.12,MY-0.55,1.83))])
kanim(CS["fridge"],"location",[(S_("r15"),(CX-2.5,2.3,1.38)),(E_("r15"),(CX-2.95,2.3,1.37))])
kanim(CS["end"],"location",[(S_("r18"),(CX-1.4,-2.4,1.7)),(E_("r18")+2.5,(CX-2.4,-2.8,2.6))])
kanim(CS["title"],"location",[(0,(-6,-6,3.9)),(S_("r2"),(-3,-3,3.2))])
shots=[(0,"title"),(S_("r2")-0.2,"tomato"),(th-1.6,"hug"),(t4+0.1,"uomoCU"),(S_("r5")-0.1,"marcoCU"),
 (S_("r6")-0.2,"two"),(tc-0.1,"uomoCU"),(S_("r7")-0.1,"two"),(S_("r8")-0.2,"two"),(S_("r9")+0.2,"insert"),
 (tP,"parkLow"),(S_("r11")-0.2,"shake"),(S_("r12")-0.2,"park"),(tcar-0.1,"parkLow"),
 (tN,"table"),(W("r13","tutti")-0.2,"dining"),(S_("r14")-0.2,"toast"),(tdg-0.1,"dogCU"),(S_("r15")-0.2,"fridge"),
 (S_("r16")-0.2,"dining"),(S_("r17")-0.2,"whisper"),(S_("r18")-0.2,"end")]
cut(shots,CS)
finish()
