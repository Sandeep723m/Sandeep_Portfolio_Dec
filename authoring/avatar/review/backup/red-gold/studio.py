s.render.engine='CYCLES';s.render.use_motion_blur=False;s.render.use_compositing=False;s.cycles.samples=9;s.cycles.max_bounces=2
s.render.resolution_percentage=100;s.cycles.use_denoising=True;s.view_settings.view_transform='Standard'
for ob,loc,power,size in [(O['Area'],(-2,-3,3.7),185,3),(O['Area.001'],(1,2,3),92,2),(O['Area.002'],(2,-2,2),75,2)]:
 ob.location=loc;ob.rotation_euler=(Vector((0,0,1.2))-ob.location).to_track_quat('-Z','Y').to_euler();ob.data.energy=power;ob.data.size=size
s.world.node_tree.nodes['Background'].inputs[0].default_value=(.565,.55,.565,1)
# floor to crown, subtract the outsole
scale=1.778/(max(v.co.z for v in D.vertices)+.912)
root.scale=(scale,)*3;root.location.z=.952*scale
def shot(name,ang,z,h,w,r,x=0,y=0,down=0):
 c=add(name,bpy.data.cameras.new(name),'11_CAMERAS');c.data.type='ORTHO';c.data.ortho_scale=h*scale
 at=Vector((x,y,z+.952))*scale;c.location=at+Vector((sin(ang),-cos(ang),down))*4;c.rotation_euler=(at-c.location).to_track_quat('-Z','Y').to_euler()
 if name in os.getenv('SHOTS','05 06').split() or 'all' in os.getenv('SHOTS',''):
  s.camera=c;s.render.resolution_x=w;s.render.resolution_y=r;s.render.filepath=os.path.abspath(name+'.png');bpy.ops.render.render(write_still=True)
for j,ang in enumerate([0,.77,pi/2,pi]):shot('0'+str(j+1),ang,.006,2.044,640,1200)
shot('05',0,.798,.358,640,640,0,-.012)
shot('06',-pi/2,.798,.358,640,640,0,-.012)
shot('07',.83,.861,.295,720,540,0,-.025,.36)
shot('08',1.07,-.866,.47,820,516,.167,-.035,.27)
shot("hand",.99,-.187,.324,480,580,.339,-.05)
s.camera=O['01'];s.render.resolution_x=640;s.render.resolution_y=1200
if os.getenv('EXPORT'):exec(open('export.py').read())
