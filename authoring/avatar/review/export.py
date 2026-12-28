def sel(active,*objs):
 bpy.ops.object.select_all(action='DESELECT')
 for ob in [active,*objs]:ob.select_set(True)
 bpy.context.view_layer.objects.active=active
def file(ext):return os.path.abspath('Sandeep_Review.'+ext)
s.render.filepath='//Studio.png';s.cycles.samples=16
bpy.context.preferences.filepaths.save_version=0
sel(m)
for space in bpy.context.screen.areas:
 if space.type=='VIEW_3D':
  v=space.spaces.active;v.region_3d.view_perspective='CAMERA';v.shading.color_type='TEXTURE';v.overlay.show_overlays=False
m['Nominal barefoot height']=1.778
m['Height method']='Crown to estimated plantar plane 40 model mm above outsole'
print('METRIC',scale,scale*(max(v.co.z for v in D.vertices)+.912))
bpy.ops.wm.save_as_mainfile(filepath=file('blend'))
sel(m);bpy.ops.object.shape_key_remove(all=True,apply_mix=True)
a.parent=None;bpy.context.view_layer.update()
# Fit detail colors into the reserved strip of the same UV atlas
im=nt.nodes['Image Texture.001'].image
pixels=np.empty((2048,2176,4),'f');im.pixels.foreach_get(pixels.ravel())
uvname=D.uv_layers.active.name
colors=[]
for ob in items:
 col=tuple(ob.active_material.node_tree.nodes['Principled BSDF'].inputs[0].default_value)
 if col not in colors:colors.append(col)
 y=80+80*colors.index(col);pixels[y-38:y+38,2048:]=np.power(col,1/2.2)
 layer=ob.data.uv_layers.new(name=uvname)
 for l in layer.data:l.uv=(.969,y/2048)
 ob.data.materials.clear();ob.data.materials.append(mat)
V=[];F=[];UV=[]
for P,w in guides[::2]:
 # tangential hair cards skinned to head
 prev=None
 for j in range(8):
  t=j/7;pt=path(P,t);n=(pt-Vector((0,-.008,.815))).normalized();direction=(path(P,t+.001)-path(P,t-.001)).normalized();across=direction.cross(n).normalized()
  if prev and prev.dot(across)<0:across.negate()
  prev=across
  r=w*1.04*(.028+.972*sin(pi*(.12+.88*t))**.7)
  for k in [-1,0,1]:
   V.append(pt+across*k*r+n*r*(.29-.14*k*k));UV.append(((2112+53*k)/2176,(1260+t*370)/2048))
  if j:
   idx=len(V)-6
   for f in [idx,idx+1]:F.append((f,f+1,f+4,f+3))
cards=mesh('Swept ribbon cards',V,F,mat,'head','04_HAIR_GROOM')
for polygon in cards.data.polygons:
 if polygon.normal.dot(polygon.center-Vector((0,-.008,.815)))<0:polygon.flip()
cards.data.update()
layer=cards.data.uv_layers.new(name=uvname)
for l in cards.data.loops:layer.data[l.index].uv=UV[l.vertex_index]
for x in range(2048,2176):
 c1=U(.028,.134);pixels[1200:1700,x]=[c1,c1*.79,c1*.69,1]
im.pixels.foreach_set(pixels.ravel());im.update();im.filepath_raw=os.path.abspath('ReviewWeb.jpg');im.file_format='JPEG';s.render.image_settings.quality=96;im.save()
nt.nodes['Image Texture.001'].image=bpy.data.images.load(im.filepath_raw)
for pin in ('Normal','Roughness'):
 for link in list(bs.inputs[pin].links):nt.links.remove(link)
bs.inputs['Roughness'].default_value=.82;mat.use_backface_culling=False
exec(open('finish_gold.py').read())
items.extend([O['Cornea.L'],O['Cornea.R']])
for ob in items:
 if len(ob.data.polygons)<120 or ob==cards or ob.name.startswith(('Cornea','Vamp')):continue
 sel(ob);dec=ob.modifiers.new('Reduce trim','DECIMATE');dec.ratio=.49;bpy.ops.object.modifier_move_to_index(modifier=dec.name,index=0);bpy.ops.object.modifier_apply(modifier=dec.name)
extra=sum(len(o.data.loop_triangles) for o in items);print('TRIM',extra)
sel(m);dec=m.modifiers.new('Web reduction','DECIMATE');dec.ratio=min(.79,(64600-extra)/len(D.loop_triangles))
bpy.ops.object.modifier_move_to_index(modifier=dec.name,index=0);bpy.ops.object.modifier_apply(modifier=dec.name)
sel(m,*items);bpy.ops.object.join();sel(m,a)
print('WEB',len(m.data.loop_triangles))
bpy.ops.export_scene.gltf(filepath=file('glb'),export_format='GLB',use_selection=True,export_animations=False,export_image_format='AUTO',export_jpeg_quality=95)
