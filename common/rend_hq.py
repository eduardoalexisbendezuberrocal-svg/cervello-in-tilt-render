import bpy, sys, time, os
bpy.ops.wm.open_mainfile(filepath=os.path.abspath("scene.blend"))
sc=bpy.context.scene; a,b=map(int,sys.argv[sys.argv.index("--frames")+1].split("-")); out=sys.argv[sys.argv.index("--out")+1] if "--out" in sys.argv else "frames"
def arg(n,d): return type(d)(sys.argv[sys.argv.index(n)+1]) if n in sys.argv else d
if "--cycles" in sys.argv or os.environ.get("ENGINE")=="cycles":
    sc.render.engine="CYCLES"; sc.cycles.samples=arg("--samples",int(os.environ.get("SAMPLES","32")))
    sc.cycles.use_denoising=True; sc.cycles.max_bounces=4; sc.cycles.caustics_reflective=False; sc.cycles.caustics_refractive=False
    sc.cycles.use_adaptive_sampling=True
    sc.render.use_persistent_data=True
if sc.render.engine=="CYCLES":
    pr=bpy.context.preferences.addons["cycles"].preferences
    for dt in ("OPTIX","CUDA"):
        try:
            pr.compute_device_type=dt; pr.get_devices()
            if any(d.type==dt for d in pr.devices): break
        except Exception as ex: print("dev",dt,ex)
    for d in pr.devices: d.use=(d.type!="CPU")
    gpu=any(d.use for d in pr.devices)
    sc.cycles.device="GPU" if gpu else "CPU"
    try: sc.cycles.denoiser="OPTIX" if (gpu and pr.compute_device_type=="OPTIX") else "OPENIMAGEDENOISE"
    except: pass
    print("CYCLES DEVICE",pr.compute_device_type,sc.cycles.device,[d.name for d in pr.devices if d.use],flush=True)
for f in range(a,b+1):
    t0=time.time(); sc.frame_set(f); sc.render.filepath=os.path.abspath(f"{out}/f{f:04d}.png"); bpy.ops.render.render(write_still=True); print("FRAME",f,round(time.time()-t0,1),flush=True)
os._exit(0)
