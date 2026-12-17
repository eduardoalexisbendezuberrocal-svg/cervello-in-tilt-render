import bpy, addon_utils, importlib, math, sys, time, json, random
from mathutils import Euler, Vector, Matrix
R=math.radians; random.seed(7)
exec(open("/tmp/work/human.py").read().split("t=time.time()")[0])
sc=bpy.context.scene
T=json.load(open("/tmp/w5/timing.json")); FPS=24; DUR=T["dur"]; NF=int(DUR*FPS)
E={l["tag"]:l for l in T["lines"]}; EV=T["ev"]
def F(t): return int(round(t*FPS))+1
def W(tag,word):
    for w,a,b in E[tag]["words"]:
        if w.lower().startswith(word): return a
sc.render.fps=FPS; sc.frame_start=1; sc.frame_end=NF
sc.render.resolution_x=720; sc.render.resolution_y=1280
sc.render.engine="BLENDER_EEVEE"; sc.eevee.taa_render_samples=int(sys.argv[sys.argv.index("--samples")+1]) if "--samples" in sys.argv else 6
try: sc.eevee.use_raytracing=False
except: pass
sc.view_settings.view_transform="Standard"; sc.view_settings.exposure=-0.6
NT=EV["sunset"]   # night from here to the end
MATS={}
def mat(name,col,rough=0.6,metal=0.0,emit=None,es=0):
    if name in MATS: return MATS[name]
    m=bpy.data.materials.new(name); m.use_nodes=True; b=m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value=(*col,1); b.inputs["Roughness"].default_value=rough; b.inputs["Metallic"].default_value=metal
    if emit: b.inputs["Emission Color"].default_value=(*emit,1); b.inputs["Emission Strength"].default_value=es
    MATS[name]=m; return m
def stripes(name,c1,c2,scale=6):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; b=nt.nodes["Principled BSDF"]
    wv=nt.nodes.new("ShaderNodeTexWave"); wv.inputs["Scale"].default_value=scale
    tc=nt.nodes.new("ShaderNodeTexCoord"); nt.links.new(tc.outputs["Object"],wv.inputs["Vector"])
    ramp=nt.nodes.new("ShaderNodeValToRGB"); ramp.color_ramp.interpolation="CONSTANT"
    ramp.color_ramp.elements[0].color=(*c1,1); ramp.color_ramp.elements[1].position=0.5; ramp.color_ramp.elements[1].color=(*c2,1)
    nt.links.new(wv.outputs["Fac"],ramp.inputs["Fac"]); nt.links.new(ramp.outputs["Color"],b.inputs["Base Color"]); b.inputs["Roughness"].default_value=0.7
    return m
def tiles(name,c1,c2,scale,rough=0.6):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; b=nt.nodes["Principled BSDF"]
    ch=nt.nodes.new("ShaderNodeTexChecker"); ch.inputs["Color1"].default_value=(*c1,1); ch.inputs["Color2"].default_value=(*c2,1); ch.inputs["Scale"].default_value=scale
    tc=nt.nodes.new("ShaderNodeTexCoord"); nt.links.new(tc.outputs["Object"],ch.inputs["Vector"])
    nt.links.new(ch.outputs["Color"],b.inputs["Base Color"]); b.inputs["Roughness"].default_value=rough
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
def keyval(sock,vals):
    for t,v in vals: sock.default_value=v; sock.keyframe_insert("default_value",frame=F(t))
