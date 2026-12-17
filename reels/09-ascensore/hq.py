# ===== Modo HQ genérico (GPU) para las escenas con lib.py =====
# Se ejecuta justo antes de guardar la escena. Usa: sc, CS (cámaras), R, sys, bpy.
def hq_apply():
    import bpy, sys, math
    from mathutils import Vector
    def arg(n,d): return type(d)(sys.argv[sys.argv.index(n)+1]) if n in sys.argv else d
    sc=bpy.context.scene; CYC="--cycles" in sys.argv
    sc.render.resolution_x=1080; sc.render.resolution_y=1920; sc.render.resolution_percentage=arg("--pct",100)
    sc.view_settings.view_transform="AgX"; sc.view_settings.look="AgX - Medium High Contrast"; sc.view_settings.exposure=arg("--exp",0.3)
    def add_noise(m,scale,amt,bump):
        nt=m.node_tree; b=nt.nodes.get("Principled BSDF")
        if b is None: return
        nz=nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value=scale; nz.inputs["Detail"].default_value=8
        tc=nt.nodes.new("ShaderNodeTexCoord"); nt.links.new(tc.outputs["Object"],nz.inputs["Vector"])
        src=b.inputs["Base Color"].links[0].from_socket if b.inputs["Base Color"].is_linked else None
        mx=nt.nodes.new("ShaderNodeMix"); mx.data_type="RGBA"; mx.blend_type="MULTIPLY"; mx.inputs[0].default_value=amt
        if src: nt.links.new(src,mx.inputs[6])
        else: mx.inputs[6].default_value=b.inputs["Base Color"].default_value
        nt.links.new(nz.outputs["Color"],mx.inputs[7]); nt.links.new(mx.outputs[2],b.inputs["Base Color"])
        if bump and not b.inputs["Normal"].is_linked:
            bp=nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value=bump
            nt.links.new(nz.outputs["Fac"],bp.inputs["Height"]); nt.links.new(bp.outputs["Normal"],b.inputs["Normal"])
    NOISE=[("asphalt",(60,0.35,0.15)),("sidewalk",(25,0.25,0.08)),("stone",(25,0.3,0.12)),("curb",(30,0.25,0.1)),("plaster",(40,0.2,0.1)),
           ("wall",(40,0.15,0.08)),("wood",(8,0.3,0.05)),("floor",(6,0.25,0.03)),("grass",(80,0.4,0.2)),("trunk",(30,0.4,0.2)),("deck",(40,0.25,0.08)),("ceil",(40,0.12,0.05))]
    for m in list(bpy.data.materials):
        if not m.use_nodes or not m.node_tree: continue
        low=m.name.lower()
        if "skin" in low or low.startswith(("female_","male_")): continue
        for k,v in NOISE:
            if k in low: add_noise(m,*v); break
    for m in bpy.data.materials:
        if m.use_nodes and m.node_tree and "skin" in m.name.lower():
            for n in m.node_tree.nodes:
                if n.type=="BSDF_PRINCIPLED":
                    try: n.inputs["Subsurface Weight"].default_value=max(n.inputs["Subsurface Weight"].default_value,0.15)
                    except: pass
    for o in bpy.data.objects:
        if o.type=="LIGHT" and o.data.type=="SUN": o.data.angle=math.radians(2)
    # desenfoque: cada cámara enfoca a la persona más cercana a su línea de visión
    rigs=[o for o in bpy.data.objects if o.type=="ARMATURE" and "head" in o.pose.bones]
    cams=globals().get("CS",{}) or {o.name:o for o in bpy.data.objects if o.type=="CAMERA"}
    first={}
    for mk in sc.timeline_markers:
        if mk.camera and mk.camera.name not in first: first[mk.camera.name]=mk.frame
    for n,c in cams.items():
        if c.data.lens<24 or c.name not in first: continue
        sc.frame_set(first[c.name]+3); dl=bpy.context.evaluated_depsgraph_get()
        cm=c.matrix_world; pos=cm.translation; fwd=-(cm.to_3x3()@Vector((0,0,1))).normalized()
        best=None
        for r in rigs:
            h=r.matrix_world@r.pose.bones["head"].head; v=h-pos; d=v.dot(fwd)
            if d<0.3 or d>9: continue
            off=(v-fwd*d).length/d
            if off<0.35 and (best is None or off<best[0]): best=(off,r)
        if best:
            c.data.dof.use_dof=True; c.data.dof.focus_object=best[1]; c.data.dof.focus_subtarget="head"
            c.data.dof.aperture_fstop=2.0 if c.data.lens>=38 else (2.8 if c.data.lens>=28 else 4.0)
    sc.frame_set(1)
    if CYC:
        sc.render.engine="CYCLES"; sc.cycles.samples=arg("--samples",128); sc.cycles.use_denoising=True
        sc.cycles.max_bounces=6; sc.cycles.caustics_reflective=False; sc.cycles.caustics_refractive=False
    else:
        sc.render.engine="BLENDER_EEVEE"; sc.eevee.taa_render_samples=arg("--samples",64)
        for k,v in (("use_raytracing",True),("ray_tracing_method","SCREEN"),("use_shadows",True),("shadow_ray_count",2),("shadow_step_count",8),("fast_gi_method","GLOBAL_ILLUMINATION"),("use_fast_gi",True)):
            try: setattr(sc.eevee,k,v)
            except Exception as ex: print("skip",k,ex)
    try:
        tree=bpy.data.node_groups.new("Comp","CompositorNodeTree"); sc.compositing_node_group=tree
        rl=tree.nodes.new("CompositorNodeRLayers"); out=tree.nodes.new("NodeGroupOutput")
        tree.interface.new_socket("Image",in_out="OUTPUT",socket_type="NodeSocketColor")
        gl=tree.nodes.new("CompositorNodeGlare")
        for k,v in (("Type","Fog Glow"),("Threshold",1.0),("Strength",0.12),("Size",0.6)):
            if k in gl.inputs:
                try: gl.inputs[k].default_value=v
                except: pass
        tree.links.new(rl.outputs["Image"],gl.inputs["Image"]); tree.links.new(gl.outputs["Image"],out.inputs[0])
    except Exception as ex: print("no bloom",ex)
    print("HQ aplicado",{n:(c.data.dof.focus_object.name if c.data.dof.use_dof else "-") for n,c in cams.items()},flush=True)
