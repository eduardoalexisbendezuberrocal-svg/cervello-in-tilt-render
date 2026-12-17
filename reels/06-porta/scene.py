import os; D=os.path.dirname(os.path.abspath(__file__)); HUMAN_PY=D+"/human.py"; TIMING=D+"/timing.json"
exec(open(D+"/lib.py").read())
# ---- day / night ----
NK=[(0,0),(S_("r13")-0.35,0),(S_("r13")-0.3,1),(S_("r15")-0.25,1),(S_("r15")-0.2,0)]
sky(NK)
SH={0:dict(name="BOUTIQUE",interior=True),6:dict(name="PROFUMERIA"),12:dict(name="FARMACIA"),18:dict(name="BANCA"),24:dict(name="PIZZERIA"),-12:dict(name="")}
street(SH,90,NK)
red=mat("redtxt",(0.85,0.05,0.05),0.4); chrome=mat("chrome",(0.85,0.85,0.88),0.2,1.0)
# boutique door panels (sliding at the end) with handles and a huge TIRARE sign
panels=[]
for s in (-1,1):
    bpy.ops.object.empty_add(location=(s*1.3,7.98,0)); p=bpy.context.object; p.name=f"panel{s}"
    for o in (box((0,0,1.5),(2.58,0.05,2.8),glassm(f"doorglass{s}",alpha=0.22)),
              box((0,0,0.12),(2.58,0.07,0.12),chrome), box((0,0,2.88),(2.58,0.07,0.08),chrome),
              box((-s*1.05,-0.09,1.15),(0.04,0.04,0.7),chrome)):
        o.parent=p
    t=text("TIRARE",(-s*0.65,-0.04,2.05),0.32,red); t.parent=p
    panels.append((p,s))
tS=S_("r17")+0.2
for p,s in panels:
    kanim(p,"location",[(0,(s*1.3,7.98,0)),(tS,(s*1.3,7.98,0)),(tS+0.9,(s*3.6,7.98,0))])
# other shop doors: handle + small TIRARE sticker
for x in (6,12,18,24):
    box((x+0.25,7.86,1.15),(0.04,0.04,0.7),chrome); text("TIRARE",(x+0.9,7.9,1.9),0.18,red)
