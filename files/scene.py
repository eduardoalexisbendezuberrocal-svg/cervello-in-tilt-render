import bpy, addon_utils, importlib, math, sys, time, json, random
from mathutils import Euler, Vector, Matrix
R=math.radians; random.seed(11)
exec(open("/tmp/work/human.py").read().split("t=time.time()")[0])
sc=bpy.context.scene
T=json.load(open("/tmp/s/timing.json")); FPS=24; DUR=T["dur"]; NF=int(DUR*FPS)
E={l["tag"]:l for l in T["lines"]}; EV=T["ev"]
def F(t): return int(round(t*FPS))+1
sc.render.fps=FPS; sc.frame_start=1; sc.frame_end=NF
sc.render.resolution_x=720; sc.render.resolution_y=1280
sc.render.engine="BLENDER_EEVEE"; sc.eevee.taa_render_samples=int(sys.argv[sys.argv.index("--samples")+1]) if "--samples" in sys.argv else 6
try: sc.eevee.use_raytracing=False
except: pass
sc.view_settings.view_transform="Standard"; sc.view_settings.exposure=-0.7
N0,N1=EV["night0"],EV["night1"]
MATS={}
def mat(name,col,rough=0.6,metal=0.0,emit=None,es=0,alpha=1.0):
    if name in MATS: return MATS[name]
    m=bpy.data.materials.new(name); m.use_nodes=True; b=m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value=(*col,1); b.inputs["Roughness"].default_value=rough; b.inputs["Metallic"].default_value=metal
    if emit: b.inputs["Emission Color"].default_value=(*emit,1); b.inputs["Emission Strength"].default_value=es
    if alpha<1: b.inputs["Alpha"].default_value=alpha
    MATS[name]=m; return m
def stripes(name,c1,c2,scale=6):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; b=nt.nodes["Principled BSDF"]
    wv=nt.nodes.new("ShaderNodeTexWave"); wv.inputs["Scale"].default_value=scale; wv.wave_profile="SAW" if False else "SIN"
    tc=nt.nodes.new("ShaderNodeTexCoord"); nt.links.new(tc.outputs["Object"],wv.inputs["Vector"])
    ramp=nt.nodes.new("ShaderNodeValToRGB"); ramp.color_ramp.interpolation="CONSTANT"
    ramp.color_ramp.elements[0].color=(*c1,1); ramp.color_ramp.elements[1].position=0.5; ramp.color_ramp.elements[1].color=(*c2,1)
    nt.links.new(wv.outputs["Fac"],ramp.inputs["Fac"]); nt.links.new(ramp.outputs["Color"],b.inputs["Base Color"]); b.inputs["Roughness"].default_value=0.7
    return m
def tiles(name,c1,c2,scale):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; b=nt.nodes["Principled BSDF"]
    ch=nt.nodes.new("ShaderNodeTexChecker"); ch.inputs["Color1"].default_value=(*c1,1); ch.inputs["Color2"].default_value=(*c2,1); ch.inputs["Scale"].default_value=scale
    tc=nt.nodes.new("ShaderNodeTexCoord"); nt.links.new(tc.outputs["Object"],ch.inputs["Vector"])
    nt.links.new(ch.outputs["Color"],b.inputs["Base Color"]); b.inputs["Roughness"].default_value=0.25
    return m
def box(loc,size,m,name="box",rot=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc,rotation=rot); o=bpy.context.object; o.scale=size; o.name=name; o.data.materials.append(m); return o
def sph(loc,scale,m,seg=16):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg,ring_count=seg//2,location=loc); o=bpy.context.object; o.scale=scale; o.data.materials.append(m)
    for p in o.data.polygons: p.use_smooth=True
    return o
