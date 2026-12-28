import bpy,glob,re,json,struct,numpy as np,os
from mathutils import Matrix
from math import *
def read(path):
 with open(path,'rb') as f:
  f.seek(12);n=struct.unpack('<I',f.read(4))[0];f.read(4);return json.loads(f.read(n))
x=read('../Sandeep_Avatar_Web.glb');y=read('Sandeep_Review.glb')
assert x['skins'][0]['joints']==y['skins'][0]['joints']
for a,b in zip(x['nodes'],y['nodes']):
 for k in ['name','children']:assert a.get(k)==b.get(k)
 for k in ['rotation','translation','scale']:assert np.allclose(a.get(k,[]),b.get(k,[]),atol=1e-5)
assert len(x.get('animations',[]))==len(y.get('animations',[]))==0
assert len(y['meshes'])==1 and len(y['meshes'][0]['primitives'])==1
print('REST and HIERARCHY match',len(y['skins'][0]['joints']))
for i in bpy.data.images:
 if i.type=='IMAGE':print('IMAGE',i.name,i.size[:],bool(i.packed_file))
s=bpy.context.scene;s.camera=bpy.data.objects["05"];s.cycles.samples=4;s.render.resolution_x=s.render.resolution_y=440;s.render.filepath=os.path.abspath("Reopened.png");bpy.ops.render.render(write_still=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=os.path.abspath('Sandeep_Review.glb'))
s=bpy.context.scene;a=bpy.data.objects['Rig'];m=bpy.data.objects['Figure']
print('TRIS',len(m.data.loop_triangles))
assert m.find_armature()==a and all(v.groups for v in m.data.vertices)
exec(open('../studio.py').read())
s.world.color=(.5,.5,.5)
shot('WebFace',0,.795,.36,480,480)
shot('WebShoe',1.07,-.866,.47,720,420,.167,-.035)
js=open(glob.glob('../../../public/assets/main-*.js')[0]).read()
bones={p.name.replace('.',''):p for p in a.pose.bones}
for key,name in [('Ay','Fold'),('jy','Open'),('My','Flight')]:
 block=js.split('  '+key+' = {')[1].split('}')[0]
 pose=re.findall(r'(\w+): \[(.*?)\]',block)
 assert len(pose)==19
 for n,angles in pose:
  p=bones[n];x,y,z=[radians(i) for i in json.loads('['+angles+']')]
  rot=Matrix.Rotation(y,4,'Z')@Matrix.Rotation(x,4,'X')@Matrix.Rotation(-z,4,'Y')
  rest=p.bone.matrix_local.to_3x3().to_4x4();p.matrix_basis=rest.inverted()@rot@rest
 bpy.context.view_layer.update()
 v=m.evaluated_get(bpy.context.evaluated_depsgraph_get());pts=np.array([q.co[:] for q in v.data.vertices])
 assert np.isfinite(pts).all()
 print(name,pts.min(0),pts.max(0))
 center=(pts.max(0)+pts.min(0))/2
 shot(name,.54,center[2],2.1,490,490,center[0],center[1])
