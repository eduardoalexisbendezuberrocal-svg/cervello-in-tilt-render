# Cervello in Tilt shared scene library. Usage in scene.py:
#   TIMING="/path/timing.json"; exec(open("/path/lib.py").read())
import bpy, addon_utils, importlib, math, sys, time, json, random
from mathutils import Euler, Vector, Matrix
R=math.radians; random.seed(7)
exec(open(HUMAN_PY).read().split("t=time.time()")[0])
sc=bpy.context.scene
T=json.load(open(TIMING)); FPS=24; DUR=T["dur"]; NF=int(DUR*FPS)
E={l["tag"]:l for l in T["lines"]}; EV=T.get("ev",{})
def F(t): return int(round(t*FPS))+1
def W(tag,word):
    for w,a,b in E[tag]["words"]:
        if w.lower().strip('.,!?:"').startswith(word): return a
    return E[tag]["start"]
S_=lambda tag: E[tag]["start"]
E_=lambda tag: E[tag]["end"]
sc.render.fps=FPS; sc.frame_start=1; sc.frame_end=NF
sc.render.resolution_x=720; sc.render.resolution_y=1280
sc.render.engine="BLENDER_EEVEE"; sc.eevee.taa_render_samples=int(sys.argv[sys.argv.index("--samples")+1]) if "--samples" in sys.argv else 6
try: sc.eevee.use_raytracing=False
except: pass
sc.view_settings.view_transform="Standard"; sc.view_settings.exposure=-0.6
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
def glassm(name,col=(0.35,0.45,0.48),alpha=0.08):
    m=bpy.data.materials.new(name); m.use_nodes=True; b=m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value=(*col,1); b.inputs["Roughness"].default_value=0.05; b.inputs["Alpha"].default_value=alpha
    try: m.surface_render_method="BLENDED"
    except: pass
    return m
def text(body,loc,size,m,rot=(R(90),0,0),extrude=0.01):
    bpy.ops.object.text_add(location=loc,rotation=rot); t=bpy.context.object; t.data.body=body; t.data.size=size
    t.data.align_x="CENTER"; t.data.align_y="CENTER"; t.data.extrude=extrude; t.data.materials.append(m); return t
def kanim(o,path,vals,index=-1):
    for t,v in vals:
        setattr(o,path,v) if index<0 else getattr(o,path).__setitem__(index,v)
        o.keyframe_insert(path,index=index,frame=F(t))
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
def linear(objs):
    for o in objs:
        for fc in fcurves(o):
            if fc.data_path in ("location","rotation_euler"):
                for kp in fc.keyframe_points: kp.interpolation="LINEAR"
def cam(name,loc,look,lens,parent=None):
    bpy.ops.object.camera_add(location=loc); c=bpy.context.object; c.name=name; c.data.lens=lens; c.data.sensor_fit="VERTICAL"
    d=Vector(look)-Vector(loc); c.rotation_euler=d.to_track_quat("-Z","Y").to_euler()
    if parent: c.parent=parent
    return c
def aim(c,loc,look,t):
    c.location=loc; d=Vector(look)-Vector(loc); c.rotation_euler=d.to_track_quat("-Z","Y").to_euler()
    c.keyframe_insert("location",frame=F(t)); c.keyframe_insert("rotation_euler",frame=F(t))
def cut(shots,CS):
    for t,n in shots:
        mk=sc.timeline_markers.new(n,frame=F(t)); mk.camera=CS[n]
    sc.camera=CS[shots[0][1]]
