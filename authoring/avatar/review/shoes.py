white=material('Pebbled calf leather',(.62,.617,.61),.48)
panel=material('Stitched quarter panels',(.55,.555,.56),.58)
sole=material('Cupsole • off white',(.62,.61,.595),.78)
tread=material('Outsole',(.47,.46,.445),.85)
cord=material('Cotton lace',(.79,.79,.78),.87)
gold=material('Nike • red gold',(.72,.142,.053),.31)
gold.diffuse_color=(.72,.142,.053,1)
gold.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value=.73
dark=material('Perforation',(.105,.095,.09))
for side,label in [(1,'L'),(-1,'R')]:
 bone='foot.'+label
 def W(y):return float(np.interp(y,[-192,-187,-176,-155,-116,-75,-33,27,84,106,118,123],[1,28,47,59,62,58,52,54,55,46,27,1]))
 def H(y):return float(np.interp(y,[-192,-185,-163,-131,-105,-40,-10,28,88,123],[11,23,32,36,43,88,110,101,99,84]))
 def xyz(x,y,z):return Vector((side*(168+x-.148*y),y+.148*x,z-912))*.001
 def surf(t,y,off=0):
  return xyz((W(y)+off)*sin(t),y,(H(y)+off)*max(0,cos(t))**.64+off)
 def obj(n,rows,mt,closed=False,flip=False):
  v,f=strip(rows,closed,flip!=(side<0));return mesh(n+'.'+label,v,f,mt,bone,'06_FOOTWEAR')
 ys=[-192,-190,-187,-182,-176,-166,-155,-141,-129,-115,-102,-86,-70,-55,-40,-24,-10,5,22,44,65,84,98,106,114,118,121,123]
 obj('Vamp and upper',[[surf(t,y) for t in np.linspace(-pi/2,pi/2,19)] for y in ys],white)
 ring=[(W(y),y) for y in ys]+[(-W(y),y) for y in reversed(ys)]
 for n,layers,mt in [('Midsole',[(-32,3),(-30,5),(-25,5),(-4,4),(1,3),(3,0)],sole),('Outsole',[(-39,1),(-36,5),(-32,5),(-31,3)],tread)]:
  shoe=obj(n,[[xyz(x+copysign(o,x),y+(y+34)*o/158,z+max(-y-122,0)**2*.002) for x,y in ring] for z,o in layers],mt,True)
 obj('Sole bed',[[xyz(x*W(y),y,-38+max(-y-122,0)**2*.002) for x in [-1,1]] for y in ys],tread,flip=True)
 tubes('Herringbone tread.'+label,[[xyz(-W(y)+5,y,-38),xyz(0,y+6,-38),xyz(W(y)-5,y,-38)] for y in range(-120,110,10)],.002,tread,bone,4)
 seams=[];laces=[];holes=[];rims=[]
 for sg in [-1,1]:
  obj('Heel counter',[[surf(sg*t,y,1.7) for t in np.linspace(.52,pi/2,7)] for y in [48,55,70,85,97,106,115,119,122]],panel,flip=sg<0)
  obj('Eyestay',[[surf(sg*t,y,2.1) for t in [.34,.46,.62,.74]] for y in range(-111,-16,9)],panel,flip=sg<0)
  obj('Mudguard',[[surf(sg*t,y,1.2) for t in np.linspace(.25+.008*(y+192),pi/2,6)] for y in ys[:11]],panel,flip=sg<0)
  for t in [.36,.69]:seams.append([surf(sg*t,y,2.6) for y in range(-110,-14,6)])
  seams+=[[surf(sg*(.25+.008*(y+192)),y,1.7) for y in ys[:11]],[surf(sg*t,49,2.2) for t in np.linspace(.52,1.56,9)]]
  stripe=[]
  for y,z1,z2 in [(-94,31,31.4),(-92,20,29),(-86,12,25),(-75,9,23),(-61,10,25),(-43,16,31),(-14,30,43),(19,45,54),(56,61,66),(90,76,77)]:
   stripe.append([surf(sg*acos((z/H(y))**(1/.64)),y,3.45) for z in (z1,z2)])
  obj('Swoosh appliqué',stripe,gold,flip=sg>0)
  for j in range(6):
   y=-103+j*12
   laces.append([surf(sg*(.51-t*1.02),y+12*t,3.6+sin(t*pi)*(2+sg*1.35)) for t in np.linspace(0,1,11)])
   rims.append([surf(sg*.51+.055*cos(t),y+3.25*sin(t),2.65) for t in np.linspace(0,2*pi,9)])
  seams.append([xyz(sg*(W(y)+4.6),y,-6+max(-y-122,0)**2*.002) for y in ys])
 for j in range(4):
  for k in range(-j-1,j+2):
   y=-155+10*j;holes.append([surf(.143*k+h,y,.35) for h in [-.009,.009]])
 tubes('Flat crossover lacing.'+label,laces,.00243,cord,bone,6)
 tubes('Topstitch.'+label,seams,.00056,white,bone,4)
 tubes('Eyelets.'+label,rims,.00081,sole,bone,4)
 tubes('Vent holes.'+label,holes,.00138,dark,bone,6)
