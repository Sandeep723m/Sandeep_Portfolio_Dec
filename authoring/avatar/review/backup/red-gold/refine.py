import bpy,math,os,numpy as np,random
from math import *
from mathutils import Vector,Matrix
from mathutils.bvhtree import BVHTree
os.chdir(os.path.dirname(os.path.abspath(__file__)))
s=bpy.context.scene;O=bpy.data.objects;m=O['Figure'];D=m.data;a=O['Rig'];root=a.parent
random.seed(24);U=random.uniform
def sat(x):return max(0,min(1,x))
def g(x):return exp(-x*x)
def head(co):
 x,y,z=co;u=abs(x)
 w=sat((z-.574)/.088);front=sat((-y-.039)/.057)
 jaw=g((z-.706)/.04)
 x*=1-w*(.102+.064*jaw+.052*g((z-.65)/.04)-.027*g((z-.763)/.024)+.05*front*g(x/.024)*g((z-.755)/.022))
 y+=w*(.104*(.005-y)+front*(.005*g((z-.755)/.022)*g(x/.024)-.001*g((z-.68)/.022)-.009*g((z-.713)/.018)*g(x/.04)-.003*g((z-.784)/.018)*g((u-.046)/.02)))
 z+=w*(.122*(.795-z)+.003*g((z-.713)/.013)*front-.001*g((z-.67)/.025)*front*g(x/.037))
 return Vector((x,y,z))
for v in D.vertices:
 x,y,z=v.co;u=abs(x)
 if z>.573:v.co=head(v.co)
 else:
  arm=sat((u-.213)/.049)
  x*=1+.037*g((z-.5)/.11)-.028*g((z-.08)/.2)*(1-arm)+.024*g((z+.46)/.27)
  x-=copysign(.031*g((z-.28)/.13)*sat((u-.255)/.106),x)
  if u>.213 and -.39<z<.3:
   x+=copysign(1,x)*arm*(.02*g((z+.12)/.21)+.006*g((z-.16)/.12)) 
   y+=arm*(y+.022)*(.12*g((z-.12)/.12)-.085*g((z+.1)/.049))
   z-=arm*.023*g((z+.16)/.15)
   if u>.225 and z<-.165:
    w=sat((-.165-z)/.086)*sat((u-.225)/.052);x+=copysign(w*.012,x);z-=w*.01;y+=w*(y+.07)*.126
  if -.79<z<-.22:x-=copysign(.013*g((z+.61)/.21),x)
  v.co=x,y,z
D.update()
for ob in list(s.objects):
 if ob.type=='CURVE' or ob.name.startswith('Cotton laces'):bpy.data.objects.remove(ob,do_unlink=True)
 elif ob.name.startswith('Cornea'):
  for key in ob.data.shape_keys.key_blocks:
   for v in key.data:v.co=head(v.co)
  for v in ob.data.vertices:v.co=head(v.co)
  ob.shape_key_clear()
  for v in ob.data.vertices:v.co.z=.798+(v.co.z-.798)*.78
