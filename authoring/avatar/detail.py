from math import sin,cos,pi
from mathutils.bvhtree import BVHTree
bpy.context.view_layer.update()
tree=BVHTree.FromPolygons([v.co for v in D.vertices],[p.vertices[:] for p in D.polygons])
def hit(pt,dir):return tree.ray_cast(pt,dir)[0]
extras=[]
def surface(name,verts,faces,uvs,bone,slot):
 data=bpy.data.meshes.new(name);data.from_pydata(verts,[],faces);data.update()
 obj=bpy.data.objects.new(name,data);s.collection.objects.link(obj);data.materials.append(mat)
 layer=data.uv_layers.new(name=D.uv_layers.active.name)
 for l in data.loops:layer.data[l.index].uv=uvs[l.vertex_index]
 for f in data.polygons:f.use_smooth=True
 obj.parent=a;obj.modifiers.new('Skin','ARMATURE').object=a;obj.vertex_groups.new(name=bone).add(list(range(len(verts))),1,'REPLACE')
 extras.append((obj,slot));return obj
for side,label in [(1,'L'),(-1,'R')]:
 V=[];F=[];T=[]
 for j in range(11):
  for k in range(33):
   t=k/16-1;u=j/10;dx=t*.0158;dz=(.010*u-.0045)*(1-t*t)**.78+t*.00085
   x=side*(.0355+dx);z=.798+dz
   pt=hit((x,-.3,z),(0,1,0));pt.y-=.00045+.003*(1-t*t)*sin(u*pi)
   V.append(pt);T.append(((2112+dx*3400)/2176,(1920+(dz-.0008)*3400)/2048))
   if k*j:
    n=len(V)-1;face=[n-34,n-33,n,n-1];F.append(face if side>0 else face[::-1])
 eye=surface('Cornea.'+label,V,F,T,'head',3)
 eye.shape_key_add(name='Basis');blink=eye.shape_key_add(name='Blink.'+label)
 for v in blink.data:v.co.y+=.008
 V=[];F=[];T=[]
 for row in range(5):
  for d in [-1,1]:
   for k in range(13):
    t=k/12; y=-.127+row*.012+t*.012;x=side*(.193 if side==1 else .182)+side*(-.20*(y+.1)+d*(t-.5)*.047)
    pt=hit((x,y,-.78),(0,0,-1))
    if pt is None:continue
    pt.z+=.0015+.0013*d*sin(t*pi)
    for j in range(6):
     q=j*pi/3;V.append(pt+Vector((0,.0024*cos(q),.00125*sin(q))));T.append((2112/2176,.52))
     if k:
      n=len(V)-1;h=n+1 if j<5 else n-5
      F.append([n-6,h-6,h,n])
 surface('Cotton laces.'+label,V,F,T,'foot.'+label,6)