# home (x=-12): plaster front, wooden door, lamp
plaster=mat("plaster",(0.9,0.85,0.74),0.85); wood=mat("doorwood",(0.38,0.2,0.1),0.6)
box((-12,7.93,1.6),(5.6,0.08,3.2),plaster); box((-12,7.86,1.1),(1.1,0.08,2.2),wood)
sph((-11.6,7.8,1.05),(0.05,0.05,0.05),MATS["chrome"]); text("15",(-12,7.8,2.45),0.2,MATS["signtxt"])
porch=mat("porch",(1,1,0.9),0.3,emit=(1,0.85,0.6),es=0); nightval(porch.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"],NK,0,15)
sph((-11.2,7.8,2.5),(0.1,0.1,0.14),porch)
bpy.ops.object.light_add(type="POINT",location=(-11.3,7.3,2.4)); pl=bpy.context.object; pl.data.color=(1,0.8,0.55); pl.data.shadow_soft_size=0.2
for t,v in NK: pl.data.energy=150*v; pl.data.keyframe_insert("energy",frame=F(t))
# ---- characters ----
M=human("marco","Marco"); G=human("giulia","Commessa"); C=human("elegante","Cliente"); K=human("bambino","Bambino"); P=human("chiara","Passante")
init_pose((M,G,C,K,P))
DOG,DH=dog((0.7,9.4,0.1),0)
Y0=7.32   # Marco's spot in front of the doors
# r1-r2: walk in, turn to door, push
t_arr=W("r2","spingi")-0.6
walk_to(M,0.0,t_arr-0.4,(-9,6.6,0.15),(0.4,6.6,0.15),90,0.48,25)
KO(M,t_arr-0.1,y=6.6,rz=180); KO(M,t_arr+0.2,y=Y0)
tp=W("r2","spingi")
push(M,tp); K_(M,"spine03",tp,x=8)
for j in range(4):   # bump against the door
    t=S_("r3")+0.2+j*0.6; KO(M,t,y=Y0); KO(M,t+0.15,y=Y0+0.06); KO(M,t+0.3,y=Y0)
K_(M,"head",S_("r3")+1.5,x=0); K_(M,"head",S_("r3")+1.9,x=-25); K_(M,"head",E_("r3"),x=-25); K_(M,"head",E_("r3")+0.3,x=0)
push(M,E_("r3")+0.2,on=False); K_(M,"spine03",E_("r3")+0.2,x=0)
# interior gag (r4): heads turn one after another
KO(G,0,x=-1.6,y=10.6,z=0.12,rz=90); KO(C,0,x=1.7,y=11.6,z=0.12,rz=180)
tc_=W("r4","commessa"); KO(G,tc_,rz=90); KO(G,tc_+0.35,rz=0)
tcl=W("r4","cliente"); KO(C,tcl,rz=180); KO(C,tcl+0.45,rz=-20)
tdg=W("r4","cane")
DOG.rotation_euler=(0,0,0); DOG.keyframe_insert("rotation_euler",frame=1); DOG.keyframe_insert("rotation_euler",frame=F(tdg))
DOG.rotation_euler=(0,0,R(-80)); DOG.keyframe_insert("rotation_euler",frame=F(tdg+0.35))
DH.rotation_euler=(0,0,0); DH.keyframe_insert("rotation_euler",frame=F(tdg+0.4)); DH.rotation_euler=(R(18),0,0); DH.keyframe_insert("rotation_euler",frame=F(tdg+0.7))
K_(G,"upperarm01.L",E_("r4")+0.5,x=0,z=-38); K_(G,"upperarm01.L",E_("r4")+0.9,x=-60,z=-20); K_(G,"lowerarm01.L",E_("r4")+0.9,x=-110)   # hand on mouth
# r5: composure, chin up
K_(M,"head",S_("r5")+0.3,x=0); K_(M,"head",S_("r5")+0.8,x=-10); K_(M,"head",E_("r5"),x=-10)
# r6: knock + nods
tk=W("r6","bussa")
K_(M,"upperarm01.R",tk-0.3,x=0,z=38); K_(M,"upperarm01.R",tk,x=70,z=0)
for j in range(6): K_(M,"lowerarm01.R",tk+0.15*j,x=(-35 if j%2==0 else -10))
K_(M,"lowerarm01.R",tk+1.0,x=-20)
tn=W("r6","annuisci")
for j in range(5): K_(M,"head",tn+0.22*j,x=(14 if j%2==0 else -6))
push(M,E_("r6")+0.2,on=False); K_(M,"head",E_("r6")+0.2,x=0)
# r7: photo of the handle (both hands up), flash
tf=W("r7","fai")
KO(M,tf-0.3,y=Y0); KO(M,tf,y=6.95); KO(M,E_("r7")+0.4,y=6.95); KO(M,S_("r8")+0.2,y=Y0)
for a,sg in (("R",1),("L",-1)):
    K_(M,f"upperarm01.{a}",tf,x=sg*70,z=sg*25); K_(M,f"lowerarm01.{a}",tf,x=sg*-80)
K_(M,"head",tf,x=15)
push(M,E_("r7")+0.4,on=False); push(M,E_("r7")+0.4,"L",on=False); K_(M,"lowerarm01.L",E_("r7")+0.4,x=-8); K_(M,"head",E_("r7")+0.4,x=0)
tflash=W("r7","foto")+0.25
bpy.ops.object.light_add(type="POINT",location=(0.35,7.75,1.5)); fl=bpy.context.object; fl.data.color=(0.9,0.95,1)
kanim(fl.data,"energy",[(0,0),(tflash-0.05,0),(tflash,4000),(tflash+0.12,0)])
# r8-r9: push harder, then shoulder
t8=W("r8","spingi")
push(M,t8); push(M,t8,"L"); K_(M,"spine03",t8,x=12)
for j in range(5):
    t=t8+0.3+j*0.5; KO(M,t,y=Y0); KO(M,t+0.2,y=Y0+0.07); KO(M,t+0.4,y=Y0)
t9=S_("r9")
push(M,t9,on=False); push(M,t9,"L",on=False); K_(M,"spine03",t9,x=0)
KO(M,t9,rz=180); KO(M,t9+0.3,rz=95)
K_(M,"upperarm01.L",t9+0.3,x=0,z=-20); K_(M,"upperarm01.R",t9+0.3,x=0,z=20)
for j in range(7):
    t=t9+0.5+j*0.42; KO(M,t,y=Y0); KO(M,t+0.18,y=Y0+0.12); K_(M,"spine03",t+0.18,x=(6 if j%2 else -4))
KO(M,E_("r9")+0.2,y=Y0)
# passer-by watches during r9
walk_to(P,S_("r9")+0.5,E_("r9")+1.2,(-5,5.0,0.15),(4,5.0,0.15),90,0.5,22)
K_(P,"head",S_("r9")+1.5,y=0); K_(P,"head",S_("r9")+2.0,y=-60); K_(P,"head",E_("r9")+0.8,y=-60); K_(P,"head",E_("r9")+1.2,y=0)
KO(P,E_("r9")+1.3,x=4); KO(P,E_("r9")+1.35,x=-80)
# r10: gives up, walks to next shop (x=6)
t10=W("r10","rinuncia")
KO(M,t10,rz=95); KO(M,t10+0.3,x=0.4,y=Y0)
walk_to(M,t10+0.3,E_("r10")+0.4,(0.4,6.6,0.15),(6.4,6.6,0.15),90,0.5,25)
KO(M,t10+0.3,y=6.6); K_(M,"head",t10+0.3,x=-12); K_(M,"head",E_("r10"),x=-12)
# r11: next shop push
t11=W("r11","spingi")
KO(M,t11-0.7,x=6.4,y=6.6,rz=90); KO(M,t11-0.4,y=7.32,rz=180); K_(M,"head",t11-0.4,x=0)
push(M,t11); KO(M,t11+0.15,y=7.38); KO(M,t11+0.3,y=7.32)
push(M,E_("r11")+0.2,on=False)
# r12: montage — teleport to farmacia, banca, pizzeria
mts=[W("r12","farmacia")-0.15,W("r12","banca")-0.15,W("r12","pizzeria")-0.15]
prev=(6.4,7.32,0.15,180)
for t,x in zip(mts,(12,18,24)):
    new=(x+0.4,7.32,0.15,180); JUMP(M,t,prev,new); prev=new
    push(M,t+0.05,on=False); push(M,t+0.25); K_(M,"spine03",t+0.25,x=10); KO(M,t+0.4,y=7.4); KO(M,t+0.55,y=7.32)
    push(M,t+1.1,on=False); K_(M,"spine03",t+1.1,x=0)
t_all=W("r12","tutte")
K_(M,"head",t_all,x=0); K_(M,"head",t_all+0.6,x=-30)
# r13-r14 night at home
th=S_("r13")-0.3; JUMP(M,th,prev,(-11.75,7.25,0.15,180)); rest(M,th); K_(M,"head",th,x=0,y=0)
th2=W("r13","sempre")
K_(M,"upperarm01.R",th2,x=0,z=38); K_(M,"upperarm01.R",th2+0.5,x=55,z=5); K_(M,"lowerarm01.R",th2+0.5,x=-20)
K_(M,"upperarm01.R",E_("r13"),x=55,z=5); K_(M,"upperarm01.R",E_("r13")+0.5,x=20,z=20)   # hand hesitates
K_(M,"head",S_("r14"),x=0,y=0); K_(M,"head",S_("r14")+0.8,x=10,y=-15); K_(M,"head",E_("r14"),x=10,y=15)
# r15 morning: back at the boutique, pulls confidently
t15=S_("r15")-0.2; JUMP(M,t15,(-11.75,7.25,0.15,180),(1.25,7.25,0.15,180)); rest(M,t15); K_(M,"head",t15,x=-8,y=0)
tt=W("r15","tiri")
K_(M,"upperarm01.R",tt-0.3,x=60,z=0); K_(M,"lowerarm01.R",tt-0.3,x=0)
K_(M,"upperarm01.R",tt+0.1,x=30,z=0); K_(M,"lowerarm01.R",tt+0.1,x=-70); K_(M,"spine03",tt+0.1,x=-12)
for j in range(4):
    t=tt+0.35+j*0.4; K_(M,"spine03",t,x=(-14 if j%2==0 else -6)); KO(M,t,y=(7.2 if j%2==0 else 7.25))
K_(M,"upperarm01.R",E_("r15")+0.4,x=30,z=0)
# r16-r17: kid walks past, doors open by themselves
KO(K,0,x=-60,y=6.9,z=0.15,rz=90)
tk0=S_("r16")-0.2; tk1=S_("r17")+0.1
JUMP(K,tk0,(-60,6.9,0.15,90),(-5.5,6.7,0.15,90))
walk_to(K,tk0,tk1-0.4,(-5.5,6.7,0.15),(-0.5,6.7,0.15),90,0.4,25)
KO(K,tk1-0.4,rz=90); KO(K,tk1-0.1,rz=180)
KO(K,tS+0.5,x=-0.5,y=6.7); KO(K,tS+2.4,x=-0.5,y=10.4)
walk_steps(K,tS+0.5,tS+2.4,0.4,25)
K_(M,"head",W("r16","bambino"),y=0,x=0); K_(M,"head",W("r16","bambino")+0.5,y=40,x=10)
K_(M,"head",tS+0.2,y=40); K_(M,"head",tS+0.6,y=15,x=0)
K_(M,"jaw",tS+0.6,x=0); K_(M,"jaw",tS+0.9,x=14)
push(M,tS+0.9,on=False); K_(M,"spine03",tS+0.9,x=0)
KO(G,0,x=-1.6,y=10.6,z=0.12); KO(G,S_("r17")-0.2,x=-1.6,y=10.6)
linear((M,G,C,K,P))
# phone in Marco's hand during r7
phone=box((0,0,0),(0.08,0.012,0.16),mat("phone",(0.03,0.03,0.035),0.3,0.5))
scr=box((0,-0.008,0),(0.07,0.004,0.14),mat("screen",(0.2,0.3,0.4),0.2,emit=(0.6,0.75,1),es=1.5)); scr.parent=phone
wp=wrist_pos(M,"wrist.R",tf+0.5)
hold(phone,M,"wrist.R",tf+0.5,(wp.x-0.05,wp.y+0.06,wp.z+0.06),(R(-10),0,0))
show_between(phone,tf+0.3,E_("r7")+0.2)
# ---- cameras ----
CS={}
CS["title"]=cam("title",(-8,-1.5,10),(-1,6.5,1.0),24)
CS["walkLow"]=cam("walkLow",(0,0,0),(0,0,0),22)
CS["door"]=cam("door",(-1.6,5.4,1.7),(0.2,7.8,1.75),26)
CS["inside"]=cam("inside",(0.3,12.7,1.6),(0,7.0,1.3),22)
CS["dogCU"]=cam("dogCU",(2.7,9.0,0.85),(0.8,9.45,0.6),35)
CS["side"]=cam("side",(3.3,5.6,1.6),(0.4,7.4,1.45),32)
CS["glassCU"]=cam("glassCU",(0.7,8.9,1.62),(0.35,7.3,1.6),38)
CS["handle"]=cam("handle",(1.5,6.2,1.75),(0.3,7.4,1.5),30)
CS["skyLow"]=cam("skyLow",(0.9,4.6,0.35),(0.4,7.3,2.4),18)
CS["shoulder"]=cam("shoulder",(4.2,6.3,1.4),(0.4,7.4,1.2),30)
CS["top"]=cam("top",(0.6,2.6,5.8),(0.4,7.3,0.8),26)
CS["across"]=cam("across",(2,-6.5,3.2),(3,6.8,1.2),26)
CS["next"]=cam("next",(7.6,5.4,1.7),(6.4,7.7,1.5),32)
CS["sticker"]=cam("sticker",(6.2,6.6,1.8),(6.9,7.9,1.85),35)
CS["m12"]=cam("m12",(13.9,5.5,1.6),(12.4,7.6,1.5),32)
CS["m18"]=cam("m18",(18.6,5.2,0.5),(18.4,7.6,2.2),22)
CS["m24"]=cam("m24",(22.6,5.5,1.6),(24.4,7.6,1.5),32)
CS["drone"]=cam("drone",(20,-2,2.5),(22,7,1.2),24)
CS["home"]=cam("home",(-9.6,5.0,0.9),(-11.8,7.5,1.5),26)
CS["homeCU"]=cam("homeCU",(-10.95,7.8,1.7),(-11.75,7.2,1.72),26)
CS["morning"]=cam("morning",(3.8,5.9,1.5),(1.0,7.5,1.4),28)
CS["kidLow"]=cam("kidLow",(0.3,3.9,0.8),(0.3,7.6,1.2),20)
CS["marcoEnd"]=cam("marcoEnd",(0.9,9.2,1.6),(1.25,7.25,1.62),40)
c=CS["walkLow"]; t=0.0
while t<=t_arr+1.0:
    x=-9+9.4*min(1,t/(t_arr-0.4)); aim(c,(x+3.2,5.3,0.45),(x,6.6,1.6),t); t+=0.5
kanim(CS["title"],"location",[(0,(-8,-1.5,10)),(S_("r2"),(-5,0.5,7))])
kanim(CS["drone"],"location",[(t_all,(20,-2,2.5)),(t_all+3,(14,-12,12))])
kanim(CS["inside"],"location",[(S_("r17"),(0.3,12.7,1.6)),(E_("r17")+2,(0.3,11.5,1.5))])
shots=[(0,"title"),(S_("r2")-0.2,"walkLow"),(tp-0.4,"side"),(S_("r3")-0.1,"door"),
 (S_("r4")-0.2,"inside"),(tdg-0.15,"dogCU"),(tdg+1.2,"inside"),
 (S_("r5")-0.2,"glassCU"),(S_("r6")-0.3,"side"),(tn-0.1,"glassCU"),(S_("r7")-0.2,"handle"),
 (S_("r8")-0.3,"skyLow"),(S_("r9")-0.2,"shoulder"),(W("r9","allenamento")-0.1,"top"),(W("r9","pubblico")-0.1,"across"),
 (S_("r10")-0.2,"glassCU"),(t10+0.2,"across"),(S_("r11")-0.3,"next"),(W("r11","anche")-0.1,"sticker"),
 (mts[0],"m12"),(mts[1],"m18"),(mts[2],"m24"),(t_all-0.1,"drone"),
 (S_("r13")-0.3,"home"),(S_("r14")-0.2,"homeCU"),(S_("r15")-0.2,"morning"),(tt+0.4,"glassCU"),
 (S_("r16")-0.2,"kidLow"),(S_("r17")-0.1,"inside"),(W("r17","automatica")-0.2,"marcoEnd")]
cut(shots,CS)
finish()
