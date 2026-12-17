import bpy, addon_utils, importlib, math, sys, time
bpy.ops.wm.read_factory_settings(use_empty=True)
addon_utils.enable("bl_ext.user_default.mpfb", default_set=True)
HS=importlib.import_module("bl_ext.user_default.mpfb.services.humanservice").HumanService
TS=importlib.import_module("bl_ext.user_default.mpfb.services.targetservice").TargetService
def make(name, gender, age, weight, muscle, height, race, skin, hair, eyebrows, clothes, shoes, x, rz=0):
    hi=HS._create_default_human_info_dict()
    hi["phenotype"].update(dict(gender=gender,age=age,weight=weight,muscle=muscle,height=height,proportions=0.6))
    hi["phenotype"]["race"]=race
    hi["eyes"]="high-poly/high-poly.mhclo"; hi["eyebrows"]=eyebrows; hi["eyelashes"]="eyelashes01/eyelashes01.mhclo"
    hi["teeth"]="teeth_base/teeth_base.mhclo"; hi["tongue"]="tongue01/tongue01.mhclo"
    hi["hair"]=hair; hi["clothes"]=clothes+[shoes]
    hi["skin_mhmat"]=skin; hi["skin_material_type"]="ENHANCED"
    hi["eyes_material_type"]="MAKESKIN"; hi["rig"]="default"; hi["alternative_materials"]={}
    st=HS.get_default_deserialization_settings(); st["subdiv_levels"]=1
    bm=HS.deserialize_from_dict(hi,st)
    rig=bm.parent if bm.parent else bm
    rig.location.x=x; rig.rotation_euler[2]=rz
    rig.name=name
    return bm,rig
t=time.time()
marco,mrig=make("Marco",1.0,0.42,0.52,0.55,0.62,{"asian":0.05,"caucasian":0.9,"african":0.05},
    "young_caucasian_male/young_caucasian_male.mhmat","short02/short02.mhclo","eyebrow001/eyebrow001.mhclo",
    ["male_casualsuit03/male_casualsuit03.mhclo"],"shoes02/shoes02.mhclo",0.32)
print("made",time.time()-t, mrig.type, [o.name for o in bpy.data.objects][:40])
bpy.ops.wm.save_as_mainfile(filepath="/tmp/work/human_test.blend")
