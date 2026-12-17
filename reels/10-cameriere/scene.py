import os; D=os.path.dirname(os.path.abspath(__file__)); HUMAN_PY=D+"/human.py"; TIMING=D+"/timing.json"
exec(open(D+"/lib.py").read())
NK=[(0,1.0)]
sky(NK)
street({0:dict(name="TRATTORIA",interior=True)},90,NK)
# terrace: table with checker cloth, candle, 4 chairs
TX,TY=0.0,5.2
chk=tiles("checker",(0.85,0.1,0.1),(0.97,0.95,0.92),8,0.7)
box((TX,TY,0.92),(1.0,1.0,0.04),chk); cyl((TX,TY,0.46),0.05,0.9,mat("tleg",(0.15,0.15,0.15),0.4,0.6),10)
cyl((TX,TY,0.2+0.0),0.3,0.04,MATS["tleg"],16)
cand=cyl((TX+0.15,TY+0.25,1.02),0.025,0.16,mat("candle",(0.97,0.95,0.85),0.6),10); sph((TX+0.15,TY+0.25,1.13),(0.015,0.015,0.03),mat("flame",(1,0.7,0.3),0.3,emit=(1,0.6,0.2),es=20),8)
bpy.ops.object.light_add(type="POINT",location=(TX+0.15,TY+0.25,1.2)); cl=bpy.context.object; cl.data.energy=40; cl.data.color=(1,0.65,0.3); cl.data.shadow_soft_size=0.05
bpy.ops.object.light_add(type="AREA",location=(TX,TY,3.0)); L=bpy.context.object; L.data.size=2.5; L.data.energy=180; L.data.color=(1,0.8,0.55)
chm=mat("chairw",(0.25,0.15,0.08),0.6)
SEAT={"M":((TX-0.62,TY),90),"G":((TX+0.62,TY),-90),"W":((TX,TY-0.62),180),"C":((TX,TY+0.62),0)}
for k,((x,y),rz) in SEAT.items():
    dx=-0.12*math.cos(R(rz-90)); dy=-0.12*math.sin(R(rz-90))
    chair((x+dx,y+dy,0.15),R(rz+90),chm)
plate=mat("plate",(0.97,0.97,0.97),0.3); pasta=mat("pasta",(0.95,0.85,0.5),0.6)
plates=[]
for nm,(px,py) in (("M",(TX-0.28,TY)),("G",(TX+0.28,TY))):
    p=cyl((px,py,0.955),0.13,0.015,plate,20); q=sph((px,py,0.975),(0.08,0.08,0.035),pasta,12); plates.append((p,q))
tira=box((TX,TY-0.05,0.98),(0.16,0.12,0.07),mat("tiramisu",(0.55,0.38,0.25),0.7)); box((0,0,0.04),(1,1,0.15),mat("cocoa",(0.3,0.18,0.1),0.9)).parent=tira
# fountain in the street (r14)
FX_,FY_=14.0,0.0
stone=mat("stone",(0.75,0.72,0.66),0.6); water=mat("water",(0.2,0.45,0.7),0.05,0,emit=(0.3,0.6,1),es=0.8)
cyl((FX_,FY_,0.3),1.8,0.6,stone,32); cyl((FX_,FY_,0.58),1.6,0.05,water,32); cyl((FX_,FY_,1.1),0.2,1.2,stone,16); sph((FX_,FY_,1.85),(0.5,0.5,0.6),water,16)
bpy.ops.object.light_add(type="POINT",location=(FX_,FY_,1.0)); fl=bpy.context.object; fl.data.energy=300; fl.data.color=(0.4,0.7,1)
# ===== characters =====
M=human("marco","Marco"); G=human("giulia","Giulia"); WT=human("elegante","Cameriere"); CF=human("signore","Chef")
init_pose((M,G,WT,CF))
SZ=-0.42+0.15
def seat_at(rig,t,k):
    (x,y),rz=SEAT[k]; sit(rig,t); KO(rig,t,x=x,y=y,z=SZ,rz=rz)
    K_(rig,"upperarm01.R",t,x=35,z=25); K_(rig,"lowerarm01.R",t,x=-45); K_(rig,"upperarm01.L",t,x=-35,z=-25); K_(rig,"lowerarm01.L",t,x=45)
    return (x,y,SZ,rz)