def cyl(loc,r,d,m,v=24,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cylinder_add(vertices=v,radius=r,depth=d,location=loc,rotation=rot); o=bpy.context.object; o.data.materials.append(m)
    for p in o.data.polygons: p.use_smooth=True
    return o
# ---------- mall ----------
ANG=R(30); TAN=math.tan(ANG); X0,X1=-3.5,3.5; ZTOP=(X1-X0)*TAN
def zx(x): return max(0,min(ZTOP,(x-X0)*TAN))
floor=tiles("floor",(0.85,0.83,0.8),(0.7,0.68,0.66),0.6)
box((0,0,-0.05),(60,40,0.1),floor,"floor")
box((X1+6,0,ZTOP-0.2),(12,14,0.4),tiles("floor2",(0.85,0.83,0.8),(0.72,0.7,0.68),0.6),"upper")
box((X1+6,-7.05,ZTOP+0.5),(12,0.06,1.0),mat("glassrail",(0.7,0.85,0.9),0.05,0,alpha=0.3))
wallc=mat("wall",(0.93,0.9,0.84),0.8)
box((0,9,6),(40,0.3,12),wallc,"backwall")
# shop fronts lower & upper on back wall
shopcols=[(0.85,0.2,0.2),(0.15,0.45,0.75),(0.95,0.7,0.15),(0.2,0.6,0.35),(0.75,0.3,0.6)]
glass=mat("shopglass",(0.15,0.2,0.25),0.05,0.2)
signs=[]
for lvl,zb in ((0,0),(1,ZTOP)):
    for i in range(6):
        x=-12+i*5+(2.5 if lvl else 0); c=shopcols[(i+lvl*2)%5]
        box((x,8.8,zb+1.4),(4.2,0.1,2.6),glass)
        box((x,8.75,zb+3.0),(4.4,0.2,0.6),mat(f"frame{i}{lvl}",c,0.6))
        s=box((x,8.6,zb+3.0),(2.0,0.05,0.35),mat(f"sign{i}{lvl}",(1,1,1),0.4,emit=(1,0.95,0.85),es=3)); signs.append(s)
        aw=box((x,8.2,zb+2.75),(4.4,1.0,0.06),stripes(f"awn{i}{lvl}",c,(0.97,0.97,0.95),5),rot=(R(-20),0,0))
# columns
colm=mat("col",(0.9,0.9,0.92),0.5)
for x in (-9,-3,9,15):
    for y in (-5,5): cyl((x,y,6),0.35,12,colm)
# ceiling with skylight
ceil=mat("ceil",(0.95,0.95,0.95),0.7)
box((0,-7,12.1),(60,12,0.2),ceil); box((0,14,12.1),(60,10,0.2),ceil)
box((-20,4,12.1),(20,8,0.2),ceil); box((20,4,12.1),(20,8,0.2),ceil)
for x in range(-10,11,2): box((x,4,12.0),(0.1,8,0.2),mat("beam",(0.3,0.3,0.32),0.4,0.6))
# string lights across
bulb=mat("bulb",(1,1,1),0.3,emit=(1,0.85,0.55),es=6)
for k,(ya,yb,zc) in enumerate([(-6,8,8.5),(-6,8,10.0)]):
    xs=-6+k*9
    for j in range(15):
        u=j/14; y=ya+(yb-ya)*u; z=zc-1.2*math.sin(math.pi*u)
        sph((xs,y,z),(0.12,0.12,0.12),bulb,10)
# plants
pot=mat("pot",(0.6,0.35,0.2),0.7); leaf=mat("leaf",(0.2,0.45,0.18),0.8)
for x,y in [(-11,-3),(-13,3),(9,6)]:
    cyl((x,y,0.35),0.35,0.7,pot); sph((x,y,1.3),(0.6,0.6,0.8),leaf,12)
# ---------- escalator ----------
dark=mat("escdark",(0.08,0.08,0.09),0.4,0.6); alum=mat("alum",(0.7,0.72,0.75),0.35,0.9); rail=mat("rail",(0.03,0.03,0.03),0.3)
eglass=mat("escglass",(0.75,0.88,0.92),0.05,0,alpha=0.25)
L=(X1-X0)/math.cos(ANG); mid=Vector(((X0+X1)/2,0,ZTOP/2))
for y in (-0.62,0.62):
    box((mid.x,y,mid.z-0.35),(L+1.0,0.12,0.7),alum,rot=(0,-ANG,0))   # side truss
    for kk in range(9):
        px=X0+0.3+kk*(X1-X0-0.6)/8; box((px,y,zx(px)+0.55),(0.03,0.03,0.95),alum)
    box((mid.x,y,mid.z+1.02),(L+0.8,0.08,0.06),rail,rot=(0,-ANG,0))  # handrail
    box((X0-0.6,y,0.55),(1.0,0.08,0.06),rail); box((X1+0.6,y,ZTOP+0.55),(1.0,0.08,0.06),rail)
    box((X0-0.6,y,0.3),(1.0,0.12,0.6),alum); box((X1+0.6,y,ZTOP+0.3),(1.0,0.12,0.6),alum)
box((mid.x,0,mid.z-0.7),(L+1.2,1.3,0.5),alum,rot=(0,-ANG,0))  # underside
box((X0-0.6,0,0.01),(1.2,1.1,0.03),alum); box((X1+0.6,0,ZTOP+0.01),(1.2,1.1,0.03),alum)
# steps (moved by handler)
SP=0.40; V=0.45; NST=int(L/SP)+3; steps=[]
stepm=mat("step",(0.15,0.15,0.16),0.5,0.7); stepy=mat("stepy",(0.9,0.75,0.1),0.5)
for i in range(NST):
    o=box((0,0,0),(SP*math.cos(ANG)*0.96,1.0,0.03),stepm,f"step{i}")
    e=box((0,0,0),(0.03,1.0,0.03),stepy,f"stepedge{i}"); e.parent=o; e.location=(0.48,0,0.5); e.scale=(0.06/(SP*math.cos(ANG)*0.96),1,1)
    r=box((0,0,0),(1,1,1),stepm,f"riser{i}"); r.parent=o; r.location=(0.5,0,-SP*math.sin(ANG)/0.03/2); r.scale=(0.02/(SP*math.cos(ANG)*0.96),1,SP*math.sin(ANG)/0.03)
    steps.append(o)
def place_steps(t):
    for i,o in enumerate(steps):
        s=(i*SP+V*t)%(NST*SP)-SP
        x=X0+s*math.cos(ANG); x=min(max(x,X0-0.3),X1+0.3)
        o.location=(x,0,zx(x)-0.02)
        o.hide_render = not (X0-0.2<=x<=X1+0.2)
def handler(scene,depsgraph=None):
    place_steps((scene.frame_current-1)/FPS)
bpy.app.handlers.frame_change_pre.append(handler)
# ---------- characters ----------
RACE={"asian":0.05,"caucasian":0.9,"african":0.05}
marco,M=make("Marco",1.0,0.40,0.55,0.55,0.78,RACE,"young_caucasian_male/young_caucasian_male.mhmat","short02/short02.mhclo","eyebrow001/eyebrow001.mhclo",["male_casualsuit03/male_casualsuit03.mhclo"],"shoes02/shoes02.mhclo",0,0)
giulia,G=make("Giulia",0.0,0.38,0.5,0.45,0.75,RACE,"young_caucasian_female/young_caucasian_female.mhmat","ponytail01/ponytail01.mhclo","eyebrow010/eyebrow010.mhclo",["female_casualsuit01/female_casualsuit01.mhclo"],"shoes04/shoes04.mhclo",0,0)
signore,S=make("Signore",1.0,0.82,0.65,0.45,0.7,{"asian":0.0,"caucasian":0.95,"african":0.05},"old_caucasian_male/old_caucasian_male.mhmat","short04/short04.mhclo","eyebrow005/eyebrow005.mhclo",["male_elegantsuit01/male_elegantsuit01.mhclo"],"shoes01/shoes01.mhclo",0,0)
kid,K=make("Bambino",1.0,0.12,0.5,0.5,0.5,RACE,"young_caucasian_male/young_caucasian_male.mhmat","short03/short03.mhclo","eyebrow002/eyebrow002.mhclo",["male_casualsuit05/male_casualsuit05.mhclo"],"shoes03/shoes03.mhclo",0,0)
mann,MN=make("Manichino",0.0,0.45,0.45,0.5,0.7,RACE,"young_caucasian_female/young_caucasian_female.mhmat","","",["female_elegantsuit01/female_elegantsuit01.mhclo"],"shoes04/shoes04.mhclo",0,0)
plastic=mat("plastic",(0.95,0.95,0.95),0.25)
for o in bpy.data.objects:
    if o.parent==MN and o.type=="MESH" and ("elegantsuit" not in o.name and "shoes" not in o.name):
        o.data.materials.clear(); o.data.materials.append(plastic)
for o in bpy.data.objects:
    for m in o.modifiers:
        if m.type=="SUBSURF": m.render_levels=0
def PB(rig,b):
    pb=rig.pose.bones[b]; pb.rotation_mode="XYZ"; return pb
def K_(rig,b,t,x=None,y=None,z=None):
    pb=PB(rig,b)
    for i,v in enumerate((x,y,z)):
        if v is not None: pb.rotation_euler[i]=R(v); pb.keyframe_insert("rotation_euler",index=i,frame=F(t))
def KO(o,t,x=None,y=None,z=None,rx=None,rz=None):
    for i,v in enumerate((x,y,z)):
        if v is not None: o.location[i]=v; o.keyframe_insert("location",index=i,frame=F(t))
    if rx is not None: o.rotation_euler[0]=R(rx); o.keyframe_insert("rotation_euler",index=0,frame=F(t))
    if rz is not None: o.rotation_euler[2]=R(rz); o.keyframe_insert("rotation_euler",index=2,frame=F(t))
def rest(rig,t):
    K_(rig,"upperarm01.L",t,x=0,y=0,z=-38); K_(rig,"upperarm01.R",t,x=0,y=0,z=38); K_(rig,"lowerarm01.L",t,x=-8); K_(rig,"lowerarm01.R",t,x=8)
    for s in "LR": K_(rig,"upperleg01."+s,t,x=0); K_(rig,"lowerleg01."+s,t,x=0)
    K_(rig,"spine03",t,x=0)
ALL=(M,G,S,K,MN)
for rig in ALL:
    rest(rig,0)
    for b in ("head","neck02","jaw"): K_(rig,b,0,x=0,y=0,z=0)
def walk_steps(rig,t0,t1,step=0.5,amp=25):
    n=max(2,int((t1-t0)/step)); dt=(t1-t0)/n
    for k in range(n+1):
        t=t0+k*dt; a=amp if k%2 else -amp
        if k==n: a=0
        K_(rig,"upperleg01.L",t,x=a); K_(rig,"upperleg01.R",t,x=-a)
        K_(rig,"lowerleg01.L",t+dt/2 if k<n else t,x=(-30 if k%2==0 else -5) if k<n else 0); K_(rig,"lowerleg01.R",t+dt/2 if k<n else t,x=(-5 if k%2==0 else -30) if k<n else 0)
        K_(rig,"upperarm01.L",t,x=-a*0.6); K_(rig,"upperarm01.R",t,x=-a*0.6)
def ride(rig,t0,x0,t1,y=0.0,sp=1.0):   # ride escalator up from x0 at t0 to t1 (keys every 0.5s)
    t=t0
    while t<=t1+1e-6:
        x=min(X1+0.4,x0+sp*V*math.cos(ANG)*(t-t0)); KO(rig,t,x=x,y=y,z=zx(x)); t+=0.5
# ===== MARCO =====
tsale=E["sale"]["start"]-0.3
KO(M,0,x=-8.0,y=0,z=0,rx=0,rz=90)
walk_steps(M,0.0,tsale-0.2)
KO(M,tsale-0.2,x=X0-0.05,y=0,z=0)
ride(M,tsale,X0-0.05,EV["trip"])
xtrip=X0+V*math.cos(ANG)*(EV["trip"]-tsale)
K_(M,"head",E["sale"]["start"],x=0); K_(M,"head",E["sale"]["start"]+0.5,x=-8)  # chin up, confident
K_(M,"upperarm01.R",tsale+0.3,x=0,z=38); K_(M,"upperarm01.R",tsale+0.8,x=0,z=10); K_(M,"lowerarm01.R",tsale+0.8,x=60)  # hand on hip-ish
# trip: tilt forward, fall on steps
tt=EV["trip"]
KO(M,tt-0.3,rx=0); KO(M,tt,rx=55)
K_(M,"upperarm01.L",tt-0.2,x=0,z=-38); K_(M,"upperarm01.R",tt-0.2,x=0,z=10)
K_(M,"upperarm01.L",tt,x=-60,z=-20); K_(M,"upperarm01.R",tt,x=60,z=20); K_(M,"lowerarm01.R",tt,x=10)
K_(M,"head",tt,x=-20)
# then settle to all-fours (kneel) while riding
tk=tt+0.6
KO(M,tk,rx=0)
for s in "LR": K_(M,"upperleg01."+s,tt,x=0); K_(M,"upperleg01."+s,tk,x=15); K_(M,"lowerleg01."+s,tk,x=-105)
K_(M,"spine03",tk,x=55); K_(M,"head",tk,x=-35)
K_(M,"upperarm01.L",tk,x=-30,z=-15); K_(M,"upperarm01.R",tk,x=30,z=15); K_(M,"lowerarm01.L",tk,x=0); K_(M,"lowerarm01.R",tk,x=0)
# riding while kneeling: lower root by 0.45
tq=E["secondo"]["start"]-0.2
t=tt
while t<=tq+1e-6:
    x=min(X1-0.2,xtrip+V*math.cos(ANG)*(t-tt)); z=zx(x)-(0.42 if t>=tk else 0); KO(M,t,x=x,z=z); t+=0.5
# searching: head turns side to side during "primo"
for j in range(8):
    K_(M,"head",E["primo"]["start"]+0.5+j*0.5,y=(25 if j%2 else -25),x=-35)
# found: kneel upright and raise finger (R arm up)
tf=EV["found"]-0.3
K_(M,"spine03",tf,x=55); K_(M,"spine03",tf+0.4,x=0); K_(M,"head",tf+0.4,y=0,x=-10)
K_(M,"upperarm01.R",tf,x=30,z=15); K_(M,"upperarm01.R",tf+0.4,x=0,z=-150); K_(M,"lowerarm01.R",tf+0.4,x=-10)
K_(M,"upperarm01.L",tf+0.4,x=0,z=-38); K_(M,"lowerarm01.L",tf+0.4,x=-8)
K_(M,"upperarm01.R",E["dito"]["end"]+0.3,x=0,z=-150)
# secondo: stand up at top, turn around, walk down -> treadmill at XW
ts=E["secondo"]["start"]
xs=min(X1-0.2,xtrip+V*math.cos(ANG)*(tq-tt))
for s in "LR": K_(M,"upperleg01."+s,ts,x=0); K_(M,"lowerleg01."+s,ts,x=0)
rest(M,ts+0.3); KO(M,ts+0.3,x=xs,z=zx(xs))
KO(M,ts+0.9,rz=90); KO(M,ts+1.3,rz=-90)
XW=1.2
KO(M,ts+1.4,x=xs,z=zx(xs)); KO(M,ts+3.2,x=XW,z=zx(XW))
walk_steps(M,ts+1.4,ts+3.2,0.4,30)
# treadmill walking in place until end (slower at night)
tend=DUR
t=ts+3.2; k=0
while t<tend:
    step=0.38 if not (N0<t<N1) else 0.6
    a=30 if k%2 else -30
    K_(M,"upperleg01.L",t,x=a); K_(M,"upperleg01.R",t,x=-a)
    K_(M,"lowerleg01.L",t+step/2,x=-30 if k%2==0 else -5); K_(M,"lowerleg01.R",t+step/2,x=-5 if k%2==0 else -30)
    if not (E["guardia"]["start"]<t<E["guardia"]["end"]+0.5) and not (E["benvenuta"]["start"]-0.6<t<E["benvenuta"]["end"]+0.8):
        K_(M,"upperarm01.L",t,x=-a*0.8,z=-30); K_(M,"upperarm01.R",t,x=-a*0.8,z=30)
    M.location.z=zx(XW)+(0.03 if k%2 else 0); M.keyframe_insert("location",index=2,frame=F(t))
    t+=step; k+=1
KO(M,ts+3.2,x=XW); KO(M,DUR,x=XW)
# breathing hard (respira): spine pump
for j in range(6): K_(M,"spine03",E["respira"]["start"]+j*0.4,x=(10 if j%2 else 0))
# guardia: wave R arm
tg=E["guardia"]["start"]+1.2
K_(M,"head",tg-0.3,y=0); K_(M,"head",tg,y=-35)
K_(M,"upperarm01.L",tg,x=0,z=-20)
for j in range(5): K_(M,"upperarm01.R",tg+j*0.3,x=0,z=(-120 if j%2 else -150)); K_(M,"lowerarm01.R",tg+j*0.3,x=-10)
K_(M,"upperarm01.R",E["guardia"]["end"]+0.6,x=0,z=30); K_(M,"head",E["guardia"]["end"]+0.6,y=0)
# benvenuta: look at Giulia (behind/below = -x => head turn), nod
tb=E["benvenuta"]["start"]
K_(M,"head",tb-0.6,y=0,x=0); K_(M,"head",tb-0.2,y=60,x=10); K_(M,"head",tb+0.3,x=20); K_(M,"head",tb+0.6,x=5)
K_(M,"upperarm01.R",tb-0.4,x=0,z=30); K_(M,"upperarm01.R",tb,x=0,z=-150); K_(M,"upperarm01.R",tb+1.2,x=0,z=-150)
K_(M,"head",E["fine"]["start"]+0.5,y=60); K_(M,"head",E["fine"]["start"]+1.0,y=0,x=0)
# ===== watchers (day) =====
# Giulia at top landing, looking down at escalator (she faces -x)
KO(G,0,x=X1+1.6,y=-1.3,z=ZTOP,rz=-70)
K_(G,"head",EV["trip"],x=0); K_(G,"head",EV["trip"]+0.3,x=15)
K_(G,"upperarm01.R",EV["trip"]+0.2,x=0,z=38); K_(G,"upperarm01.R",EV["trip"]+0.6,x=60,z=20); K_(G,"lowerarm01.R",EV["trip"]+0.6,x=110)  # hand to mouth
K_(G,"upperarm01.R",E["dito"]["end"],x=60,z=20); rest(G,E["dito"]["end"]+0.5)
# Giulia later rides up past Marco during "mai": she starts at bottom
tgr=E["allenamento"]["start"]
KO(G,tgr-0.05,x=X1+1.6,y=-1.3,z=ZTOP,rz=-70)
KO(G,tgr,x=X0-0.05,y=0,z=0,rz=90)
GS=2.6
KO(G,tgr,y=0.25)
ride(G,tgr,X0-0.05,tgr+(X1-X0)/(GS*V*math.cos(ANG))-0.1,y=0.25,sp=GS)
walk_steps(G,tgr,tgr+(X1-X0)/(GS*V*math.cos(ANG)),0.4,25)
K_(G,"head",E["mai"]["start"],y=0); K_(G,"head",E["mai"]["start"]+0.6,y=60); K_(G,"head",E["mai"]["end"]+1.0,y=60)
tg_off=tgr+(X1-X0)/(GS*V*math.cos(ANG))
KO(G,tg_off+0.4,x=X1+3,z=ZTOP); KO(G,N0-0.5,x=X1+6,z=ZTOP); KO(G,N0-0.4,x=-30,z=0)
# Giulia final: rides up from bottom and trips near Marco at trip2
tr2=EV["trip2"]; tstart=tr2-(XW-0.9-X0)/(V*math.cos(ANG))
KO(G,tstart-0.05,x=-30,z=0,rx=0); KO(G,tstart,x=X0-0.05,y=0,z=0,rz=90)
ride(G,tstart,X0-0.05,tr2)
xg=X0+V*math.cos(ANG)*(tr2-tstart)
KO(G,tr2-0.3,rx=0); KO(G,tr2,rx=55); KO(G,tr2+0.6,rx=0)
for s in "LR": K_(G,"upperleg01."+s,tr2,x=0); K_(G,"upperleg01."+s,tr2+0.6,x=15); K_(G,"lowerleg01."+s,tr2+0.6,x=-105)
K_(G,"spine03",tr2+0.6,x=55); K_(G,"upperarm01.L",tr2+0.6,x=-30,z=-15); K_(G,"upperarm01.R",tr2+0.6,x=30,z=15)
t=tr2
while t<DUR:
    x=min(X1-0.3,xg+V*math.cos(ANG)*(t-tr2)); KO(G,t,x=x,z=zx(x)-(0.42 if t>=tr2+0.6 else 0)); t+=0.5
K_(G,"head",E["benvenuta"]["start"]-0.2,y=0,x=0); K_(G,"head",E["benvenuta"]["start"]+0.2,x=-30,y=-30)
# Signore with newspaper at lower floor (day), later guard with flashlight (night)
KO(S,0,x=X0-2.5,y=-2.2,z=0,rz=-45+180-180)
S.rotation_euler[2]=R(-20); S.keyframe_insert("rotation_euler",index=2,frame=1)
paper=mat("paper",(0.92,0.9,0.85),0.8)
news=box((0,0,0),(0.5,0.02,0.35),paper,"newspaper")
K_(S,"upperarm01.L",0,x=-60,z=-10); K_(S,"upperarm01.R",0,x=60,z=10); K_(S,"lowerarm01.L",0,x=70); K_(S,"lowerarm01.R",0,x=-70)
tn=E["manichino"]["start"]+1.2
K_(S,"upperarm01.L",tn,x=-60); K_(S,"upperarm01.R",tn,x=60); K_(S,"upperarm01.L",tn+0.5,x=-30); K_(S,"upperarm01.R",tn+0.5,x=30)
K_(S,"head",tn,x=0); K_(S,"head",tn+0.5,x=-10,y=-20)
news_t=[(0,(X0-2.5+0.0,-2.2-0.55,1.35)),(tn,(X0-2.5,-2.2-0.55,1.35)),(tn+0.5,(X0-2.5,-2.2-0.5,1.05))]
for t0,p in news_t: news.location=p; news.keyframe_insert("location",frame=F(t0))
news.rotation_euler=(0,0,R(-20)); 
news.hide_render=False; news.keyframe_insert("hide_render",frame=1); news.hide_render=True; news.keyframe_insert("hide_render",frame=F(N0-0.5))
# guard at night: at bottom of escalator with flashlight
KO(S,N0-0.6,x=X0-2.5,y=-2.2); KO(S,N0-0.5,x=X0-1.8,y=-1.0,rz=60)
K_(S,"upperarm01.R",N0-0.5,x=50,z=20); K_(S,"lowerarm01.R",N0-0.5,x=30); K_(S,"upperarm01.L",N0-0.5,x=0,z=-38); K_(S,"lowerarm01.L",N0-0.5,x=-8)
K_(S,"head",N0-0.5,x=-15,y=0)
tgw=E["guardia"]["start"]+0.2
K_(S,"upperarm01.L",tgw,x=0,z=-38)
for j in range(5): K_(S,"upperarm01.L",tgw+0.3+j*0.3,x=0,z=(120 if j%2 else 150))
K_(S,"upperarm01.L",E["guardia"]["end"],x=0,z=-38)
KO(S,N1-0.1,x=X0-1.8); KO(S,N1,x=-30)
# Kid near bottom-left, staring with open mouth
KO(K,0,x=X0-1.0,y=-2.0,z=0,rz=-30)
K_(K,"head",EV["trip"],x=0); K_(K,"head",EV["trip"]+0.3,x=-15,y=-20); K_(K,"jaw",EV["trip"]+0.3,x=14)
K_(K,"upperarm01.R",E["manichino"]["start"],x=0,z=38); K_(K,"upperarm01.R",E["manichino"]["start"]+0.4,x=80,z=0); K_(K,"lowerarm01.R",E["manichino"]["start"]+0.4,x=0)  # points
KO(K,N0-0.5,x=X0-1.0); KO(K,N0-0.4,x=-30)
# Mannequin in shop window lower level (x=-7,y=8.4) head turns (gag)
KO(MN,0,x=-7.0,y=8.3,z=0,rz=0)
K_(MN,"upperarm01.L",0,z=-30); K_(MN,"upperarm01.R",0,z=30)
tm=E["manichino"]["start"]+2.4
K_(MN,"head",tm,y=0); K_(MN,"head",tm+0.25,y=55)
# props at night around Marco (pillow, plant, rug) appear one by one
pillow=sph((XW+0.35,0.3,zx(XW+0.35)+0.08),(0.22,0.15,0.07),mat("pillow",(0.85,0.3,0.35),0.8))
plant=cyl((XW-0.45,-0.32,zx(XW-0.45)+0.15),0.1,0.3,pot); pl=sph((0,0,0.35),(0.25,0.25,0.3),leaf,10); pl.parent=plant
rug=box((XW-0.05,0,zx(XW)+0.012),(0.8,0.7,0.01),stripes("rug",(0.7,0.2,0.15),(0.95,0.8,0.4),18))
for o,tag_off in ((pillow,0.6),(plant,1.6),(rug,2.7)):
    tpop=E["cuscino"]["start"]+tag_off
    s=o.scale.copy(); o.scale=(0,0,0); o.keyframe_insert("scale",frame=1); o.keyframe_insert("scale",frame=F(tpop)-1)
    o.scale=s; o.keyframe_insert("scale",frame=F(tpop)+2)
# lip sync for Marco's line
ln=E["benvenuta"]; pb=PB(M,"jaw"); f0=F(ln["start"])
pb.rotation_euler[0]=0; pb.keyframe_insert("rotation_euler",index=0,frame=f0-1)
for i,e in enumerate(ln["env"]): pb.rotation_euler[0]=R(13*min(1,e*1.3)); pb.keyframe_insert("rotation_euler",index=0,frame=f0+i)
pb.rotation_euler[0]=0; pb.keyframe_insert("rotation_euler",index=0,frame=f0+len(ln["env"])+1)
# ---------- lights: day/night ----------
bpy.ops.object.light_add(type="SUN",rotation=(R(35),R(15),R(40))); sun=bpy.context.object; sun.data.energy=3.0; sun.data.color=(1,0.96,0.88)
bpy.ops.object.light_add(type="AREA",location=(0,-2,11.5)); fillA=bpy.context.object; fillA.data.size=14; fillA.data.energy=400
world=bpy.data.worlds.new("W"); sc.world=world; world.use_nodes=True
bg=world.node_tree.nodes["Background"]; bg.inputs[0].default_value=(0.5,0.7,0.95,1); bg.inputs[1].default_value=0.9
bpy.ops.object.light_add(type="AREA",location=(0,0,11.0)); moon=bpy.context.object; moon.data.size=10; moon.data.color=(0.45,0.55,1.0); moon.data.energy=0
bpy.ops.object.light_add(type="SPOT",location=(0,0,0)); torch=bpy.context.object; torch.data.energy=0; torch.data.spot_size=R(25); torch.data.color=(1,0.95,0.8)
def kl(obj,path,vals):
    for t,v in vals:
        setattr(obj,path,v); obj.keyframe_insert(path,frame=F(t))
day_night=lambda dv,nv: [(0,dv),(N0-0.05,dv),(N0,nv),(N1-0.05,nv),(N1,dv)]
kl(sun.data,"energy",day_night(3.0,0.0)); kl(fillA.data,"energy",day_night(400,0)); kl(moon.data,"energy",day_night(0,250))
for (t,v) in day_night(0.9,0.06): bg.inputs[1].default_value=v; bg.inputs[1].keyframe_insert("default_value",frame=F(t))
for (t,v) in day_night(6,0.0): bulb.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value=v; bulb.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].keyframe_insert("default_value",frame=F(t))
for s_ in signs:
    m=s_.data.materials[0]; inp=m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    for (t,v) in day_night(3,0.3): inp.default_value=v; inp.keyframe_insert("default_value",frame=F(t))
