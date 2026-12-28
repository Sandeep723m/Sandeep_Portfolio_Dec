import random
from math import cos,sin,pi
random.seed(8);rand=random.uniform
locks=[]
def lock(*pts,r=8):locks.append(([Vector(p)*.001 for p in pts],r*.001))
for j in range(72):
 t=rand(-1,1);x=85*t
 lock((x*.6,45,880),(x*.93,32,969-47*t*t),(x*1.25-26,-42,985-57*t*t),(x*.94+rand(-25,23),-113+44*t*t,902-28*t*t),r=rand(9,19))
for j in range(82):
 t=rand(-1,1);w=rand(-14,15)
 lock((67+w,-55,899),(62*t+52,-115+32*t*t,rand(942,992)),(69*t-30,-140+33*t*t,rand(884,941)),(72*t-37,-124+44*(t-.35)**2,rand(827,889)+18*abs(t)),r=rand(2,9))
for j in range(56):
 t=rand(0,1);w=rand(-16,16)
 lock((-72+36*t,-41,909),(-86+40*t,-97,rand(945,989)),(91+w,-110+35*t,953-34*t),(rand(84,115),-55+rand(-32,21),rand(844,917)),r=rand(4,11))
for side in [-1,1]:
 for j in range(90):
  t=rand(-1,1);w=rand(-18,18)
  lock((side*52,44*t,898),(side*rand(94,122),89*t+28,rand(920,961)-41*t*t),(side*(110-24*t*t),94*t-46,882+w),(side*(91-12*t*t)+w*.41,74*t-35,rand(802,852)),r=rand(4,12))
for j in range(90):
 t=rand(-1,1);w=rand(-28,28)
 lock((69*t,35,893),(100*t-30,102,rand(938,980)-62*t*t),(111*t+w,123-47*t*t,874+w),(82*t,85-39*t*t,rand(753,842)),r=rand(6,15))
def bez(P,t):return sum((P[k]*v for k,v in enumerate([(1-t)**3,3*t*(1-t)**2,3*t*t*(1-t),t**3])),Vector())
hairmat=bpy.data.materials.new('Espresso • swept locks');hairmat.use_nodes=True
hb=hairmat.node_tree.nodes.get('Principled BSDF');hb.inputs[0].default_value=(.009,.006,.005,1);hb.inputs['Roughness'].default_value=.47;hb.inputs['Specular IOR Level'].default_value=.23
def groom(name,fine):
 d=bpy.data.curves.new(name,'CURVE');d.dimensions='3D';d.bevel_depth=1;d.bevel_resolution=0;d.materials.append(hairmat)
 obj=bpy.data.objects.new(name,d);s.collection.objects.link(obj)
 for P,r in locks:
  for j in range(10 if fine else 1):
   off=Vector([rand(-1,1) for _ in range(3)]).normalized()*r*rand(.77,1.32)
   sp=d.splines.new('POLY');sp.points.add(10)
   for k,pt in enumerate(sp.points):
    t=k/10;v=bez(P,t)
    if fine:v+=off*(.74+.34*sin(pi*t)+.11*sin(6*pi*t+j))
    pt.co=(*v,1);pt.radius=(.00032 if fine else r)*(.05+.95*sin((t*.81+.19)*pi)**.76)
 return obj
bulk=groom('Layered fringe and crown',False);fine=groom('Groom • fine strands',True)
