import bpy, sys, time, os
bpy.ops.wm.open_mainfile(filepath=os.path.abspath("scene.blend"))
sc=bpy.context.scene; a,b=map(int,sys.argv[sys.argv.index("--frames")+1].split("-")); out=sys.argv[sys.argv.index("--out")+1] if "--out" in sys.argv else "frames"
if sc.render.engine=="CYCLES":
    pr=bpy.context.preferences.addons["cycles"].preferences
    for dt in ("OPTIX","CUDA"):
        try:
            pr.compute_device_type=dt; pr.get_devices()
            if any(d.type==dt for d in pr.devices): break
        except: pass
    for d in pr.devices: d.use=(d.type!="CPU")
    sc.cycles.device="GPU" if any(d.use for d in pr.devices) else "CPU"
for f in range(a,b+1):
    t0=time.time(); sc.frame_set(f); sc.render.filepath=os.path.abspath(f"{out}/f{f:04d}.png"); bpy.ops.render.render(write_still=True); print("FRAME",f,round(time.time()-t0,1),flush=True)
os._exit(0)
