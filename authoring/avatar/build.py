import bpy,os,numpy as np,math
from mathutils import Vector
os.chdir(os.path.dirname(os.path.abspath(__file__)))
s=bpy.context.scene
for o in s.objects:
 print(o.name,o.type,o.dimensions[:],o.location[:],o.scale[:])
 if o.name=='Figure':m=o
 if o.type=='ARMATURE':a=o
print(len(m.data.vertices),len(m.data.polygons),m.matrix_world,[b.name for b in a.data.bones][:65])
print([(i.name,i.size[:]) for i in bpy.data.images])
print([(n.name,n.type) for n in m.active_material.node_tree.nodes])
p=np.array([v.co[:] for v in m.data.vertices])
print(p.min(0),p.max(0),m.parent,m.modifiers[:])
for b in a.data.bones[:10]:print(b.name,b.head_local[:])
i=bpy.data.images[0]
D=m.data
uv=np.array([l.uv[:] for l in D.uv_layers.active.data])
idx=np.array([l.vertex_index for l in D.loops])
if not os.path.exists('surface.npz'):
 np.savez('surface',uv=uv,p=p,idx=idx)
 open('source.webp','wb').write(i.packed_file.data)
mat=m.active_material;mat.name='Sandeep • Cotton, denim and skin';nt=mat.node_tree;bs=nt.nodes['Principled BSDF']
def tex(n):
 img=bpy.data.images.load(os.path.abspath('Atlas_'+n+'.png'));img.pack()
 node=nt.nodes.new('ShaderNodeTexImage');node.image=img
 if n!='BaseColor':img.colorspace_settings.name='Non-Color'
 return node
base=tex('BaseColor');nt.links.new(base.outputs[0],bs.inputs['Base Color'])
rough=tex('Roughness');rough.location=(-600,-320);nt.links.new(rough.outputs[0],bs.inputs['Roughness'])
normal=tex('Normal');normal.location=(-600,-640);nm=nt.nodes.new('ShaderNodeNormalMap');nm.location=(-270,-640);nm.inputs[0].default_value=.45;nt.links.new(normal.outputs[0],nm.inputs[1]);nt.links.new(nm.outputs[0],bs.inputs['Normal'])
bs.inputs['Specular IOR Level'].default_value=.19
def ramp(t):return max(0,min(1,t))
def bell(t):return math.exp(-t*t)
for vert in D.vertices:
 x,y,z=vert.co;u=abs(x)
 if z>.635:
  f=ramp((z-.64)/.04);face=ramp((-y-.055)/.055)
  vert.co.x*=1-f*(.105-.07*bell((z-.692)/.035)+.045*bell((z-.85)/.06))
  vert.co.y+=f*(.095*(.02-y)-face*(.003*bell((z-.675)/.026)+.001*bell((z-.76)/.018)*bell(x/.019)))
  vert.co.z+=face*(-.001*bell(x/.04)*bell((z-.718)/.018))-.016*ramp((z-.84)/.1)
 elif -.82<z<.5:
  vert.co.x*=1-.075*bell((z+.46)/.35)*ramp((.26-u)/.044)
  if u>.235:vert.co.z-=.047*bell((z+.07)/.29)
D.update()
for l in D.uv_layers.active.data:l.uv.x*=2048/2176
exec(open('detail.py').read())
exec(open('studio.py').read())
exec(open('hair.py').read())
if os.getenv('DRAFT'):
 shot('/tmp/base')
 shot('/tmp/front',0,.79,.36,400,400)
 shot('/tmp/side',-pi/2,.79,.36,400,400)
 shot('/tmp/angle',.72,.79,.36,400,400)
 shot('/tmp/back',pi)
if not os.getenv('DRAFT'):exec(open('finish.py').read())
