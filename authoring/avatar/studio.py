from math import sin,cos,pi
s.render.engine='CYCLES';s.cycles.samples=3;s.cycles.max_bounces=2;s.cycles.use_denoising=True
s.world=bpy.data.worlds.new('Studio');s.world.color=(.63,.63,.63)
s.view_settings.view_transform='Standard'
for xyz,power in [((-2,-3,3),130),((2,1,2),105),((2,-2,1),45)]:
 bpy.ops.object.light_add(type='AREA',location=xyz);l=bpy.context.object;l.data.energy=power;l.data.size=2;l.rotation_euler=(-l.location).to_track_quat('-Z','Y').to_euler()
bpy.ops.object.camera_add();c=s.camera=bpy.context.object;c.data.type='ORTHO'
def shot(name,ang=0,z=0,h=2.06,w=400,r=800,x=0,y=0):
 c.location=(x+4*sin(ang),y-4*cos(ang),z);c.rotation_euler=(pi/2,0,ang);c.data.ortho_scale=h
 s.render.resolution_x=w;s.render.resolution_y=r;s.render.resolution_percentage=100;s.render.filepath=os.path.abspath(name+'.png');bpy.ops.render.render(write_still=True)