mat=m.active_material;nt=mat.node_tree;bs=nt.nodes['Principled BSDF']
bs.inputs['Specular IOR Level'].default_value=.135
exec(open("facial.py").read())
def paint():
 # Atlas coordinates come from the original UV rasterization
 x,y,z=np.load('../coords.npy').transpose(2,0,1);u=abs(x);rng=np.random.default_rng(17)
 def ga(t):return np.exp(-t*t)
 def clip(t):return np.clip(t,0,1)
 noise=rng.standard_normal(x.shape).astype('f')
 for k in (1,2):
  img=nt.nodes['Image Texture.%03d'%k].image
  arr=np.empty((2048,2176,4),'f');img.pixels.foreach_get(arr.ravel());col=arr[::-1,:2048,:3]
  face=(z>.637)&(z<.881)&(y<-.055)
  if k==1:
   rgb=col**(1/2.2);r,b=rgb[:,:,0],rgb[:,:,2];L=rgb.mean(2)
   denim=(b>r*1.23)&(z<.015)
   skin=(r>b*1.24)&(z>-.32)
   def blend(w,t):rgb[:]+=(t-rgb)*w[:,:,None]
   blend(denim,(rgb*[1.02,1.02,.99]+(.012+noise*.014+ga((z+.366)/.14)*.027)[:,:,None]))
   blend(skin*.16,[.72,.465,.324])
   angle=np.arctan2(x,.024-y);border=.586+.038*(1-np.cos(angle))+.014*np.sin(angle)**2
   blend((z>.544)&(z<border)&(u<.14)&(L>.5),[.388,.38,.404])
   mask=ga((z-.732)/.009)*ga((u-.026)/.022)*face
   chin=ga((z-.681)/.022)*face
   blend(.47*mask+.2*chin,[.724,.591,.516])
   blend(face*.12*ga((z-.796)/.011),[.71,.48,.35])
   blend(face*.14*ga((z-.755)/.026),[.69,.44,.307])
   blend((z>.735)*(y>.04)*(L<.26)*.42,[.073,.062,.06])
   rgb+=((skin|face)*noise*.013)[:,:,None]
   col[:]=np.clip(rgb,0,1)**2.2
   refine_face(col,x,y,z)
  else:
   col[face]=np.clip(.56+noise[face,None]*.047+.1*ga((u[face,None]-.046)/.026),.31,.76)
  if k==1:arr[-256:,2048:,:3]*=.38
  img.pixels.foreach_set(arr.ravel());img.update();img.filepath_raw=os.path.abspath('StudioFinal_'+str(k)+'.png');img.file_format='PNG';img.save();img.pack()
if not os.path.exists('StudioFinal_2.png'):paint()
if os.path.exists("StudioFinal_2.png"):
 for k in [1,2]:
  t=nt.nodes['Image Texture.%03d'%k];t.image=bpy.data.images.load(os.path.abspath('StudioFinal_'+str(k)+'.png'))
  if k==2:t.image.colorspace_settings.name='Non-Color'
  t.image.pack()
tree=BVHTree.FromPolygons([v.co for v in D.vertices],[p.vertices[:] for p in D.polygons])
def ray(pt,vec):return tree.ray_cast(pt,vec)
def material(n,color,rough=.6):
 mt=bpy.data.materials.new(n);mt.use_nodes=True;node=mt.node_tree.nodes['Principled BSDF'];node.inputs[0].default_value=(*color,1);node.inputs['Roughness'].default_value=rough;node.inputs['Specular IOR Level'].default_value=.19
 return mt
def add(n,data,group):
 ob=bpy.data.objects.new(n,data);bpy.data.collections[group].objects.link(ob);return ob
def curve(n,mt,group='04_HAIR_GROOM'):
 d=bpy.data.curves.new(n,'CURVE');d.dimensions='3D';d.bevel_depth=1;d.bevel_resolution=0;d.materials.append(mt)
 ob=add(n,d,group);ob.parent=a;ob.parent_type='BONE';ob.parent_bone='head';bpy.context.view_layer.update();ob.matrix_world=a.matrix_world.copy()
 return d
def stroke(d,pts,r):
 sp=d.splines.new('POLY');sp.points.add(len(pts)-1)
 for j,(q,p) in enumerate(zip(sp.points,pts)):
  q.co=(*p,1);q.radius=r[j] if isinstance(r,list) else r
src=bpy.data.images.load(os.path.abspath("../../../public/assets/Six-view facial modeling turnaround.png"),check_existing=True);src.pack()
extra=add("Six views • facial study",None,"12_REFERENCE_IMAGES");extra.empty_display_type="IMAGE";extra.data=src;extra.location=(-3,1,1);extra.rotation_euler.x=pi/2;extra.hide_render=True;extra.empty_display_size=3
exec(open('groom.py').read())
exec(open('wardrobe.py').read())
# Keep inspection poses identical to neutral web export.
exec(open("corrective.py").read())
exec(open('studio.py').read())