seat_at(M,0,"M"); seat_at(G,0,"G")
# chef hat
hat=cyl((0,0,0),0.12,0.22,mat("chefhat",(0.98,0.98,0.98),0.7),16); hp=sph((0,0,0.13),(0.16,0.16,0.08),MATS["chefhat"],12); hp.parent=hat
# waiter brings the pasta (r2)
ta=W("r2","arriva")
KO(WT,0,x=-60,y=6,z=0.15,rz=180)
JUMP(WT,ta-2.0,(-60,6,0.15,180),(-0.3,7.4,0.15,0))
walk_to(WT,ta-2.0,ta+0.6,(-0.3,7.4,0.15),(TX-0.1,TY-0.75+0.0+1.4,0.15),0,0.45,22)
KO(WT,ta+0.6,x=TX-0.1,y=TY+0.65); 
K_(WT,"upperarm01.R",ta-2.0,x=60,z=20); K_(WT,"lowerarm01.R",ta-2.0,x=-30); K_(WT,"upperarm01.L",ta-2.0,x=-60,z=-20); K_(WT,"lowerarm01.L",ta-2.0,x=30)
K_(WT,"upperarm01.R",ta+0.9,x=60,z=20); push(WT,ta+1.4,on=False); push(WT,ta+1.4,"L",on=False); K_(WT,"lowerarm01.L",ta+1.4,x=-8)
for p,q in plates: show_between(p,ta+1.0,S_("r11")); show_between(q,ta+1.0,S_("r11"))
# waiter stands at north side during r3-r5, then goes to south and sits (r7)
lips(WT,"r3")
K_(WT,"head",S_("r3"),x=10); K_(WT,"spine03",S_("r3"),x=8)
t4=W("r4","grazie")
K_(M,"head",t4,y=0); K_(M,"head",t4+0.3,y=30,x=-10)
K_(M,"upperarm01.R",t4,x=35,z=25); K_(M,"upperarm01.R",t4+0.3,x=60,z=-10); K_(M,"lowerarm01.R",t4+0.3,x=-20)
K_(M,"upperarm01.R",E_("r4")+0.5,x=60,z=-10); K_(M,"upperarm01.R",E_("r4")+0.9,x=35,z=25); K_(M,"lowerarm01.R",E_("r4")+0.9,x=-45)
K_(WT,"spine03",S_("r5"),x=8); K_(WT,"spine03",S_("r5")+0.3,x=0); K_(WT,"head",S_("r5")+0.3,x=15,y=0)
K_(G,"upperarm01.L",S_("r5")+0.6,x=-35,z=-25); K_(G,"upperarm01.L",S_("r5")+1.0,x=-60,z=-20); K_(G,"lowerarm01.L",S_("r5")+1.0,x=-110)
K_(G,"upperarm01.L",E_("r5")+0.3,x=-60,z=-20); K_(G,"upperarm01.L",E_("r5")+0.7,x=-35,z=-25); K_(G,"lowerarm01.L",E_("r5")+0.7,x=45)
# r6 offer fork
t6=W("r6","offrigli")
K_(M,"upperarm01.R",t6-0.2,x=35,z=25); K_(M,"upperarm01.R",t6+0.3,x=55,z=-30); K_(M,"lowerarm01.R",t6+0.3,x=-10)
fork=box((0,0,0),(0.02,0.02,0.2),mat("fork",(0.85,0.85,0.88),0.2,1.0))
wp=wrist_pos(M,"wrist.R",t6+0.5); hold(fork,M,"wrist.R",t6+0.5,(wp.x+0.05,wp.y+0.05,wp.z+0.03),(R(30),0,0))
show_between(fork,t6+0.2,S_("r7")+0.6)
K_(M,"upperarm01.R",S_("r7")+0.5,x=55,z=-30); K_(M,"upperarm01.R",S_("r7")+0.9,x=35,z=25); K_(M,"lowerarm01.R",S_("r7")+0.9,x=-45)
# r7 waiter walks around and sits south, eats
t7=W("r7","accetta")
KO(WT,t7-0.3,x=TX-0.1,y=TY+0.65,z=0.15,rz=0)
walk_to(WT,t7,t7+0.8,(TX-0.1,TY+0.65,0.15),(TX-1.35,TY+0.3,0.15),-75,0.4,20)
walk_to(WT,t7+0.8,t7+1.8,(TX-1.35,TY+0.3,0.15),(TX-0.35,TY-0.95,0.15),40,0.4,20)
KO(WT,t7+1.95,rz=180)
tws=t7+2.1
seat_at(WT,tws,"W")
K_(WT,"head",tws,x=0)
te=W("r7","assaggia")
te=max(te,tws+0.2)
for j in range(4):
    K_(WT,"upperarm01.R",te+j*0.55,x=55,z=10); K_(WT,"lowerarm01.R",te+j*0.55,x=-110)
    K_(WT,"upperarm01.R",te+j*0.55+0.27,x=40,z=20); K_(WT,"lowerarm01.R",te+j*0.55+0.27,x=-55)