DN=lambda dv,nv: [(0,dv),(NT-0.05,dv),(NT,nv)]
# ---------- shared night-animated materials ----------
bulb=mat("bulb",(1,1,1),0.3,emit=(1,0.82,0.5),es=2)
keyval(bulb.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"],DN(2,9))
winlit=mat("winlit",(0.12,0.14,0.17),0.1,0.3,emit=(1,0.78,0.45),es=0)
keyval(winlit.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"],DN(0,2.5))
lampm=mat("lampm",(1,1,0.95),0.3,emit=(1,0.9,0.7),es=0.5)
keyval(lampm.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"],DN(0.5,12))
# ---------- ground ----------
asph=mat("asphalt",(0.16,0.16,0.17),0.85)
box((0,75,-0.05),(400,250,0.1),asph,"ground")
# ======== LOCATION A: street ========
side=tiles("sidewalk",(0.72,0.7,0.66),(0.64,0.62,0.58),1.5,0.8)
for y in (-5.75,5.75): box((0,y,0.075),(90,4.5,0.15),side,"sidewalk")
curb=mat("curb",(0.8,0.8,0.78),0.7)
for y in (-3.5,3.5): box((0,y,0.08),(90,0.18,0.17),curb)
white=mat("paint",(0.92,0.92,0.9),0.6)
for x in range(-44,45,4): box((x,0,0.002),(2.0,0.15,0.01),white)
for k in range(7): box((7.5,-3+k*1.0,0.003),(2.6,0.5,0.01),white)
palette=[(0.93,0.75,0.55),(0.85,0.55,0.45),(0.95,0.85,0.65),(0.75,0.6,0.5),(0.9,0.68,0.42),(0.8,0.78,0.7),(0.88,0.5,0.38)]
awc=[(0.85,0.15,0.15),(0.1,0.45,0.3),(0.15,0.35,0.7),(0.95,0.65,0.1),(0.6,0.2,0.5),(0.1,0.55,0.6)]
glass=mat("shopglass",(0.08,0.1,0.12),0.05,0.3)
frame_m=mat("frame",(0.25,0.22,0.2),0.5)
signs=[]
for sgn in (-1,1):
    yb=sgn*8.0
    for i,x in enumerate(range(-42,43,6)):
        h=random.choice([9,10.5,12,13.5]); c=palette[(i*3+(sgn>0))%len(palette)]
        box((x,yb+sgn*1.5,h/2),(6.02,3,h),mat(f"fac{sgn}{i}",c,0.85))
        # shop front
        box((x,yb-sgn*0.02,1.5),(4.6,0.1,2.8),glass)
        box((x,yb-sgn*0.05,3.05),(5.2,0.12,0.5),frame_m)
        sg=box((x,yb-sgn*0.12,3.05),(2.6,0.05,0.32),mat(f"sign{i%4}",(1,1,1),0.4,emit=[(1,0.9,0.6),(0.6,0.9,1),(1,0.6,0.6),(0.7,1,0.7)][i%4],es=1.5))
        box((x,yb-sgn*0.6,2.75),(5.0,1.2,0.06),stripes(f"awn{sgn}{i}",awc[(i+(sgn>0)*2)%6],(0.97,0.96,0.92),5),rot=(sgn*R(22),0,0))
        # upper windows (some lit at night)
        for fl in range(1,int(h/3)):
            for wx in (-1.6,0,1.6):
                m=winlit if random.random()<0.55 else glass
                box((x+wx,yb-sgn*0.02,1.6+fl*3.0),(0.9,0.08,1.4),m)
                box((x+wx,yb-sgn*0.15,1.6+fl*3.0-0.75),(1.1,0.25,0.08),curb)
# lamp posts
pole=mat("pole",(0.12,0.13,0.12),0.4,0.7)
lamps=[]
for x in (-30,-18,-6.5,6.5,18,30):
    for y in (-3.9,3.9):
        cyl((x,y,2.5),0.07,5.0,pole,12); sph((x,y,5.05),(0.28,0.28,0.22),lampm,12); lamps.append((x,y,4.9))
# string lights across the street (zig-zag)
for x0 in (-9,-3,3,9):
    for j in range(17):
        u=j/16; y=-7.4+14.8*u; z=6.2-1.3*math.sin(math.pi*u); x=x0+1.5*u
        sph((x,y,z),(0.1,0.1,0.1),bulb,8)
# trees in planters
pot=mat("pot",(0.55,0.33,0.2),0.7); leaf=mat("leaf",(0.2,0.45,0.18),0.8); trunk=mat("trunk",(0.3,0.2,0.12),0.8)
for x,y in [(-12,-6.8),(-3.5,6.8),(5.5,-6.9),(12,6.8),(-18,6.8),(18,-6.8)]:
    cyl((x,y,0.45),0.45,0.6,pot); cyl((x,y,1.6),0.08,2.0,trunk,10); sph((x,y,3.0),(1.1,1.1,1.3),leaf,12)
# bench
wood=mat("wood",(0.5,0.32,0.18),0.7)
box((-6,-7.0,0.6),(1.8,0.5,0.08),wood); box((-6,-7.25,0.95),(1.8,0.06,0.5),wood)
# ======== LOCATION B: roundabout / piazza at (0,80) ========
BC=Vector((0,80,0))
grass=mat("grass",(0.18,0.38,0.14),0.9)
cyl((0,80,0.15),4.6,0.3,curb,48); cyl((0,80,0.2),4.4,0.32,grass,48)
cyl((0,80,0.6),1.8,0.5,mat("stone",(0.75,0.72,0.66),0.6),32)
water=mat("water",(0.2,0.45,0.7),0.05,0,emit=(0.3,0.6,1),es=0.6)
cyl((0,80,0.86),1.6,0.05,water,32); cyl((0,80,1.4),0.18,1.2,mat("stone",(0.75,0.72,0.66)),16); sph((0,80,2.1),(0.45,0.45,0.6),water,16)
for k in range(10):
    a=k/10*2*math.pi; r=17+random.uniform(-1,1); h=random.choice([8,10,12,14])
    o=box((r*math.cos(a),80+r*math.sin(a),h/2),(6,4,h),mat(f"bfac{k%5}",palette[k%7],0.85),rot=(0,0,a+math.pi/2))
    for fl in range(0,int(h/3)):
        for wx in (-1.8,0,1.8):
            p=Vector((wx,-2.02,1.8+fl*3.0)); p.rotate(Euler((0,0,a+math.pi/2))); p+=Vector((r*math.cos(a),80+r*math.sin(a),0))
            box(tuple(p),(1.0,0.08,1.4),winlit if random.random()<0.7 else glass,rot=(0,0,a+math.pi/2))
for k in range(8):
    a=k/8*2*math.pi+0.2; x,y=11*math.cos(a),80+11*math.sin(a)
    cyl((x,y,2.5),0.07,5.0,pole,12); sph((x,y,5.05),(0.28,0.28,0.22),lampm,12)
for k in range(24):
    a=k/24*2*math.pi; box((9.5*math.cos(a),80+9.5*math.sin(a),0.003),(1.2,0.15,0.01),white,rot=(0,0,a+math.pi/2))
# ======== LOCATION C: bridge at (0,-80) ========
BY=-80
watm=mat("river",(0.02,0.05,0.09),0.08,0.2)
box((0,BY,-4),(200,60,0.1),watm,"river")
box((0,BY,0),(70,8,0.6),mat("deck",(0.55,0.52,0.48),0.8))
for x in range(-30,31,15): box((x,BY,-2),(1.6,6,4),mat("deck",(0.55,0.52,0.48)))
for y in (BY-3.9,BY+3.9):
    box((0,y,0.85),(70,0.15,0.1),pole)
    for x in range(-34,35,1): box((x,y,0.55),(0.05,0.05,0.6),pole)
    for x in range(-30,31,10): cyl((x,y,2.5),0.07,5.0,pole,12); sph((x,y,5.05),(0.28,0.28,0.22),lampm,12)
for k in range(30):   # distant city across river
    x=-90+k*6+random.uniform(-1,1); h=random.uniform(8,26)
    box((x,BY+45,h/2),(5,4,h),mat("farb",(0.08,0.08,0.1),0.9))
    for fl in range(int(h/3)):
        if random.random()<0.6: box((x+random.uniform(-1.5,1.5),BY+42.9,1.5+fl*3),(0.8,0.1,1.0),winlit)
# ---------- taxi ----------
bpy.ops.object.empty_add(location=(0,0,0)); taxi=bpy.context.object; taxi.name="TAXI"
yel=mat("taxiyel",(0.95,0.7,0.05),0.35,0.3); blk=mat("tire",(0.03,0.03,0.03),0.7); chrome=mat("chrome",(0.8,0.8,0.82),0.2,1.0)
parts=[box((0,0,0.62),(4.4,1.8,0.66),yel), box((1.6,0,0.98),(1.2,1.76,0.06),yel), box((-1.75,0,0.98),(0.9,1.76,0.06),yel),
       box((-0.35,0,1.53),(1.95,1.62,0.07),yel)]
for x in (0.6,-1.3):
    for y in (0.78,-0.78): parts.append(box((x,y,1.25),(0.08,0.06,0.5),yel))
for y in (0.78,-0.78): parts.append(box((-0.35,y,1.25),(0.06,0.06,0.5),yel))
parts.append(box((-0.35,0,1.66),(0.7,0.3,0.2),mat("taxisign",(1,1,1),0.4,emit=(1,0.95,0.7),es=2)))
for x in (1.35,-1.35):
    for y in (0.85,-0.85): parts.append(cyl((x,y,0.34),0.34,0.24,blk,20,rot=(R(90),0,0)))
for y in (0.6,-0.6):
    parts.append(box((2.2,y,0.72),(0.04,0.35,0.15),mat("head",(1,1,0.9),0.2,emit=(1,0.95,0.8),es=4)))
    parts.append(box((-2.2,y,0.72),(0.04,0.3,0.12),mat("tail",(0.8,0.05,0.05),0.3,emit=(1,0.1,0.05),es=3)))
parts.append(box((0,0,0.35),(4.45,1.85,0.06),chrome))
bpy.ops.object.text_add(location=(-0.35,-0.16,1.66),rotation=(R(90),0,0)); tx=bpy.context.object; tx.data.body="TAXI"; tx.data.size=0.16; tx.data.align_x="CENTER"; tx.data.align_y="CENTER"; tx.data.extrude=0.01
tx.data.materials.append(mat("txt",(0.05,0.05,0.05),0.5)); parts.append(tx)
bpy.ops.object.text_add(location=(-0.35,0.16,1.66),rotation=(R(90),0,R(180))); tx2=bpy.context.object; tx2.data.body="TAXI"; tx2.data.size=0.16; tx2.data.align_x="CENTER"; tx2.data.align_y="CENTER"; tx2.data.extrude=0.01; tx2.data.materials.append(MATS["txt"]); parts.append(tx2)
seat=mat("seat",(0.12,0.1,0.1),0.8)
parts.append(box((-0.8,0,0.98),(0.5,1.6,0.06),seat))
for p in parts: p.parent=taxi
for y in (0.6,-0.6):
    bpy.ops.object.light_add(type="SPOT",location=(2.3,y,0.75)); hl=bpy.context.object; hl.parent=taxi; hl.rotation_euler=(0,R(95),0); hl.data.spot_size=R(50); hl.data.color=(1,0.95,0.85)
    keyval_l=[(0,0),(NT-0.05,0),(NT,300)]
    for t,v in keyval_l: hl.data.energy=v; hl.data.keyframe_insert("energy",frame=F(t))
# taxi path
cx=0.75
t_in0=EV["taxi_in"]-1.5; t_stop=EV["taxi_stop"]; t_go=EV["taxi_go"]
t_c=E["citta"]["start"]; t_pz=W("citta","piazza"); t_pt=W("citta","ponte"); t_rt=W("citta","rotonda"); t_dopo=E["dopo"]["start"]-0.3
def car(t):
    if t<t_in0: return (-60,-1.8,0)
    if t<t_stop: u=(t-t_in0)/(t_stop-t_in0); return (cx-45*(1-u)**2,-1.8,0)
    if t<t_go: return (cx,-1.8,0)
    if t<t_c-0.2: u=(t-t_go); return (cx+6*u*u+2*u,-1.8,0)
    if t<t_pz-0.1: return (-20+9*(t-t_c),-1.8,0)
    if t<t_pt-0.1:
        th=-1.2+1.3*(t-t_pz); return (7*math.cos(th),80+7*math.sin(th),th+math.pi/2)
    if t<t_rt-0.1: return (-14+12*(t-t_pt),BY-1.8,0)
    if t<t_dopo:
        th=0.5+3.2*(t-t_rt); return (7*math.cos(th),80+7*math.sin(th),th+math.pi/2)
    return (cx+3.5,1.8,math.pi)
for f in range(1,NF+2):
    x,y,rz=car((f-1)/FPS); taxi.location=(x,y,0); taxi.rotation_euler=(0,0,rz)
    taxi.keyframe_insert("location",frame=f); taxi.keyframe_insert("rotation_euler",frame=f)
# ---------- characters ----------
RACE={"asian":0.05,"caucasian":0.9,"african":0.05}
marco,M=make("Marco",1.0,0.40,0.55,0.55,0.78,RACE,"young_caucasian_male/young_caucasian_male.mhmat","short02/short02.mhclo","eyebrow001/eyebrow001.mhclo",["male_casualsuit03/male_casualsuit03.mhclo"],"shoes02/shoes02.mhclo",0,0)
giulia,G=make("Giulia",0.0,0.38,0.5,0.45,0.75,RACE,"young_caucasian_female/young_caucasian_female.mhmat","ponytail01/ponytail01.mhclo","eyebrow010/eyebrow010.mhclo",["female_casualsuit01/female_casualsuit01.mhclo"],"shoes04/shoes04.mhclo",0,0)
chiara,C_=make("Chiara",0.0,0.36,0.45,0.45,0.72,{"asian":0.05,"caucasian":0.85,"african":0.1},"young_caucasian_female2/young_caucasian_female2.mhmat","bob01/bob01.mhclo","eyebrow010/eyebrow010.mhclo",["female_casualsuit02/female_casualsuit02.mhclo"],"shoes05/shoes05.mhclo",0,0)
tass,TX=make("Tassista",1.0,0.75,0.7,0.5,0.7,{"asian":0.0,"caucasian":0.95,"african":0.05},"old_caucasian_male/old_caucasian_male.mhmat","short04/short04.mhclo","eyebrow005/eyebrow005.mhclo",["male_worksuit01/male_worksuit01.mhclo","fedora01/fedora01.mhclo"],"shoes01/shoes01.mhclo",0,0)
sig,S=make("Signore",1.0,0.6,0.6,0.5,0.7,{"asian":0.1,"caucasian":0.8,"african":0.1},"middleage_caucasian_male/middleage_caucasian_male.mhmat","short03/short03.mhclo","eyebrow002/eyebrow002.mhclo",["male_casualsuit06/male_casualsuit06.mhclo"],"shoes03/shoes03.mhclo",0,0)
for o in bpy.data.objects:
    for m in o.modifiers:
        if m.type=="SUBSURF": m.render_levels=0
def PB(rig,b):
    pb=rig.pose.bones[b]; pb.rotation_mode="XYZ"; return pb
def K_(rig,b,t,x=None,y=None,z=None):
    pb=PB(rig,b)
    for i,v in enumerate((x,y,z)):
        if v is not None: pb.rotation_euler[i]=R(v); pb.keyframe_insert("rotation_euler",index=i,frame=F(t))
def KO(o,t,x=None,y=None,z=None,rz=None):
    for i,v in enumerate((x,y,z)):
        if v is not None: o.location[i]=v; o.keyframe_insert("location",index=i,frame=F(t))
    if rz is not None: o.rotation_euler[2]=R(rz); o.keyframe_insert("rotation_euler",index=2,frame=F(t))
def JUMP(o,t,old,new):   # teleport between two adjacent frames; old/new=(x,y,z,rz)
    f=F(t)
    for ff,(x,y,z,rz) in ((f-1,old),(f,new)):
        o.location=(x,y,z); o.rotation_euler=(0,0,R(rz)); o.keyframe_insert("location",frame=ff); o.keyframe_insert("rotation_euler",frame=ff)
def rest(rig,t):
    K_(rig,"upperarm01.L",t,x=0,y=0,z=-38); K_(rig,"upperarm01.R",t,x=0,y=0,z=38); K_(rig,"lowerarm01.L",t,x=-8); K_(rig,"lowerarm01.R",t,x=8)
    for s in "LR": K_(rig,"upperleg01."+s,t,x=0); K_(rig,"lowerleg01."+s,t,x=0)
    K_(rig,"spine03",t,x=0)
ALL=(M,G,C_,TX,S)
for rig in ALL:
    rest(rig,0)
    for b in ("head","neck02","jaw"): K_(rig,b,0,x=0,y=0,z=0)
def walk_steps(rig,t0,t1,step=0.5,amp=25,arms=True):
    n=max(2,int((t1-t0)/step)); dt=(t1-t0)/n
    for k in range(n+1):
        t=t0+k*dt; a=amp if k%2 else -amp
        if k==n: a=0
        K_(rig,"upperleg01.L",t,x=a); K_(rig,"upperleg01.R",t,x=-a)
        K_(rig,"lowerleg01.L",t+dt/2 if k<n else t,x=(-30 if k%2==0 else -5) if k<n else 0); K_(rig,"lowerleg01.R",t+dt/2 if k<n else t,x=(-5 if k%2==0 else -30) if k<n else 0)
        if arms: K_(rig,"upperarm01.L",t,x=-a*0.6,z=-38); K_(rig,"upperarm01.R",t,x=-a*0.6,z=38)
def wave(rig,arm,t0,t1,per=0.3):
    sgn=-1 if arm=="R" else 1; t=t0; j=0
    K_(rig,f"upperarm01.{arm}",t0-0.25,x=0,z=38*(-sgn))
    while t<t1: K_(rig,f"upperarm01.{arm}",t,x=0,z=sgn*(150 if j%2==0 else 118)); K_(rig,f"lowerarm01.{arm}",t,x=sgn*-15); t+=per; j+=1
def sit(rig,t):
    for s in "LR": K_(rig,"upperleg01."+s,t,x=-85); K_(rig,"lowerleg01."+s,t,x=85)
def lips(rig,tag,amp=13):
    ln=E[tag]; pb=PB(rig,"jaw"); f0=F(ln["start"])
    pb.rotation_euler[0]=0; pb.keyframe_insert("rotation_euler",index=0,frame=f0-1)
    for i,e in enumerate(ln["env"]): pb.rotation_euler[0]=R(amp*min(1,e*1.3)); pb.keyframe_insert("rotation_euler",index=0,frame=f0+i)
    pb.rotation_euler[0]=0; pb.keyframe_insert("rotation_euler",index=0,frame=f0+len(ln["env"])+1)
# Child-of constraints (ride in taxi)
def childof(rig,ranges):
    c=rig.constraints.new("CHILD_OF"); c.target=taxi
    c.inverse_matrix=Matrix.Identity(4)
    c.influence=0; c.keyframe_insert("influence",frame=1)
    for a,b in ranges:
        c.influence=0; c.keyframe_insert("influence",frame=F(a)-1); c.influence=1; c.keyframe_insert("influence",frame=F(a))
        c.influence=1; c.keyframe_insert("influence",frame=F(b)-1); c.influence=0; c.keyframe_insert("influence",frame=F(b))
SEATZ=-0.42
MY=-5.2
# ===== MARCO =====
t_turn=E["qualcuno"]["end"]-0.4
KO(M,0,x=-9.0,y=MY,z=0.15,rz=90)
walk_steps(M,0.0,t_turn-0.4,0.5,25)
KO(M,t_turn-0.4,x=0,y=MY,z=0.15,rz=90); KO(M,t_turn+0.2,rz=180)
K_(M,"head",E["qualcuno"]["start"]+0.6,y=0); K_(M,"head",E["qualcuno"]["start"]+1.2,y=-50); K_(M,"head",t_turn+0.2,y=0)
# wave
ta=E["alzi"]["start"]+0.8
wave(M,"R",ta,E["dietro"]["start"]+0.3,0.28)
K_(M,"upperarm01.R",E["dietro"]["start"]+0.6,x=0,z=-150)
K_(M,"head",E["dietro"]["start"]+1.2,y=0); K_(M,"head",E["dietro"]["start"]+1.6,y=70); K_(M,"head",E["amore"]["end"]+0.3,y=70); K_(M,"head",E["aria"]["start"]+0.5,y=0,x=0)
K_(M,"upperarm01.R",E["aria"]["end"],x=0,z=-150)
# primo: hand through hair
tp=W("primo","passala")
K_(M,"upperarm01.R",tp,x=0,z=-150); K_(M,"lowerarm01.R",tp,x=-15)
K_(M,"upperarm01.R",tp+0.5,x=20,z=-125); K_(M,"lowerarm01.R",tp+0.5,x=-120)
K_(M,"head",tp+0.3,x=0); K_(M,"head",tp+0.8,x=-10)
tb=E["bellissimo"]["start"]
K_(M,"head",tb,x=-10,y=0,z=0); K_(M,"head",tb+1.4,x=-25,y=25,z=10); K_(M,"head",tb+2.8,x=-15,y=-20,z=-8)
K_(M,"spine03",tb,x=0); K_(M,"spine03",tb+1.4,x=-8)
K_(M,"upperarm01.R",tb+2.8,x=20,z=-125); K_(M,"lowerarm01.R",tb+2.8,x=-120)
# secondo: both arms
t2=W("secondo","alza")
K_(M,"spine03",t2-0.3,x=0); K_(M,"head",t2-0.3,x=0,y=0,z=0)
K_(M,"upperarm01.R",t2,x=0,z=-150); K_(M,"lowerarm01.R",t2,x=-15)
K_(M,"upperarm01.L",t2-0.1,x=0,z=-38); K_(M,"upperarm01.L",t2+0.4,x=0,z=150); K_(M,"lowerarm01.L",t2+0.4,x=15)
# stretching: bend forward twice with arms up
ts_=E["stretching"]["start"]+0.2
for j,(t,sp) in enumerate([(ts_,0),(ts_+0.8,70),(ts_+1.6,0),(ts_+2.4,70),(ts_+3.2,0)]):
    K_(M,"spine03",t,x=sp); K_(M,"head",t,x=sp*0.2)
K_(M,"upperarm01.R",E["stretching"]["end"],x=0,z=-150); K_(M,"upperarm01.L",E["stretching"]["end"],x=0,z=150)
# terzo: step to curb, hail taxi
t3=E["terzo"]["start"]
rest(M,t3+0.1); K_(M,"head",t3+0.1,x=0,y=0)
KO(M,t3+0.3,y=MY); walk_steps(M,t3+0.3,t3+1.5,0.4,20); KO(M,t3+1.5,y=-4.0)
t3h=W("terzo","chiama")
K_(M,"upperarm01.R",t3h-0.3,x=0,z=38); K_(M,"upperarm01.R",t3h+0.1,x=0,z=-160); K_(M,"lowerarm01.R",t3h+0.1,x=0)
K_(M,"upperarm01.L",t3h-0.2,x=0,z=-38); K_(M,"upperarm01.L",t3h+0.2,x=70,z=10); K_(M,"lowerarm01.L",t3h+0.2,x=-110)
K_(M,"upperarm01.R",E["ferma"]["start"]-0.5,x=0,z=-160); K_(M,"upperarm01.L",E["ferma"]["start"]-0.5,x=70,z=10)
K_(M,"head",EV["taxi_in"],y=-50); K_(M,"head",t_stop,y=0)
rest(M,t_stop+0.3)
# sali: in taxi (rear right seat); local coords
t_in=E["sali"]["start"]-0.15
seatM=(-0.85,-0.42,SEATZ,90)
JUMP(M,t_in,(0,-4.0,0.15,180),seatM)
sit(M,t_in); K_(M,"upperarm01.L",t_in,x=-30,z=-20); K_(M,"upperarm01.R",t_in,x=-30,z=20); K_(M,"lowerarm01.L",t_in,x=-40); K_(M,"lowerarm01.R",t_in,x=40)
for j in range(5): K_(M,"head",t_in+0.4+j*0.6,y=(30 if j%2 else -30))
K_(M,"head",E["dove"]["start"],y=0)
tsg=W("segua","segua")
K_(M,"upperarm01.R",tsg-0.3,x=-30,z=20); K_(M,"upperarm01.R",tsg,x=80,z=0); K_(M,"lowerarm01.R",tsg,x=0); K_(M,"upperarm01.R",tsg+1.5,x=80,z=0)
K_(M,"upperarm01.R",tsg+2.0,x=-30,z=20); K_(M,"lowerarm01.R",tsg+2.0,x=40)
# dizzy in roundabout
for j in range(10): K_(M,"head",t_rt+j*0.35,z=(18 if j%2 else -18),y=0)
childof(M,[(t_in,t_dopo)])
JUMP(M,t_dopo,seatM,(0,MY,0.15,180))
rest(M,t_dopo); K_(M,"head",t_dopo,x=0,y=0,z=0)
# night: tassista waves; Marco waves back happily, then sees he wants money -> runs
tdv=E["davvero"]["start"]+0.3
wave(M,"R",tdv,E["soldi"]["start"]+0.4,0.28)
K_(M,"upperarm01.R",E["soldi"]["start"]+1.2,x=0,z=-140); K_(M,"upperarm01.R",E["soldi"]["end"],x=0,z=38)
trun=E["soldi"]["end"]+0.1
KO(M,trun,x=0,y=MY,rz=180); KO(M,trun+0.3,rz=-90)
KO(M,trun+0.35,x=0); KO(M,DUR,x=-0-4.2*(DUR-trun-0.35))
walk_steps(M,trun+0.35,DUR,0.28,40)
# ===== TASSISTA =====
seatT=(0.25,0.42,SEATZ,90)
KO(TX,0,x=seatT[0],y=seatT[1],z=seatT[2],rz=90)
sit(TX,0); K_(TX,"upperarm01.L",0,x=-55,z=-20); K_(TX,"upperarm01.R",0,x=-55,z=20); K_(TX,"lowerarm01.L",0,x=-30); K_(TX,"lowerarm01.R",0,x=30)
childof(TX,[(0.0001,t_dopo)])
td=E["dove"]["start"]
K_(TX,"head",td-0.4,y=0); K_(TX,"head",td,y=-75); K_(TX,"head",E["dove"]["end"]+0.8,y=-75); K_(TX,"head",E["dove"]["end"]+1.3,y=0)
lips(TX,"dove")
JUMP(TX,t_dopo,seatT,(cx+1.6,4.6,0.15,0))
rest(TX,t_dopo)
wave(TX,"R",E["sorride"]["start"]+0.3,E["soldi"]["start"])
K_(TX,"upperarm01.R",E["soldi"]["start"]+0.4,x=70,z=20); K_(TX,"lowerarm01.R",E["soldi"]["start"]+0.4,x=-20)
K_(TX,"upperarm01.R",DUR,x=70,z=20)
# ===== CHIARA (waves across street) =====
KO(C_,0,x=0.9,y=5.0,z=0.15,rz=0)
wave(C_,"R",E["qualcuno"]["start"]+1.2,E["amore"]["end"]+0.4,0.3)
K_(C_,"upperarm01.R",E["amore"]["end"]+1.0,x=0,z=38); K_(C_,"lowerarm01.R",E["amore"]["end"]+1.0,x=8)
lips(C_,"amore",14)
K_(C_,"head",E["aria"]["start"],y=0); K_(C_,"head",E["aria"]["start"]+0.6,y=0,x=5)
tcp=E["secondo"]["start"]+0.5
K_(C_,"upperarm01.R",tcp,x=0,z=38); K_(C_,"upperarm01.R",tcp+0.4,x=80,z=0); K_(C_,"lowerarm01.R",tcp+0.4,x=0); K_(C_,"upperarm01.R",tcp+2.5,x=80,z=0); K_(C_,"upperarm01.R",tcp+3.0,x=0,z=38)
KO(C_,t_dopo-0.1,x=0.9); KO(C_,t_dopo,x=-120)
# ===== GIULIA (walks behind Marco, crosses to Chiara) =====
tg0=E["alzi"]["start"]; tg1=E["dietro"]["end"]+0.4
KO(G,0,x=-60,y=-6.5,z=0.15,rz=90); KO(G,tg0-0.05,x=-60)
KO(G,tg0,x=-7,y=-6.5,z=0.15,rz=90); KO(G,tg1,x=2.2,y=-6.5)
walk_steps(G,tg0,tg1,0.45,25)
tg2=tg1+0.2; tg3=E["aria"]["end"]+0.4
KO(G,tg2,x=2.2,y=-6.5,rz=150); KO(G,tg3,x=1.9,y=4.7,rz=150); KO(G,tg3+0.3,rz=0)
walk_steps(G,tg2,tg3,0.4,28)
K_(G,"upperarm01.L",E["bellissimo"]["start"],x=0,z=-38); K_(G,"upperarm01.L",E["bellissimo"]["start"]+0.4,x=-60,z=-20); K_(G,"lowerarm01.L",E["bellissimo"]["start"]+0.4,x=-110)
K_(G,"upperarm01.L",E["bellissimo"]["end"]+1.0,x=-60,z=-20); rest(G,E["bellissimo"]["end"]+1.5)
KO(G,t_dopo-0.1,x=1.9); KO(G,t_dopo,x=-125)
# ===== SIGNORE (bystander near sidewalk) =====
KO(S,0,x=4.2,y=-6.8,z=0.15,rz=-90)
K_(S,"head",0,y=0); K_(S,"head",E["aria"]["start"]+1.2,y=0); K_(S,"head",E["aria"]["start"]+1.6,y=-30,x=10)
K_(S,"upperarm01.L",0,x=0,z=-38)
K_(S,"head",E["stretching"]["start"],y=-30); K_(S,"head",E["stretching"]["start"]+0.6,y=-30,x=-10)
KO(S,t_dopo-0.1,x=4.2); KO(S,t_dopo,x=-130)
# make location/rotation curves linear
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
for o in (M,G,C_,TX,S,taxi):
    for fc in fcurves(o):
        if fc.data_path in ("location","rotation_euler") or "influence" in fc.data_path:
            for kp in fc.keyframe_points: kp.interpolation="CONSTANT" if "influence" in fc.data_path else "LINEAR"
# ---------- sky with clouds + lights ----------
world=bpy.data.worlds.new("W"); sc.world=world; world.use_nodes=True; nt=world.node_tree
bg=nt.nodes["Background"]
tc=nt.nodes.new("ShaderNodeTexCoord"); sepz=nt.nodes.new("ShaderNodeSeparateXYZ"); nt.links.new(tc.outputs["Generated"],sepz.inputs[0])
grad=nt.nodes.new("ShaderNodeValToRGB"); grad.color_ramp.elements[0].position=0.0; grad.color_ramp.elements[0].color=(0.75,0.85,0.95,1); grad.color_ramp.elements[1].position=0.5; grad.color_ramp.elements[1].color=(0.25,0.5,0.9,1)
nt.links.new(sepz.outputs["Z"],grad.inputs[0])
mp=nt.nodes.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value=(1,1,3.5); nt.links.new(tc.outputs["Generated"],mp.inputs[0])
nz=nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value=2.2; nz.inputs["Detail"].default_value=6; nt.links.new(mp.outputs[0],nz.inputs[0])
cr=nt.nodes.new("ShaderNodeValToRGB"); cr.color_ramp.elements[0].position=0.5; cr.color_ramp.elements[1].position=0.68; nt.links.new(nz.outputs["Fac"],cr.inputs[0])
hz=nt.nodes.new("ShaderNodeMapRange"); hz.inputs["From Min"].default_value=0.0; hz.inputs["From Max"].default_value=0.12; nt.links.new(sepz.outputs["Z"],hz.inputs[0])
mul=nt.nodes.new("ShaderNodeMath"); mul.operation="MULTIPLY"; nt.links.new(cr.outputs["Color"],mul.inputs[0]); nt.links.new(hz.outputs[0],mul.inputs[1])
mix=nt.nodes.new("ShaderNodeMix"); mix.data_type="RGBA"; nt.links.new(mul.outputs[0],mix.inputs["Factor"]); nt.links.new(grad.outputs["Color"],mix.inputs[6]); mix.inputs[7].default_value=(1,1,1,1)
mix2=nt.nodes.new("ShaderNodeMix"); mix2.data_type="RGBA"; nt.links.new(mix.outputs[2],mix2.inputs[6]); mix2.inputs[7].default_value=(0.03,0.045,0.11,1)
nt.links.new(mix2.outputs[2],bg.inputs[0])
keyval(mix2.inputs["Factor"],DN(0.0,0.93)); keyval(bg.inputs[1],DN(1.0,0.5))
bpy.ops.object.light_add(type="SUN",rotation=(R(40),R(10),R(-30))); sun=bpy.context.object; sun.data.color=(1,0.96,0.88)
for t,v in DN(3.2,0.0): sun.data.energy=v; sun.data.keyframe_insert("energy",frame=F(t))
bpy.ops.object.light_add(type="SUN",rotation=(R(30),R(-20),R(120))); moon=bpy.context.object; moon.data.color=(0.5,0.6,1.0)
for t,v in DN(0.0,1.1): moon.data.energy=v; moon.data.keyframe_insert("energy",frame=F(t))
# point lights under lamps near action (street + roundabout + bridge)
pls=[(x,y,4.6) for x,y,_ in lamps if abs(x)<=19]+[(0,85,4),(-6,76,3)]+[(11*math.cos(k/8*2*math.pi+0.2),80+11*math.sin(k/8*2*math.pi+0.2),4.6) for k in range(0,8,2)]+[(x,BY+3.9,4.6) for x in (-10,0,10)]
for p in pls:
    bpy.ops.object.light_add(type="POINT",location=p); l=bpy.context.object; l.data.color=(1,0.8,0.55); l.data.shadow_soft_size=0.3
    for t,v in DN(0,1200): l.data.energy=v; l.data.keyframe_insert("energy",frame=F(t))
# warm rim for glam shot
bpy.ops.object.light_add(type="AREA",location=(-1.2,-6.8,2.6)); rim=bpy.context.object; rim.data.size=1.0; rim.data.color=(1,0.75,0.45)
d=Vector((0,MY,1.7))-rim.location; rim.rotation_euler=d.to_track_quat("-Z","Y").to_euler()
for t,v in [(0,0),(E["bellissimo"]["start"]-0.05,0),(E["bellissimo"]["start"],250),(E["bellissimo"]["end"]+0.3,250),(E["bellissimo"]["end"]+0.35,0)]: rim.data.energy=v; rim.data.keyframe_insert("energy",frame=F(t))
# ---------- cameras ----------
def cam(name,loc,look,lens,parent=None):
    bpy.ops.object.camera_add(location=loc); c=bpy.context.object; c.name=name; c.data.lens=lens; c.data.sensor_fit="VERTICAL"
    d=Vector(look)-Vector(loc); c.rotation_euler=d.to_track_quat("-Z","Y").to_euler()
    if parent: c.parent=parent
    return c
def mx(t):
    if t<t_turn-0.4: return -9.0+9.0*max(0,t)/(t_turn-0.4)
    return 0.0
CS={}
CS["title"]=cam("title",(-13,-0.5,12),(-5,-5,1),24)
CS["walkLow"]=cam("walkLow",(0,0,0),(0,0,0),22)
CS["chiara"]=cam("chiara",(1.3,2.3,1.6),(0.9,5.0,1.55),45)
CS["marcoCU"]=cam("marcoCU",(0.35,-2.9,1.75),(0,MY,1.7),45)
CS["overChiara"]=cam("overChiara",(1.6,6.6,2.1),(-0.3,MY,1.2),38)
CS["skyHand"]=cam("skyHand",(0.6,-4.3,0.5),(0.0,MY,2.6),18)
CS["signore"]=cam("signore",(2.5,-5.2,1.7),(4.2,-6.8,1.6),45)
CS["topDown"]=cam("topDown",(0.05,MY+0.25,5.3),(0,MY,0),30)
CS["glam"]=cam("glam",(0.45,-3.3,1.6),(0,MY,1.85),55)
CS["watchers"]=cam("watchers",(1.0,1.4,1.6),(1.4,4.8,1.5),35)
CS["wide"]=cam("wide",(1.5,1.5,1.6),(0,MY,1.3),26)
CS["sideM"]=cam("sideM",(3.8,MY+0.6,1.2),(0,MY,1.0),32)
CS["skyHail"]=cam("skyHail",(0.9,-2.6,0.35),(0,-4.0,2.2),18)
CS["roadLow"]=cam("roadLow",(7,-0.6,0.5),(-2,-2.8,1.0),26)
CS["carSide"]=cam("carSide",(cx-0.8,-5.2,1.55),(cx-0.8,-1.8,1.2),35)
CS["windshield"]=cam("windshield",(3.6,0,1.45),(0,0,1.2),38,taxi)
CS["marcoCar"]=cam("marcoCar",(-0.1,-1.7,1.22),(-0.85,-0.42,1.3),28,taxi)
CS["leave"]=cam("leave",(-4,5.0,4.5),(6,-1.8,0.5),24)
CS["nightDrive"]=cam("nightDrive",(-1,6.0,3.3),(-9,-1.8,0.6),24)
CS["piazza"]=cam("piazza",(-9.5,75,0.6),(0,80,2.0),22)
CS["bridge"]=cam("bridge",(-3,BY-22,-2.5),(0,BY,1.0),30)
CS["rotTop"]=cam("rotTop",(0,80.01,34),(0,80,0),30)
CS["dizzy"]=cam("dizzy",(-0.2,-1.6,1.2),(-0.85,-0.42,1.3),26,taxi)
CS["nightWide"]=cam("nightWide",(-8,-0.5,6.5),(0,-5,1.2),24)
CS["tassMed"]=cam("tassMed",(cx+1.2,1.2,1.5),(cx+1.6,4.6,1.5),35)
CS["marcoNight"]=cam("marcoNight",(0.35,-2.9,1.75),(0,MY,1.7),40)
CS["tassCU"]=cam("tassCU",(cx+1.25,2.5,1.8),(cx+1.6,4.6,1.75),45)
CS["endWide"]=cam("endWide",(4,-1.0,1.0),(-3,MY,1.2),24)
# walkLow tracks Marco ahead, low angle against sky
c=CS["walkLow"]; t=0
while t<=t_turn+2:
    x=mx(t); c.location=(x+3.0,MY+0.4,0.45); c.keyframe_insert("location",frame=F(t))
    d=Vector((x,MY,1.6))-c.location; c.rotation_euler=d.to_track_quat("-Z","Y").to_euler(); c.keyframe_insert("rotation_euler",frame=F(t)); t+=0.5
c=CS["title"]; c.keyframe_insert("location",frame=1); c.location+=Vector((3,5,-4)); c.keyframe_insert("location",frame=F(E["cammini"]["start"]))
c=CS["glam"]; c.keyframe_insert("location",frame=F(E["bellissimo"]["start"])); c.location+=Vector((-0.15,-0.4,0)); c.keyframe_insert("location",frame=F(E["bellissimo"]["end"]+0.5))
c=CS["nightWide"]; c.keyframe_insert("location",frame=F(t_dopo)); c.location+=Vector((2,3.5,-2)); c.keyframe_insert("location",frame=F(E["sorride"]["start"]))
c=CS["leave"]; c.keyframe_insert("location",frame=F(t_go)); c.location+=Vector((0,0,-1.5)); c.keyframe_insert("location",frame=F(t_c))
q=E["qualcuno"]; shots=[(0,"title"),(E["cammini"]["start"]-0.2,"walkLow"),(W("qualcuno","qualcuno")-0.05,"chiara"),
 (E["alzi"]["start"]-0.2,"marcoCU"),(E["dietro"]["start"]-0.3,"overChiara"),(E["amore"]["start"]-0.15,"chiara"),
 (E["aria"]["start"]-0.1,"skyHand"),(W("aria","e")-0.1,"signore"),
 (E["primo"]["start"]-0.3,"topDown"),(tp-0.1,"marcoCU"),(E["bellissimo"]["start"]-0.1,"glam"),
 (E["secondo"]["start"]-0.4,"watchers"),(t2-0.2,"wide"),(E["stretching"]["start"]-0.1,"sideM"),(E["stretching"]["start"]+2.3,"topDown"),
 (E["terzo"]["start"]-0.4,"wide"),(t3h-0.2,"skyHail"),(EV["taxi_in"]-0.6,"roadLow"),
 (t_in,"carSide"),(E["dove"]["start"]-0.3,"windshield"),(E["segua"]["start"]-0.1,"marcoCar"),(t_go-0.1,"leave"),
 (t_c-0.2,"nightDrive"),(t_pz-0.1,"piazza"),(t_pt-0.1,"bridge"),(t_rt-0.1,"rotTop"),(E["rotonda"]["start"]+0.9,"dizzy"),
 (t_dopo,"nightWide"),(E["sorride"]["start"]-0.1,"tassMed"),(E["davvero"]["start"]-0.1,"marcoNight"),(E["soldi"]["start"]-0.1,"tassCU"),(E["soldi"]["end"]-0.2,"endWide")]
for t,n in shots:
    mk=sc.timeline_markers.new(n,frame=F(t)); mk.camera=CS[n]
sc.camera=CS["title"]
# ================= HQ (GPU) =================
# --hq activa alta calidad; --cycles usa Cycles; --pct N reduce resolución (pruebas)
HQ="--hq" in sys.argv; CYC="--cycles" in sys.argv
def arg(n,d):
    return type(d)(sys.argv[sys.argv.index(n)+1]) if n in sys.argv else d
if HQ:
    sc.render.resolution_x=1080; sc.render.resolution_y=1920; sc.render.resolution_percentage=arg("--pct",100)
    sc.view_settings.view_transform="AgX"; sc.view_settings.look="AgX - Medium High Contrast"; sc.view_settings.exposure=arg("--exp",0.3)
    # relieve y variación en asfalto, piedra, bordillos, madera
    def add_noise(m,scale,amt,bump=0.0,rough=None):
        nt2=m.node_tree; b=nt2.nodes.get("Principled BSDF")
        if b is None: return
        nz=nt2.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value=scale; nz.inputs["Detail"].default_value=8
        tc2=nt2.nodes.new("ShaderNodeTexCoord"); nt2.links.new(tc2.outputs["Object"],nz.inputs["Vector"])
        src=b.inputs["Base Color"].links[0].from_socket if b.inputs["Base Color"].is_linked else None
        mx_=nt2.nodes.new("ShaderNodeMix"); mx_.data_type="RGBA"; mx_.blend_type="MULTIPLY"; mx_.inputs[0].default_value=amt
        if src: nt2.links.new(src,mx_.inputs[6])
        else: mx_.inputs[6].default_value=b.inputs["Base Color"].default_value
        nt2.links.new(nz.outputs["Color"],mx_.inputs[7]); nt2.links.new(mx_.outputs[2],b.inputs["Base Color"])
        if bump:
            bp=nt2.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value=bump
            nt2.links.new(nz.outputs["Fac"],bp.inputs["Height"]); nt2.links.new(bp.outputs["Normal"],b.inputs["Normal"])
        if rough is not None: b.inputs["Roughness"].default_value=rough
    NOISE={"asphalt":(60,0.35,0.15),"stone":(25,0.3,0.12),"curb":(30,0.25,0.1),"deck":(40,0.25,0.08),"wood":(8,0.3,0.05),"grass":(80,0.4,0.2),"trunk":(30,0.4,0.2),"pole":(150,0.08,0.01),"paint":(300,0.04,0.0)}
    for m in list(bpy.data.materials):
        if m.name in NOISE and m.use_nodes:
            s_,a_,b_=NOISE[m.name]; add_noise(m,s_,a_,b_)
    for m in bpy.data.materials:
        if m.name=="asphalt" and m.use_nodes: m.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value=0.75
        if m.name in ("paint","taxiyel","chrome") and m.use_nodes: m.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value=min(0.25,m.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value)
    for m in bpy.data.materials:
        if m.use_nodes and "skin" in m.name.lower():
            for n in m.node_tree.nodes:
                if n.type=="BSDF_PRINCIPLED":
                    try: n.inputs["Subsurface Weight"].default_value=max(n.inputs["Subsurface Weight"].default_value,0.15)
                    except: pass
    sun.data.angle=R(2); moon.data.angle=R(4)
    # desenfoque de fondo: cada plano enfoca a su personaje
    FOC={"chiara":C_,"marcoCU":M,"glam":M,"marcoNight":M,"sideM":M,"signore":S,"tassMed":TX,"tassCU":TX,"marcoCar":M,"dizzy":M,"overChiara":M,"wide":M,"watchers":G,"windshield":M,"carSide":M,"walkLow":M,"skyHand":M,"skyHail":M}
    for n,c in CS.items():
        who=FOC.get(n)
        if who is None: continue
        c.data.dof.use_dof=True; c.data.dof.focus_object=who
        if who.type=="ARMATURE": c.data.dof.focus_subtarget="head"
        c.data.dof.aperture_fstop=1.8 if c.data.lens>=40 else (2.8 if c.data.lens>=28 else 4.0)
    if CYC:
        sc.render.engine="CYCLES"; sc.cycles.samples=arg("--samples",128); sc.cycles.use_denoising=True
        sc.cycles.max_bounces=6; sc.cycles.caustics_reflective=False; sc.cycles.caustics_refractive=False
        pr=bpy.context.preferences.addons["cycles"].preferences
        for dt in ("OPTIX","CUDA"):
            try:
                pr.compute_device_type=dt; pr.get_devices()
                if any(d.type==dt for d in pr.devices): break
            except: pass
        for d in pr.devices: d.use=(d.type!="CPU")
        sc.cycles.device="GPU" if any(d.use for d in pr.devices) else "CPU"; print("CYCLES DEVICE",pr.compute_device_type,sc.cycles.device,flush=True)
        try: sc.cycles.denoiser="OPTIX" if pr.compute_device_type=="OPTIX" else "OPENIMAGEDENOISE"
        except: pass
    else:
        sc.eevee.taa_render_samples=arg("--samples",64)
        for k,v in (("use_raytracing",True),("ray_tracing_method","SCREEN"),("use_shadows",True),("shadow_ray_count",2),("shadow_step_count",8),("fast_gi_method","GLOBAL_ILLUMINATION"),("use_fast_gi",True),("use_volumetric_shadows",True)):
            try: setattr(sc.eevee,k,v)
            except Exception as ex: print("skip",k,ex)
    if "--nobloom" not in sys.argv:
      try:
        tree=bpy.data.node_groups.new("Comp","CompositorNodeTree"); sc.compositing_node_group=tree
        rl=tree.nodes.new("CompositorNodeRLayers"); out_=tree.nodes.new("NodeGroupOutput")
        tree.interface.new_socket("Image",in_out="OUTPUT",socket_type="NodeSocketColor")
        gl=tree.nodes.new("CompositorNodeGlare")
        for k,v in (("Type","Fog Glow"),("Threshold",1.0),("Strength",0.12),("Size",0.6)):
            if k in gl.inputs:
                try: gl.inputs[k].default_value=v
                except Exception as ex: print("glare",k,ex)
        tree.links.new(rl.outputs["Image"],gl.inputs["Image"]); tree.links.new(gl.outputs["Image"],out_.inputs[0])
      except Exception as ex: print("no bloom",ex)
# ===========================================
if "--save" in sys.argv:
    bpy.ops.wm.save_as_mainfile(filepath=sys.argv[sys.argv.index("--save")+1])
if "--frames" in sys.argv:
    fr=sys.argv[sys.argv.index("--frames")+1]; out=sys.argv[sys.argv.index("--out")+1]
    if "-" in fr: a,b=map(int,fr.split("-")); frames=range(a,b+1)
    else: frames=[int(x) for x in fr.split(",")]
    for f in frames:
        t0=time.time(); sc.frame_set(f); sc.render.filepath=f"{out}/f{f:04d}.png"; bpy.ops.render.render(write_still=True); print("FRAME",f,round(time.time()-t0,1),flush=True)

import os; os._exit(0)
