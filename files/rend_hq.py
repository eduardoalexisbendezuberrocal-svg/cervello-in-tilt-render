import bpy, sys, time, os
bpy.ops.wm.open_mainfile(filepath="/tmp/w5/scene.blend")
sc=bpy.context.scene; a,b=map(int,sys.argv[sys.argv.index("--frames")+1].split("-")); out=sys.argv[sys.argv.index("--out")+1]
if sc.render.engine=="CYCLES":
    pr=bpy.context.preferences.addons["cycles"].preferences
    for dt in ("OPTIX","CUDA"):
        try:
            pr.compute_device_type=dt; pr.get_devices()
            if any(d.type==dt for d in pr.devices): break
        except: pass
    for d in pr.devices: d.use=(d.type!="CPU")
for f in range(a,b+1):
    t0=time.time(); sc.frame_set(f); sc.render.filepath=f"{out}/f{f:04d}.png"; bpy.ops.render.render(write_still=True); print("FRAME",f,round(time.time()-t0,1),flush=True)
os._exit(0)