# flashlight follows guard aiming up escalator to Marco
torch.location=(X0-1.6,-0.8,1.3)
d=(Vector((XW,0,zx(XW)+1.2))-torch.location); torch.rotation_euler=d.to_track_quat("-Z","Y").to_euler()
kl(torch.data,"energy",day_night(0,400))
# ---------- cameras ----------
def fcurves(obj):
    ad=obj.animation_data
    if not ad or not ad.action: return []
    act=ad.action
    if hasattr(act,"fcurves") and len(getattr(act,"fcurves",[]))>0: return list(act.fcurves)
    out=[]
    for layer in getattr(act,"layers",[]):
        for strip in layer.strips:
            for cb in strip.channelbags: out+=list(cb.fcurves)
    return out

def cam(name,loc,look,lens):
    bpy.ops.object.camera_add(location=loc); c=bpy.context.object; c.name=name; c.data.lens=lens; c.data.sensor_fit="VERTICAL"
    d=Vector(look)-Vector(loc); c.rotation_euler=d.to_track_quat("-Z","Y").to_euler(); return c
Z=lambda x: zx(x)
xt=xtrip
C={
 "wideHigh":cam("wideHigh",(-9,-9,9),(-2,0,1.5),24),
 "lowUp":cam("lowUp",(X0+0.2,-1.6,0.4),(X0+1.8,0,Z(X0+1.8)+1.6),22),
 "side":cam("side",(xt-0.2,-4.5,Z(xt)+1.4),(xt+0.3,0,Z(xt)+0.9),30),
 "giulia":cam("giulia",(X1+0.3,-2.6,ZTOP+1.6),(X1+1.6,-1.3,ZTOP+1.55),45),
 "kid":cam("kid",(X0-1.6,-3.6,1.0),(X0-1.0,-2.0,0.9),45),
 "news":cam("news",(X0-2.0,-4.4,1.5),(X0-2.5,-2.2,1.45),45),
 "mann":cam("mann",(-7.3,6.2,1.55),(-7.0,8.3,1.5),45),
 "top":cam("top",(xt+1.2,-0.25,Z(xt+1.2)+4.2),(xt+1.2,0,Z(xt+1.2)),28),
 "fingerLow":cam("fingerLow",(xt+1.9,-1.5,Z(xt+1.9)+0.2),(xt+2.2,0,Z(xt+2.2)+1.4),24),
 "sideW":cam("sideW",(0.0,-6.5,3.0),(0.3,0,2.2),26),
 "frontW":cam("frontW",(XW-2.6,-0.9,Z(XW-2.6)+1.5),(XW,0,Z(XW)+1.4),32),
 "night":cam("night",(-7,-8,7),(0,0,2),26),
 "nightTop":cam("nightTop",(XW,-0.3,Z(XW)+4.5),(XW,0,Z(XW)),26),
 "guard":cam("guard",(X0-3.8,-3.4,1.6),(X0-1.8,-1.0,1.5),35),
 "end":cam("end",(XW+0.3,-2.0,Z(XW)+2.3),(XW-0.4,0,Z(XW)+1.1),28),
 "endWide":cam("endWide",(X0-2.5,-4.5,2.0),(XW,0,Z(XW)+1.0),30),
}
def mx(t):
    if t<tsale-0.2: return -8.0+(X0-0.05+8.0)*max(0,t)/(tsale-0.2)
    if t<ts+1.4: return min(X1-0.2, X0-0.05+V*math.cos(ANG)*(t-tsale)) if t<ts else xs
    if t<ts+3.2: return xs+(XW-xs)*(t-ts-1.4)/1.8
    return XW