# ---------- humans ----------
RACE={"asian":0.05,"caucasian":0.9,"african":0.05}
def human(kind,name):
    P={"marco":(1.0,0.40,0.55,0.55,0.78,RACE,"young_caucasian_male/young_caucasian_male.mhmat","short02/short02.mhclo","eyebrow001/eyebrow001.mhclo",["male_casualsuit03/male_casualsuit03.mhclo"],"shoes02/shoes02.mhclo"),
       "giulia":(0.0,0.38,0.5,0.45,0.75,RACE,"young_caucasian_female/young_caucasian_female.mhmat","ponytail01/ponytail01.mhclo","eyebrow010/eyebrow010.mhclo",["female_casualsuit01/female_casualsuit01.mhclo"],"shoes04/shoes04.mhclo"),
       "chiara":(0.0,0.36,0.45,0.45,0.72,{"asian":0.05,"caucasian":0.85,"african":0.1},"young_caucasian_female2/young_caucasian_female2.mhmat","bob01/bob01.mhclo","eyebrow010/eyebrow010.mhclo",["female_casualsuit02/female_casualsuit02.mhclo"],"shoes05/shoes05.mhclo"),
       "signore":(1.0,0.6,0.6,0.5,0.7,{"asian":0.1,"caucasian":0.8,"african":0.1},"middleage_caucasian_male/middleage_caucasian_male.mhmat","short03/short03.mhclo","eyebrow002/eyebrow002.mhclo",["male_casualsuit06/male_casualsuit06.mhclo"],"shoes03/shoes03.mhclo"),
       "elegante":(1.0,0.82,0.65,0.45,0.7,{"asian":0.0,"caucasian":0.95,"african":0.05},"old_caucasian_male/old_caucasian_male.mhmat","short04/short04.mhclo","eyebrow005/eyebrow005.mhclo",["male_elegantsuit01/male_elegantsuit01.mhclo"],"shoes01/shoes01.mhclo"),
       "operaio":(1.0,0.75,0.7,0.5,0.7,{"asian":0.0,"caucasian":0.95,"african":0.05},"old_caucasian_male/old_caucasian_male.mhmat","short04/short04.mhclo","eyebrow005/eyebrow005.mhclo",["male_worksuit01/male_worksuit01.mhclo","fedora01/fedora01.mhclo"],"shoes01/shoes01.mhclo"),
       "bambino":(1.0,0.12,0.5,0.5,0.5,RACE,"young_caucasian_male/young_caucasian_male.mhmat","short03/short03.mhclo","eyebrow002/eyebrow002.mhclo",["male_casualsuit05/male_casualsuit05.mhclo"],"shoes03/shoes03.mhclo"),
       "nonna":(0.0,0.95,0.6,0.4,0.6,{"asian":0.0,"caucasian":0.95,"african":0.05},"old_caucasian_female/old_caucasian_female.mhmat","bob02/bob02.mhclo","eyebrow010/eyebrow010.mhclo",["female_elegantsuit01/female_elegantsuit01.mhclo"],"shoes04/shoes04.mhclo"),
       "elegantea":(0.0,0.45,0.45,0.5,0.7,RACE,"young_caucasian_female/young_caucasian_female.mhmat","long01/long01.mhclo","eyebrow010/eyebrow010.mhclo",["female_elegantsuit01/female_elegantsuit01.mhclo"],"shoes04/shoes04.mhclo"),
       "bambina":(0.0,0.12,0.5,0.45,0.48,RACE,"young_caucasian_female/young_caucasian_female.mhmat","ponytail01/ponytail01.mhclo","eyebrow010/eyebrow010.mhclo",["female_sportsuit01/female_sportsuit01.mhclo"],"shoes05/shoes05.mhclo"),
       "bambino2":(1.0,0.2,0.5,0.5,0.55,{"asian":0.1,"caucasian":0.5,"african":0.4},"young_african_male/young_african_male.mhmat","afro01/afro01.mhclo","eyebrow001/eyebrow001.mhclo",["male_casualsuit02/male_casualsuit02.mhclo"],"shoes02/shoes02.mhclo"),
       "sportivo":(1.0,0.3,0.45,0.6,0.8,{"asian":0.1,"caucasian":0.3,"african":0.6},"young_african_male/young_african_male.mhmat","short01/short01.mhclo","eyebrow001/eyebrow001.mhclo",["male_casualsuit01/male_casualsuit01.mhclo"],"shoes06/shoes06.mhclo"),
    }[kind]
    bm,rig=make(name,*P,0,0)
    for o in bpy.data.objects:
        for m in o.modifiers:
            if m.type=="SUBSURF": m.render_levels=0
    return rig
def PB(rig,b):
    pb=rig.pose.bones[b]; pb.rotation_mode="XYZ"; return pb
def K_(rig,b,t,x=None,y=None,z=None):
    # arm convention used in scene files: upperarm.L x mirrored (negative=forward); lowerarm flex given as negative.
    # Real rig: upperarm x+ is forward on BOTH sides, lowerarm x+ is flex on both sides -> convert here.
    if x is not None and b=="upperarm01.L": x=-x
    if x is not None and b.startswith("lowerarm01."): x=abs(x)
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
    for s in "LR": K_(rig,"upperleg01."+s,t-0.05,x=0); K_(rig,"lowerleg01."+s,t-0.05,x=0)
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
def init_pose(rigs):
    for rig in rigs:
        rest(rig,0)
        for b in ("head","neck02","jaw"): K_(rig,b,0,x=0,y=0,z=0)
