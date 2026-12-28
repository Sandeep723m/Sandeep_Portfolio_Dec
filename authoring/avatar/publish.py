from mathutils import Matrix
def sel(active,*obs):
 bpy.ops.object.select_all(action='DESELECT')
 for ob in [active,*obs]:ob.select_set(True)
 bpy.context.view_layer.objects.active=active
def path(suffix):return os.path.abspath(prefix+suffix)
if os.getenv('STILLS'):
 s.cycles.samples=10
 for name,ang in [('Portrait',0),('Oblique',.78),('Profile',-pi/2),('Hair',2.4)]:shot(name,ang,.802,.397,620,620)
 shot('Hands',.63,-.15,.32,540,600,.31,-.06)
 shot('Shoes',.45,-.846,.66,820,390)
 for name,angle in [('head',.45),('upper_arm.L',-.36),('forearm.R',.29),('chest',.1)]:
  b=a.pose.bones[name];b.rotation_mode='XYZ';b.rotation_euler[1 if name=='head' else 2]=angle
 c.data.type='PERSP';c.data.lens=63
 shot('Hero',.42,.02,2,640,860)
 c.data.type='ORTHO'
 for b in a.pose.bones:b.matrix_basis=Matrix.Identity(4)
 s.cycles.samples=4
 wire=nt.nodes.new('ShaderNodeWireframe');wire.inputs[0].default_value=.00055
 mix=nt.nodes.new('ShaderNodeMixRGB');mix.inputs[1].default_value=(.65,.69,.74,1);mix.inputs[2].default_value=(.016,.02,.04,1)
 nt.links.new(wire.outputs[0],mix.inputs[0]);nt.links.new(mix.outputs[0],bs.inputs[0])
 shot(prefix+'Wireframe',.32,0,2.07,820,1480)
 nt.links.new(base.outputs[0],bs.inputs[0])
 blue=bpy.data.materials.new('Skeleton');blue.use_nodes=True
 blue.node_tree.nodes.get('Principled BSDF').inputs[0].default_value=(.01,.62,.97,1)
 for b in a.data.bones:
  start=b.head_local.copy();end=b.tail_local.copy();start.y=end.y=-.33
  delta=end-start
  if delta.length<.0001:continue
  bpy.ops.mesh.primitive_cone_add(vertices=6,radius1=min(.019,delta.length*.14),radius2=.002,depth=delta.length,location=(start+end)/2)
  rod=bpy.context.object;rod.rotation_euler=delta.to_track_quat('Z','Y').to_euler();rod.data.materials.append(blue)
 shot(prefix+'Rig_Preview',0,0,2.07,710,1200)
else:exec(open('export.py').read())