def track(c,off,look_off):
    c.rotation_euler=Vector(look_off).__sub__(Vector(off)).to_track_quat("-Z","Y").to_euler()
    t=0
    while t<=DUR:
        x=mx(t); c.location=(x+off[0],off[1],zx(x)+off[2]); c.keyframe_insert("location",frame=F(t)); t+=0.5
track(C["side"],(0.3,-4.2,1.3),(0.3,0,0.8))
track(C["top"],(0.1,-0.3,4.0),(0.1,0,0))
track(C["fingerLow"],(1.3,-0.3,0.9),(0,0,1.0))
track(C["lowUp"],(2.0,-0.35,1.9),(0,0,1.3))
for n in ("side","top","fingerLow","lowUp"):
    ad=C[n].animation_data
    for fc in (fcurves(C[n]) if 'fcurves' in globals() else []):
        for kp in fc.keyframe_points: kp.interpolation="LINEAR"
shots=[(0,"wideHigh"),(E["sale"]["start"]-0.2,"lowUp"),(E["succede"]["start"]-0.2,"side"),(E["visto"]["start"]-0.3,"giulia"),
 (E["manichino"]["start"],"kid"),(E["manichino"]["start"]+1.2,"news"),(E["manichino"]["start"]+2.3,"mann"),
 (E["primo"]["start"]-0.2,"top"),(E["dito"]["start"]+0.5,"fingerLow"),(E["secondo"]["start"]-0.1,"sideW"),
 (E["allenamento"]["start"]+0.3,"frontW"),(E["mai"]["start"]+0.2,"sideW"),(N0,"night"),(E["guardia"]["start"],"guard"),(E["guardia"]["start"]+1.4,"frontW"),
 (E["casa"]["start"]-0.2,"night"),(E["cuscino"]["start"]-0.2,"nightTop"),(N1,"sideW"),(E["benvenuta"]["start"]-0.5,"end"),(E["fine"]["start"],"endWide")]
