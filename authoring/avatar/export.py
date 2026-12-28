collections={}
for j,n in enumerate('CHARACTER BODY FACE HAIR_GROOM CLOTHING FOOTWEAR ARMATURE ANIMATION EFFECTS LIGHTING CAMERAS REFERENCE_IMAGES'.split(),1):
 co=bpy.data.collections.new('%02d_'%j+n);s.collection.children.link(co);collections[j]=co
def organize(ob,j):
 for coll in list(ob.users_collection):coll.objects.unlink(ob)
 collections[j].objects.link(ob)
for ob in list(s.objects):
 if ob.name=='Icosphere':continue
 organize(ob,7 if ob==a else 2 if ob==m else 4 if ob in (bulk,fine) else 3 if ob.name.startswith('Cornea') else 6 if ob.name.startswith('Cotton') else 11 if ob==c else 10)
ref=bpy.data.objects.new('Sandeep • turnaround reference',None);ref.empty_display_type='IMAGE';ref.data=bpy.data.images.load(os.path.abspath('../../public/assets/ref_model.webp'));ref.data.pack();collections[12].objects.link(ref);ref.location=(3,1,1);ref.rotation_euler.x=pi/2;ref.empty_display_size=3.2;ref.hide_render=True
root=bpy.data.objects.new('Metric placement',None);collections[1].objects.link(root)
a.parent=root;root.scale=(.948,)*3;root.location.z=.9024
floor.location.z=0
c.location=(0,-4,.914);c.rotation_euler=(pi/2,0,0);c.data.ortho_scale=2.03;s.render.resolution_x=850;s.render.resolution_y=1450
for name,ang,z,h in [('Side',-pi/2,.91,2.03),('Back',pi,.91,2.03),('Portrait',0,1.66,.56),('Three quarter',.78,.91,2.03),('Cinema',-.6,.91,2.03)]:
 cam=c.copy();cam.data=c.data.copy();cam.name=name;collections[11].objects.link(cam);cam.location=(4*sin(ang),-4*cos(ang),z);cam.rotation_euler.z=ang;cam.data.ortho_scale=h
 if name=='Cinema':cam.data.type='PERSP';cam.data.lens=70
sel(m)
for area in bpy.context.screen.areas:
 if area.type=='VIEW_3D':
  v=area.spaces.active;v.region_3d.view_perspective='CAMERA';v.shading.color_type='TEXTURE';v.overlay.show_overlays=False
s.render.filepath='//review.png';s.cycles.samples=24
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=path('Master.blend'))
a.parent=None
bpy.context.view_layer.update()
sel(bulk);bpy.ops.object.parent_clear(type='CLEAR_KEEP_TRANSFORM');bpy.ops.object.convert(target='MESH')
bulk.parent=a;bulk.modifiers.new('Follow','ARMATURE').object=a;bulk.vertex_groups.new(name='head').add(list(range(len(bulk.data.vertices))),1,'REPLACE')
layer=bulk.data.uv_layers.active or bulk.data.uv_layers.new();layer.name=D.uv_layers.active.name
for l in layer.data:l.uv=(.971,.22)
bulk.data.materials.clear();bulk.data.materials.append(mat)
for f in bulk.data.polygons:f.use_smooth=True
parts=[o for o,_ in extras]+[bulk]
sel(a,m,*parts)
bpy.ops.export_scene.fbx(filepath=path('Rigged.fbx'),use_selection=True,add_leaf_bones=False,bake_anim=False,path_mode='COPY',embed_textures=True,global_scale=.948)
for ob in parts:
 if ob.data.shape_keys:ob.shape_key_clear()
for ob,ratio in [(m,.62),(bulk,.39)]:
 sel(ob);mod=ob.modifiers.new('Browser budget','DECIMATE');mod.ratio=ratio;bpy.ops.object.modifier_move_to_index(modifier=mod.name,index=0);bpy.ops.object.modifier_apply(modifier=mod.name)
sel(m,*parts);bpy.ops.object.join()
base.image=bpy.data.images.load(os.path.abspath('Web.jpg'))
for pin in ['Roughness','Normal']:
 for link in list(bs.inputs[pin].links):nt.links.remove(link)
bs.inputs['Roughness'].default_value=.84
sel(m,a)
bpy.ops.export_scene.gltf(filepath=path('Web.glb'),export_format='GLB',use_selection=True,export_animations=False,export_image_format='JPEG',export_jpeg_quality=94)
