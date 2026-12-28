import mathutils
prefix='Sandeep_Avatar_'
s.unit_settings.system='METRIC'
s.world.use_nodes=True
world=s.world.node_tree
bg=world.nodes.get('Background');bg.inputs[0].default_value=(.48,.48,.48,1);bg.inputs[1].default_value=.84
bpy.ops.mesh.primitive_plane_add(size=200,location=(0,0,-.953))
floor=bpy.context.object;floor.name='Studio floor'
for ob in (bulk,fine):
 ob.parent=a;ob.parent_type='BONE';ob.parent_bone='head'
 bpy.context.view_layer.update();ob.matrix_world=mathutils.Matrix.Identity(4)
if os.getenv('MOVIE'):
 os.makedirs('frames',exist_ok=True)
 for j in range(96):
  shot('frames/%03d'%j,j*pi/48,0,2.08,448,720)
else:exec(open('publish.py').read())