for t,n in shots:
    mk=sc.timeline_markers.new(n,frame=F(t)); mk.camera=C[n]
sc.camera=C["wideHigh"]
# slow push on endWide & wideHigh
for n,dv in (("wideHigh",Vector((1.5,1.5,-1.5))),("endWide",Vector((-0.8,-1.2,0.3)))):
    c=C[n]; c.keyframe_insert("location",frame=1); c.location+=dv; c.keyframe_insert("location",frame=NF)
# make character location curves linear (smooth riding)
for rig in ALL:
    for fc in fcurves(rig):
        if fc.data_path=="location":
            for kp in fc.keyframe_points: kp.interpolation="LINEAR"
# ================= HQ (GPU) =================
# Activado con --hq. Opcional: --cycles (más realista, más lento).
HQ="--hq" in sys.argv; CYC="--cycles" in sys.argv
def arg(n,d):
    return type(d)(sys.argv[sys.argv.index(n)+1]) if n in sys.argv else d
if HQ:
    sc.render.resolution_x=1080; sc.render.resolution_y=1920; sc.render.resolution_percentage=arg("--pct",100)
    sc.view_settings.view_transform="AgX"; sc.view_settings.look="AgX - Medium High Contrast"; sc.view_settings.exposure=arg("--exp",0.0)
    # luz ambiente HDRI (interior) mezclada con el color del cielo de la escena
    import os
    hdr=os.path.join(bpy.utils.system_resource("DATAFILES"),"studiolights","world","interior.exr")
    nt=world.node_tree; env=nt.nodes.new("ShaderNodeTexEnvironment"); env.image=bpy.data.images.load(hdr)
    mapn=nt.nodes.new("ShaderNodeMapping"); tco=nt.nodes.new("ShaderNodeTexCoord")
    nt.links.new(tco.outputs["Generated"],mapn.inputs["Vector"]); nt.links.new(mapn.outputs["Vector"],env.inputs["Vector"])
    sky=tuple(bg.inputs["Color"].default_value)
    lp=nt.nodes.new("ShaderNodeLightPath"); mx_=nt.nodes.new("ShaderNodeMix"); mx_.data_type="RGBA"
    nt.links.new(lp.outputs["Is Camera Ray"],mx_.inputs[0]); nt.links.new(env.outputs["Color"],mx_.inputs[6]); mx_.inputs[7].default_value=sky
    nt.links.new(mx_.outputs[2],bg.inputs["Color"])  # la cámara ve el cielo, la luz viene del HDRI
    # suelo tipo mármol pulido, paredes con relieve, metal cepillado
    def add_noise(m,scale,amt,bump=0.0,rough=None):
        nt2=m.node_tree; b=nt2.nodes["Principled BSDF"]
        nz=nt2.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value=scale; nz.inputs["Detail"].default_value=8
        tc2=nt2.nodes.new("ShaderNodeTexCoord"); nt2.links.new(tc2.outputs["Object"],nz.inputs["Vector"])
        src=b.inputs["Base Color"].links[0].from_socket if b.inputs["Base Color"].is_linked else None
        mix=nt2.nodes.new("ShaderNodeMix"); mix.data_type="RGBA"; mix.blend_type="MULTIPLY"; mix.inputs[0].default_value=amt
        if src: nt2.links.new(src,mix.inputs[6])
        else: mix.inputs[6].default_value=b.inputs["Base Color"].default_value
        nt2.links.new(nz.outputs["Color"],mix.inputs[7]); nt2.links.new(mix.outputs[2],b.inputs["Base Color"])
        if bump:
            bp=nt2.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value=bump
            nt2.links.new(nz.outputs["Fac"],bp.inputs["Height"]); nt2.links.new(bp.outputs["Normal"],b.inputs["Normal"])
        if rough is not None: b.inputs["Roughness"].default_value=rough
    for m in bpy.data.materials:
        if m.name.startswith("floor"): add_noise(m,3.0,0.35,0.02,0.12)
        elif m.name in ("wall","ceil"): add_noise(m,40.0,0.15,0.08)
        elif m.name in ("alum","col"): add_noise(m,200.0,0.1,0.02)
    # piel: un poco de subsurface (luz que atraviesa)
    for m in bpy.data.materials:
        if m.node_tree:
            for n in m.node_tree.nodes:
                if n.type=="BSDF_PRINCIPLED" and "skin" in m.name.lower():
                    try: n.inputs["Subsurface Weight"].default_value=max(n.inputs["Subsurface Weight"].default_value,0.15)
                    except: pass
    # luces más suaves
    sun.data.angle=R(3); fillA.data.energy*=1.0
    # desenfoque de fondo en los planos cercanos
    head_rig=M
    for n,c in C.items():
        lens=c.data.lens
        if lens>=30 or n in ("lowUp","fingerLow","end","frontW"):
            c.data.dof.use_dof=True; c.data.dof.focus_object=head_rig; 
            c.data.dof.aperture_fstop=2.0 if lens>=40 else 2.8
            who={"kid":K,"news":S,"mann":MN,"giulia":G,"guard":S}.get(n)
            if who: c.data.dof.focus_object=who
            if c.data.dof.focus_object and c.data.dof.focus_object.type=="ARMATURE": c.data.dof.focus_subtarget="head"
    sc.render.use_motion_blur="--mb" in sys.argv; sc.render.motion_blur_shutter=0.4
    if CYC:
        sc.render.engine="CYCLES"; sc.cycles.samples=arg("--samples",96); sc.cycles.use_denoising=True
        try: sc.cycles.denoiser="OPTIX"
        except: pass
        sc.cycles.max_bounces=6; sc.cycles.caustics_reflective=False; sc.cycles.caustics_refractive=False
        pr=bpy.context.preferences.addons["cycles"].preferences
        for dt in ("OPTIX","CUDA"):
            try:
                pr.compute_device_type=dt; pr.get_devices()
                if any(d.type==dt for d in pr.devices): break
            except: pass
        for d in pr.devices: d.use=(d.type!="CPU")
        sc.cycles.device="GPU" if any(d.use for d in pr.devices) else "CPU"; print("CYCLES DEVICE",pr.compute_device_type,sc.cycles.device,flush=True)
    else:
        sc.render.engine="BLENDER_EEVEE_NEXT" if "BLENDER_EEVEE_NEXT" in [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties["engine"].enum_items] else "BLENDER_EEVEE"
        sc.eevee.taa_render_samples=arg("--samples",64)
        for k,v in (("use_raytracing","--nort" not in sys.argv),("ray_tracing_method","SCREEN"),("use_shadows",True),("shadow_ray_count",2),("shadow_step_count",8),("fast_gi_method","GLOBAL_ILLUMINATION"),("use_fast_gi",True)):
            try: setattr(sc.eevee,k,v)
            except Exception as ex: print("skip",k,ex)
    # bloom suave para luces y letreros
    if "--nobloom" in sys.argv: pass
    else:
      try:
        tree=bpy.data.node_groups.new("Comp","CompositorNodeTree"); sc.compositing_node_group=tree
        rl=tree.nodes.new("CompositorNodeRLayers"); out=tree.nodes.new("NodeGroupOutput")
        tree.interface.new_socket("Image",in_out="OUTPUT",socket_type="NodeSocketColor")
        gl=tree.nodes.new("CompositorNodeGlare")
        for k,v in (("glare_type","FOG_GLOW"),("quality","MEDIUM")):
            try: setattr(gl,k,v)
            except: pass
        for k,v in (("Type","Fog Glow"),("Threshold",1.0),("Strength",0.12),("Size",0.6)):
            if k in gl.inputs:
                try: gl.inputs[k].default_value=v
                except Exception as ex: print("glare",k,ex)
        tree.links.new(rl.outputs["Image"],gl.inputs["Image"]); tree.links.new(gl.outputs["Image"],out.inputs[0])
      except Exception as ex: print("no bloom",ex)
# ===========================================
if "--frames" in sys.argv:
    fr=sys.argv[sys.argv.index("--frames")+1]; out=sys.argv[sys.argv.index("--out")+1]
    if "-" in fr: a,b=map(int,fr.split("-")); frames=range(a,b+1)
    else: frames=[int(x) for x in fr.split(",")]
    for f in frames:
        t0=time.time(); sc.frame_set(f); sc.render.filepath=f"{out}/f{f:04d}.png"; bpy.ops.render.render(write_still=True); print("FRAME",f,round(time.time()-t0,1),flush=True)

import os; os._exit(0)