K_(WT,"upperarm01.R",te+2.5,x=35,z=25); K_(WT,"lowerarm01.R",te+2.5,x=-45)
# r8-r9 conversation: Giulia laughs, Marco crosses arms
for j in range(6): K_(WT,"upperarm01.L",S_("r8")+0.8+j*0.5,x=(-55 if j%2 else -30),z=-20)
tg=W("r9","giulia")
for j in range(8): K_(G,"spine03",tg+j*0.25,x=(14 if j%2 else -2)); K_(G,"head",tg+j*0.25,x=(-18 if j%2 else 4),y=-15)
tn=W("r9","tu")
for a,sg in (("R",1),("L",-1)): K_(M,f"upperarm01.{a}",tn,x=sg*35,z=sg*25); K_(M,f"upperarm01.{a}",tn+0.3,x=sg*50,z=sg*5); K_(M,f"lowerarm01.{a}",tn+0.3,x=sg*-100)
K_(M,"head",tn+0.3,x=10,y=0)
for a,sg in (("R",1),("L",-1)): K_(M,f"upperarm01.{a}",S_("r10"),x=sg*50,z=sg*5); K_(M,f"lowerarm01.{a}",S_("r10"),x=sg*-100)
# r10 order dessert: raise hand
to=W("r10","ordina")
K_(M,"upperarm01.R",to-0.2,x=35,z=25); K_(M,"upperarm01.R",to+0.2,x=0,z=-150); K_(M,"lowerarm01.R",to+0.2,x=-10)
K_(M,"upperarm01.L",to,x=-35,z=-25); K_(M,"lowerarm01.L",to,x=45)
K_(M,"upperarm01.R",E_("r10")+0.2,x=0,z=-150); K_(M,"upperarm01.R",E_("r10")+0.6,x=35,z=25); K_(M,"lowerarm01.R",E_("r10")+0.6,x=-45); K_(M,"head",E_("r10")+0.6,x=0)
# r11 tiramisu appears, waiter already has the spoon
show_between(tira,S_("r11"),E_("r14")-1)
spoon=box((0,0,0),(0.02,0.02,0.16),MATS["fork"])
tsp=W("r11","cucchiaio")
K_(WT,"upperarm01.R",tsp-0.2,x=35,z=25); K_(WT,"upperarm01.R",tsp+0.2,x=40,z=-20); K_(WT,"lowerarm01.R",tsp+0.2,x=-80)
wp=wrist_pos(WT,"wrist.R",tsp+0.4); hold(spoon,WT,"wrist.R",tsp+0.4,(wp.x,wp.y,wp.z+0.1))
show_between(spoon,tsp,E_("r13")+0.5)
K_(M,"head",tsp,y=0); K_(M,"head",tsp+0.3,y=-25)
# r12-r13 chef comes out of the kitchen, sits north
tch=S_("r12")-0.2
KO(CF,0,x=-70,y=0,z=0.15,rz=0)
JUMP(CF,tch,(-70,0,0.15,0),(0.6,10.0,0.15,0))
walk_to(CF,tch,W("r12","cerca"),(0.6,10.0,0.15),(0.5,7.1,0.15),0,0.45,22)
tc=W("r12","cerca")
for j,yy in enumerate((40,-40,40,0)): K_(CF,"head",tc+j*0.4,y=yy)
for a,sg in (("R",1),("L",-1)): K_(CF,f"upperarm01.{a}",tc,x=0,z=sg*38); K_(CF,f"upperarm01.{a}",tc+0.3,x=sg*20,z=sg*-10); K_(CF,f"lowerarm01.{a}",tc+0.3,x=sg*-110)  # hands on hips
tv=W("r13","vede")
KO(CF,tv,rz=0); K_(CF,"head",tv,y=0,x=15)
tsit=W("r13","si")
for a,sg in (("R",1),("L",-1)): K_(CF,f"upperarm01.{a}",tsit-0.6,x=sg*20,z=sg*-10)
walk_to(CF,tsit-0.6,tsit,(0.5,7.1,0.15),(TX,TY+0.62,0.15),0,0.3,18)
seat_at(CF,tsit,"C")
wp=wrist_pos(CF,"head",tsit+1.0)
hold(hat,CF,"head",tsit+1.0,(wp.x,wp.y,wp.z+0.13))
# r14 midnight walk to the fountain together
t14=S_("r14")-0.2
grp=[(M,"M",(1.0,-1.2)),(G,"G",(1.0,-0.4)),(WT,"W",(1.0,0.4)),(CF,"C",(1.0,1.2))]
for rig,k,_ in grp:
    rest(rig,t14); (x,y),rz=SEAT[k]; KO(rig,t14,x=x,y=y,z=SZ,rz=rz); KO(rig,t14+0.3,z=0.15)