def push(rig,t,arm="R",on=True):   # arm straight forward, palm on door
    if on: K_(rig,f"upperarm01.{arm}",t,x=(75 if arm=="R" else -75),z=0); K_(rig,f"lowerarm01.{arm}",t,x=0)
    else: K_(rig,f"upperarm01.{arm}",t,x=0,z=(38 if arm=="R" else -38)); K_(rig,f"lowerarm01.{arm}",t,x=(8 if arm=="R" else -8))
def walk_to(rig,t0,t1,p0,p1,rz,step=0.45,amp=25):
    for sd in "LR": K_(rig,"upperleg01."+sd,t0-0.25,x=0); K_(rig,"lowerleg01."+sd,t0-0.25,x=0)
    KO(rig,t0,x=p0[0],y=p0[1],z=p0[2],rz=rz); KO(rig,t1,x=p1[0],y=p1[1],z=p1[2]); walk_steps(rig,t0,t1,step,amp)
# ---------- sky (clouds) with day/night factor keyed by NIGHT list [(t,0..1)] ----------
def sky(night_keys,strength_keys=None):
    world=bpy.data.worlds.new("W"); sc.world=world; world.use_nodes=True; nt=world.node_tree
    bg=nt.nodes["Background"]
    tc=nt.nodes.new("ShaderNodeTexCoord"); sepz=nt.nodes.new("ShaderNodeSeparateXYZ"); nt.links.new(tc.outputs["Generated"],sepz.inputs[0])
    grad=nt.nodes.new("ShaderNodeValToRGB"); grad.color_ramp.elements[0].color=(0.75,0.85,0.95,1); grad.color_ramp.elements[1].position=0.5; grad.color_ramp.elements[1].color=(0.25,0.5,0.9,1)
    nt.links.new(sepz.outputs["Z"],grad.inputs[0])
    mp=nt.nodes.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value=(1,1,3.5); nt.links.new(tc.outputs["Generated"],mp.inputs[0])
    nz=nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value=2.2; nz.inputs["Detail"].default_value=6; nt.links.new(mp.outputs[0],nz.inputs[0])
    cr=nt.nodes.new("ShaderNodeValToRGB"); cr.color_ramp.elements[0].position=0.5; cr.color_ramp.elements[1].position=0.68; nt.links.new(nz.outputs["Fac"],cr.inputs[0])
    hz=nt.nodes.new("ShaderNodeMapRange"); hz.inputs["From Min"].default_value=0.0; hz.inputs["From Max"].default_value=0.12; nt.links.new(sepz.outputs["Z"],hz.inputs[0])
    mul=nt.nodes.new("ShaderNodeMath"); mul.operation="MULTIPLY"; nt.links.new(cr.outputs["Color"],mul.inputs[0]); nt.links.new(hz.outputs[0],mul.inputs[1])
    mix=nt.nodes.new("ShaderNodeMix"); mix.data_type="RGBA"; nt.links.new(mul.outputs[0],mix.inputs["Factor"]); nt.links.new(grad.outputs["Color"],mix.inputs[6]); mix.inputs[7].default_value=(1,1,1,1)
    mix2=nt.nodes.new("ShaderNodeMix"); mix2.data_type="RGBA"; nt.links.new(mix.outputs[2],mix2.inputs[6]); mix2.inputs[7].default_value=(0.03,0.045,0.11,1)
    nt.links.new(mix2.outputs[2],bg.inputs[0])
    keyval(mix2.inputs["Factor"],[(t,0.93*v) for t,v in night_keys]); keyval(bg.inputs[1],[(t,1.0-0.5*v) for t,v in night_keys])
    bpy.ops.object.light_add(type="SUN",rotation=(R(40),R(10),R(-30))); sun=bpy.context.object; sun.data.color=(1,0.96,0.88)
    for t,v in night_keys: sun.data.energy=3.2*(1-v); sun.data.keyframe_insert("energy",frame=F(t))
    bpy.ops.object.light_add(type="SUN",rotation=(R(30),R(-20),R(120))); moon=bpy.context.object; moon.data.color=(0.5,0.6,1.0)
    for t,v in night_keys: moon.data.energy=1.1*v; moon.data.keyframe_insert("energy",frame=F(t))
    return sun
def nightval(sock,night_keys,day,night):
    keyval(sock,[(t,day+(night-day)*v) for t,v in night_keys])
