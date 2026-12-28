import bpy,os,math,numpy as np
from mathutils import Vector
os.chdir(os.path.dirname(os.path.abspath(__file__)))
for fmt in ['Master.blend','Rigged.fbx','Web.glb']:
 f=os.path.abspath('Sandeep_Avatar_'+fmt)
 if fmt.endswith('blend'):bpy.ops.wm.open_mainfile(filepath=f)
 else:
  bpy.ops.wm.read_factory_settings(use_empty=True)
  if fmt.endswith('fbx'):bpy.ops.import_scene.fbx(filepath=f)
  else:bpy.ops.import_scene.gltf(filepath=f)
 s=bpy.context.scene
 a=next(o for o in s.objects if o.type=='ARMATURE')
 m=max([o for o in s.objects if o.type=='MESH'],key=lambda o:len(o.data.vertices))
 print('CHECK',fmt,len(a.data.bones),m.name,len(m.data.loop_triangles),m.dimensions[:],[(i.name,i.size[:]) for i in bpy.data.images if i.type=='IMAGE'])
 assert len(a.data.bones)==20 and m.find_armature()==a
 if fmt=='Web.glb':
  exec(open('studio.py').read())
  shot('WebPreview')
  for name,axis,val in [('head',1,.47),('upper_arm.L',2,-.46),('upper_arm.R',2,.46)]:
   b=a.pose.bones[name];b.rotation_mode='XYZ';b.rotation_euler[axis]=val
  shot('WebPose',.3,0,2.1,640,820)
