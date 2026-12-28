import bmesh
from mathutils.kdtree import KDTree
bm=bmesh.new();bm.from_mesh(D)
bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(0,0,-.829),plane_no=(0,0,1),clear_inner=True)
bm.to_mesh(D);bm.free();D.update()
kd=KDTree(len(D.vertices))
for v in D.vertices:kd.insert(v.co,v.index)
kd.balance()
items=[]
def mesh(n,V,F,mt,bone=None,group='05_CLOTHING'):
 d=bpy.data.meshes.new(n);d.from_pydata(V,[],F);d.update();d.materials.append(mt)
 ob=add(n,d,group);ob.parent=a;ob.modifiers.new('Skin','ARMATURE').object=a
 for p in d.polygons:p.use_smooth=True
 if bone:ob.vertex_groups.new(name=bone).add(list(range(len(V))),1,'REPLACE')
 else:
  for v in d.vertices:
   for wt in D.vertices[kd.find(v.co)[1]].groups:
    name=m.vertex_groups[wt.group].name
    vg=ob.vertex_groups.get(name) or ob.vertex_groups.new(name=name)
    vg.add([v.index],wt.weight,'REPLACE')
 items.append(ob);return ob
def strip(rows,closed=False,flip=False):
 k=len(rows[0]);F=[]
 for i in range(len(rows)-1):
  for j in range(k if closed else k-1):
   p=i*k+j;q=i*k+(j+1)%k;f=(p,q,q+k,p+k)
   F.append(f[::-1] if flip else f)
 return sum(rows,[]),F
def tubes(n,lines,r,mt,bone=None,res=5):
 V=[];F=[]
 for pts in lines:
  rows=[];ax=Vector((0,0,1))
  for j,p in enumerate(pts):
   d=(pts[min(j+1,len(pts)-1)]-pts[max(j-1,0)]).normalized()
   if abs(d.dot(ax))>.97:ax=Vector((1,0,0))
   b=d.cross(ax).normalized();ax=b.cross(d).normalized()
   rows.append([p+r*(ax*cos(2*pi*l/res)+b*sin(2*pi*l/res)) for l in range(res)])
  v,f=strip(rows,True);F.extend([tuple(i+len(V) for i in face) for face in f]);V+=v
 return mesh(n,V,F,mt,bone,'06_FOOTWEAR' if bone else '05_CLOTHING')
exec(open('shoes.py').read())
exec(open('cotton.py').read())