exec(open(os.path.join(os.path.dirname(TIMING),"hq.py")).read())
def finish():
    if "--hq" in sys.argv: hq_apply()
    if "--save" in sys.argv:
        bpy.ops.wm.save_as_mainfile(filepath=sys.argv[sys.argv.index("--save")+1])
    if "--frames" in sys.argv:
        fr=sys.argv[sys.argv.index("--frames")+1]; out=sys.argv[sys.argv.index("--out")+1]
        if "-" in fr: a,b=map(int,fr.split("-")); frames=range(a,b+1)
        else: frames=[int(x) for x in fr.split(",")]
        for f in frames:
            t0=time.time(); sc.frame_set(f); sc.render.filepath=f"{out}/f{f:04d}.png"; bpy.ops.render.render(write_still=True); print("FRAME",f,round(time.time()-t0,1),flush=True)
# ---------- street (shops on both sides). shops: {x: dict(name=..., interior=bool)} on the +y side ----------
def street(shops=None, length=90, night_keys=None):
    shops=shops or {}
    asph=mat("asphalt",(0.16,0.16,0.17),0.85); box((0,0,-0.05),(length+40,60,0.1),asph,"ground")
    side=tiles("sidewalk",(0.72,0.7,0.66),(0.64,0.62,0.58),1.5,0.8)
    for y in (-5.75,5.75): box((0,y,0.075),(length,4.5,0.15),side,"sidewalk")
    curb=mat("curb",(0.8,0.8,0.78),0.7)
    for y in (-3.5,3.5): box((0,y,0.08),(length,0.18,0.17),curb)
    white=mat("paint",(0.92,0.92,0.9),0.6)
    for x in range(-length//2+1,length//2,4): box((x,0,0.002),(2.0,0.15,0.01),white)
    palette=[(0.93,0.75,0.55),(0.85,0.55,0.45),(0.95,0.85,0.65),(0.75,0.6,0.5),(0.9,0.68,0.42),(0.8,0.78,0.7),(0.88,0.5,0.38)]
    awc=[(0.85,0.15,0.15),(0.1,0.45,0.3),(0.15,0.35,0.7),(0.95,0.65,0.1),(0.6,0.2,0.5),(0.1,0.55,0.6)]
    glass=mat("shopglass",(0.08,0.1,0.12),0.05,0.3); clear=glassm("clearglass")
    frame_m=mat("frame",(0.25,0.22,0.2),0.5); signtxt=mat("signtxt",(0.08,0.08,0.1),0.5)
    winlit=MATS.get("winlit") or mat("winlit",(0.12,0.14,0.17),0.1,0.3,emit=(1,0.78,0.45),es=0)
    out={}
    for sgn in (-1,1):
        yb=sgn*8.0
        for i,x in enumerate(range(-length//2+3,length//2-2,6)):
            h=random.choice([9,10.5,12,13.5]); c=palette[(i*3+(sgn>0))%len(palette)]
            fm=mat(f"fac{sgn}{i}",c,0.85); sh=shops.get(x) if sgn>0 else None
            if sh and sh.get("interior"):
                # hollow shop: facade pieces around a 4.6 x 2.8 opening, room behind
                box((x,yb+1.5,(h+3.4)/2),(6.02,3,h-3.4),fm)
                for dx in (-2.8,2.8): box((x+dx,yb+0.15,1.7),(0.42,0.3,3.4),fm)
                room=mat("roomwall",(0.92,0.88,0.82),0.8)
                box((x,yb+5.0,1.75),(5.8,0.1,3.5),room); box((x-2.9,yb+2.5,1.75),(0.1,5,3.5),room); box((x+2.9,yb+2.5,1.75),(0.1,5,3.5),room)
                box((x,yb+2.5,3.45),(5.8,5,0.1),room); box((x,yb+2.5,0.1),(5.8,5,0.05),tiles("shopfloor",(0.85,0.82,0.78),(0.4,0.32,0.28),2.0,0.3))
                for k in range(4): box((x-2.2+k*1.45,yb+4.6,1.3),(0.9,0.5,0.05),mat("shelf",(0.4,0.28,0.18),0.6))
                for k in range(8):
                    cl=awc[k%6]; box((x-2.4+k*0.6,yb+4.6,1.0+0.35*(k%2)),(0.35,0.3,0.25),mat(f"goods{k%6}",cl,0.6))
                bpy.ops.object.light_add(type="AREA",location=(x,yb+2.5,3.3)); L=bpy.context.object; L.data.size=3; L.data.energy=250; L.data.color=(1,0.92,0.8)
                box((x-1.35,yb+0.02,1.5),(1.7,0.06,2.8),clear); box((x+1.35,yb+0.02,1.5),(1.7,0.06,2.8),clear)
            else:
                box((x,yb+sgn*1.5,h/2),(6.02,3,h),fm)
                box((x,yb-sgn*0.02,1.5),(4.6,0.1,2.8),glass)
            box((x,yb-sgn*0.05,3.05),(5.2,0.12,0.5),frame_m)
            if sh and sh.get("name"):
                box((x,yb-sgn*0.12,3.05),(3.0,0.05,0.4),mat("signw",(1,1,1),0.4,emit=(1,0.97,0.9),es=1.2))
                text(sh["name"],(x,yb-sgn*0.16,3.05),0.3,signtxt,rot=(R(90),0,0) if sgn>0 else (R(90),0,R(180)))
            else:
                box((x,yb-sgn*0.12,3.05),(2.6,0.05,0.32),mat(f"sign{i%4}",(1,1,1),0.4,emit=[(1,0.9,0.6),(0.6,0.9,1),(1,0.6,0.6),(0.7,1,0.7)][i%4],es=1.5))
            box((x,yb-sgn*0.6,2.75),(5.0,1.2,0.06),stripes(f"awn{sgn}{i}",awc[(i+(sgn>0)*2)%6],(0.97,0.96,0.92),5),rot=(sgn*R(22),0,0))
            for fl in range(1,int(h/3)):
                for wx in (-1.6,0,1.6):
                    m=winlit if random.random()<0.55 else glass
                    box((x+wx,yb-sgn*0.02,1.6+fl*3.0),(0.9,0.08,1.4),m)
                    box((x+wx,yb-sgn*0.15,1.6+fl*3.0-0.75),(1.1,0.25,0.08),curb)
            if sh: out[x]=sh
    pole=mat("pole",(0.12,0.13,0.12),0.4,0.7); lampm=MATS.get("lampm") or mat("lampm",(1,1,0.95),0.3,emit=(1,0.9,0.7),es=0.5)
    for x in range(-length//2+6,length//2-5,12):
        for y in (-3.9,3.9):
            cyl((x,y,2.5),0.07,5.0,pole,12); sph((x,y,5.05),(0.28,0.28,0.22),lampm,12)
            if night_keys and abs(x)<=24:
                bpy.ops.object.light_add(type="POINT",location=(x,y,4.6)); l=bpy.context.object; l.data.color=(1,0.8,0.55); l.data.shadow_soft_size=0.3
                for t,v in night_keys: l.data.energy=1200*v; l.data.keyframe_insert("energy",frame=F(t))
    bulb=MATS.get("bulb") or mat("bulb",(1,1,1),0.3,emit=(1,0.82,0.5),es=2)
    for x0 in (-9,-3,3,9):
        for j in range(17):
            u=j/16; sph((x0+1.5*u,-7.4+14.8*u,6.2-1.3*math.sin(math.pi*u)),(0.1,0.1,0.1),bulb,8)
    pot=mat("pot",(0.55,0.33,0.2),0.7); leaf=mat("leaf",(0.2,0.45,0.18),0.8); trunk=mat("trunk",(0.3,0.2,0.12),0.8)
    for x,y in [(-12,-6.8),(-3.5,-6.9),(5.5,-6.9),(12,-6.8),(-18,6.9),(21,6.9)]:
        cyl((x,y,0.45),0.45,0.6,pot); cyl((x,y,1.6),0.08,2.0,trunk,10); sph((x,y,3.0),(1.1,1.1,1.3),leaf,12)
    if night_keys:
        for nm,dv,nv in (("bulb",2,9),("winlit",0,2.5),("lampm",0.5,12)):
            nightval(MATS[nm].node_tree.nodes["Principled BSDF"].inputs["Emission Strength"],night_keys,dv,nv)
    return out
def dog(loc,rz=0):
    fur=mat("fur",(0.45,0.3,0.16),0.9); dark=mat("furdark",(0.1,0.07,0.05),0.6)
    bpy.ops.object.empty_add(location=loc,rotation=(0,0,rz)); root=bpy.context.object; root.name="DOG"
    body=sph((0,0,0.42),(0.38,0.17,0.17),fur); body.parent=root
    bpy.ops.object.empty_add(location=(0.36,0,0.58)); hp=bpy.context.object; hp.parent=root; hp.name="DOGHEAD"
    hd=sph((0.08,0,0.05),(0.14,0.12,0.12),fur); hd.parent=hp
    sn=sph((0.22,0,0.01),(0.08,0.06,0.06),fur); sn.parent=hp
    no=sph((0.3,0,0.02),(0.025,0.025,0.025),dark); no.parent=hp
    for s in (-1,1):
        ear=sph((0.04,s*0.11,0.05),(0.05,0.03,0.1),dark); ear.parent=hp
        eye=sph((0.17,s*0.05,0.08),(0.018,0.018,0.018),dark); eye.parent=hp
    for dx in (-0.25,0.25):
        for s in (-1,1):
            lg=cyl((dx,s*0.09,0.15),0.04,0.3,fur,8); lg.parent=root
    tl=cyl((-0.42,0,0.55),0.025,0.25,fur,8,rot=(0,R(-40),0)); tl.parent=root
    return root,hp

def hold(obj,rig,bone,t,world_loc,world_rot=(0,0,0)):
    """attach obj to rig bone so that at time t it sits at world_loc/world_rot"""
    sc.frame_set(F(t)); bpy.context.view_layer.update()
    bw=rig.matrix_world @ rig.pose.bones[bone].matrix
    obj.location=world_loc; obj.rotation_euler=world_rot
    c=obj.constraints.new("CHILD_OF"); c.target=rig; c.subtarget=bone; c.inverse_matrix=bw.inverted()
    sc.frame_set(1)
def show_between(obj,t0,t1):
    s=obj.scale.copy(); obj.scale=(0,0,0); obj.keyframe_insert("scale",frame=1); obj.keyframe_insert("scale",frame=F(t0)-1)
    obj.scale=s; obj.keyframe_insert("scale",frame=F(t0)); obj.keyframe_insert("scale",frame=F(t1))
    obj.scale=(0,0,0); obj.keyframe_insert("scale",frame=F(t1)+1)
def wrist_pos(rig,bone,t):
    sc.frame_set(F(t)); bpy.context.view_layer.update()
    return (rig.matrix_world @ rig.pose.bones[bone].tail)

def car(loc,rz,col,name="car"):
    bpy.ops.object.empty_add(location=loc,rotation=(0,0,rz)); root=bpy.context.object; root.name=name
    paint=mat(f"paint_{name}",col,0.3,0.4); blk=MATS.get("tire") or mat("tire",(0.03,0.03,0.03),0.7)
    win=MATS.get("carwin") or mat("carwin",(0.05,0.07,0.09),0.05,0.5)
    ps=[box((0,0,0.62),(4.3,1.8,0.62),paint), box((-0.3,0,1.2),(2.2,1.65,0.55),paint), box((-0.3,0,1.2),(2.25,1.6,0.42),win),
        box((-0.3,0,1.2),(2.0,1.7,0.42),win)]
    for x in (1.35,-1.35):
        for y in (0.85,-0.85): ps.append(cyl((x,y,0.34),0.34,0.24,blk,20,rot=(R(90),0,0)))
    for y in (0.6,-0.6):
        ps.append(box((2.15,y,0.72),(0.04,0.35,0.15),MATS.get("head") or mat("head",(1,1,0.9),0.2,emit=(1,0.95,0.8),es=2)))
        ps.append(box((-2.15,y,0.72),(0.04,0.3,0.12),MATS.get("tail") or mat("tail",(0.8,0.05,0.05),0.3,emit=(1,0.1,0.05),es=1)))
    for p in ps: p.parent=root
    return root
def room(cx,cy,w,d,h,wallm,floorm,name="room",skip=()):
    if "floor" not in skip: box((cx,cy,0.0),(w,d,0.04),floorm)
    if "n" not in skip: box((cx,cy+d/2,h/2),(w,0.1,h),wallm)
    if "s" not in skip: box((cx,cy-d/2,h/2),(w,0.1,h),wallm)
    if "e" not in skip: box((cx+w/2,cy,h/2),(0.1,d,h),wallm)
    if "w" not in skip: box((cx-w/2,cy,h/2),(0.1,d,h),wallm)
    if "ceil" not in skip: box((cx,cy,h),(w,d,0.1),wallm)
def chair(loc,rz,m):
    bpy.ops.object.empty_add(location=loc,rotation=(0,0,rz)); r=bpy.context.object
    for o in [box((0,0,0.45),(0.45,0.45,0.05),m),box((0.22,0,0.75),(0.04,0.45,0.6),m)]+[box((dx,dy,0.22),(0.04,0.04,0.45),m) for dx in (-0.2,0.2) for dy in (-0.2,0.2)]: o.parent=r
    return r