for i,(rig,k,(ox,oy)) in enumerate(grp):
    (x,y),rz=SEAT[k]
    walk_to(rig,t14+0.4,E_("r14")+0.6,(x,y,0.15),(FX_-2.6,oy+0.3,0.02),90,0.5,24)
KO(M,E_("r14")+0.6,rz=90)
for rig,_,_ in grp: K_(rig,"head",E_("r14")+0.6,x=0,y=0)
# arms over shoulders while walking
for rig,sg in ((G,1),(WT,-1)):
    pass
# r15 the bill
bill=box((0,0,0),(0.12,0.005,0.2),mat("paperbill",(0.97,0.96,0.9),0.8))
tb=S_("r15")
K_(M,"upperarm01.R",tb,x=0,z=38); K_(M,"upperarm01.R",tb+0.3,x=40,z=20); K_(M,"lowerarm01.R",tb+0.3,x=-75); K_(M,"head",tb+0.3,x=25)
wp=wrist_pos(M,"wrist.R",tb+0.5); hold(bill,M,"wrist.R",tb+0.5,(wp.x+0.05,wp.y,wp.z+0.02),(R(60),0,R(90)))
show_between(bill,tb+0.2,DUR+1)
# r16 waiter waves goodbye
KO(WT,S_("r16"),rz=90); KO(WT,S_("r16")+0.3,rz=-90)
wave(WT,"R",W("r16","saluta"),E_("r16")+0.6,0.3)
K_(M,"head",S_("r16"),x=25,y=0); K_(M,"head",S_("r16")+0.4,x=0,y=-40)
# r17 Marco silent: slow nod
for j in range(3): K_(M,"head",S_("r17")+0.4+j*0.5,x=(10 if j%2==0 else -3),y=-40)
linear((M,G,WT,CF))
# ===== cameras =====
CS={}
CS["title"]=cam("title",(-7,-2,8),(0,5,0.8),24)
CS["candle"]=cam("candle",(TX+0.35,TY-1.1,1.15),(TX-0.2,TY+0.4,1.3),22)
CS["waiterCU"]=cam("waiterCU",(TX-0.25,TY-1.5,1.5),(TX-0.1,TY+0.65,1.62),40)
CS["waiterEat"]=cam("waiterEat",(TX+0.25,TY+0.45,1.35),(TX,TY-0.62,1.25),32)
CS["marcoCU"]=cam("marcoCU",(TX+0.35,TY-0.45,1.35),(TX-0.62,TY,1.28),35)
CS["giuliaCU"]=cam("giuliaCU",(TX-0.3,TY+0.5,1.35),(TX+0.62,TY,1.25),32)
CS["top"]=cam("top",(TX+0.01,TY,3.4),(TX,TY,0.9),24)
CS["side"]=cam("side",(TX+2.4,TY-1.4,1.4),(TX,TY,1.0),26)
CS["low"]=cam("low",(TX+0.85,TY+0.75,1.06),(TX-0.62,TY,1.6),20)
CS["kitchen"]=cam("kitchen",(1.5,10.8,1.7),(0.4,8.0,1.5),24)
CS["chefCU"]=cam("chefCU",(0.0,5.8,1.65),(0.5,7.1,1.7),35)
CS["walk"]=cam("walk",(FX_+1.5,-4.5,1.4),(FX_-3,0,1.3),24)
CS["fountainLow"]=cam("fountainLow",(FX_-1.0,-2.7,0.35),(FX_-2.6,0.2,1.55),20)
CS["billCU"]=cam("billCU",(FX_-1.5,-2.4,1.75),(FX_-2.6,-0.85,1.45),35)
CS["end"]=cam("end",(FX_+3,-5,2.5),(FX_-1.5,0,1.3),24)
kanim(CS["end"],"location",[(S_("r17")+1,(FX_+3,-5,2.5)),(DUR,(FX_+6,-9,7))])
kanim(CS["title"],"location",[(0,(-7,-2,8)),(S_("r2"),(-4,0,5))])
kanim(CS["walk"],"location",[(S_("r14"),(TX+4,-2,1.6)),(E_("r14")+0.5,(FX_+1.5,-4.5,1.4))])
shots=[(0,"title"),(S_("r2")-0.2,"candle"),(ta-1.0,"side"),(S_("r3")-0.2,"waiterCU"),(S_("r4")-0.1,"marcoCU"),(S_("r5")-0.1,"waiterCU"),(W("r5","guarda")-0.1,"giuliaCU"),
 (S_("r6")-0.2,"low"),(S_("r7")-0.1,"side"),(max(te-0.2,tws+0.05),"waiterEat"),(S_("r8")-0.2,"top"),(S_("r9")-0.2,"giuliaCU"),(tn-0.1,"marcoCU"),
 (S_("r10")-0.2,"low"),(S_("r11")-0.1,"top"),(tsp-0.2,"side"),(S_("r12")-0.2,"kitchen"),(tc-0.1,"chefCU"),(S_("r13")-0.1,"top"),(tsit-0.2,"side"),
 (S_("r14")-0.2,"walk"),(S_("r15")-0.2,"billCU"),(S_("r16")-0.1,"fountainLow"),(S_("r17")-0.1,"billCU"),(S_("r17")+1.0,"end")]
cut(shots,CS)
finish()
