hair=material('Black • soft highlights',(.006,.0048,.0042),.49)
brown=material('Umber • flyaways',(.019,.012,.009),.54)
st=curve('Jaw stubble',hair,'03_FACE');brow=curve('Brow and moustache',brown,'03_FACE')
for j in range(7800):
 x=U(-.075,.075);z=U(.652,.738);u=abs(x)
 if z>.674+u*.5+U(-.004,.009) and not (.723<z<.735 and u<.04):continue
 if u<.038 and .698<z<.721:continue
 pt,no,_,_=ray(head((x,-.27,z)),(0,1,0))
 if pt is None or pt.y>-.06:continue
 d=Vector((x*.018+U(-.0006,.0006),-.00028,-U(.0005,.0018)))+no*.00036
 stroke(st,[pt,pt+d],[U(.00006,.00015),.000024])
for sign in [-1,1]:
 for j in range(390):
  t=U(0,1);pt,no,_,_=ray(head((sign*(.012+.052*t),-.28,.816+.004*sin(t*pi)-.005*t+U(-.003,.003))),(0,1,0))
  if pt:stroke(brow,[pt,pt+Vector((sign*.003,-.0008,.002)),pt+Vector((sign*.006,.0005,.002-t*.004))],[.00012,.00009,.000014])
for label in 'LR':
 eye=O['Cornea.'+label]
 for edge in (0,330):
  path=[eye.data.vertices[edge+i].co.copy()+Vector((0,-.00036,0)) for i in range(33)]
  stroke(brow,path,[.00018+(.00067 if edge else .00017)*sin(pi*k/32) for k in range(33)])
for j in range(520):
 x=U(-.04,.04);z=.732-.01*(x/.042)**2+U(-.003,.003)
 pt,no,_,_=ray(head((x,-.25,z)),(0,1,0))
 if pt and abs(x)>.002:stroke(brow,[pt,pt+Vector((x*.055,-.0008,-.0014)),pt+Vector((x*.108,.0004,-.003))],[.0001,.000085,.000018])
# Sculpted guides in the original skull frame
guides=[]
def guide(P,w):
 guides.append(([head(Vector(q)*.001) for q in P],.001*w))
for j in range(110):
 t=U(-1,1);q=U(-18,18)
 guide([(45+q,8,882),(61+q,18+80*t,959-40*t*t),(-73,32+114*t,965-64*t*t+q),(-92,76*t,846+q)],U(6,14))
for j in range(98):
 t=U(-1,1);q=U(-18,18)
 guide([(45+q,-56,886),(89+q,-91,949-24*t),(t*51-5,-158+19*t*t,933+q),(t*61-29,-124+41*(t-.39)**2,856+q+6*abs(t))],U(4,11))
for j in range(62):
 t=U(0,1);q=U(-22,22)
 guide([(-71,4,883),(-119+54*t,-74+q,958), (56,-110+q,956-26*t),(94+q,-53+q,875+q)],U(5,12))
for sign in (-1,1):
 for j in range(120):
  t=U(-1,1);q=U(-24,24)
  guide([(sign*63,59*t,862),(sign*(107-29*t*t),78*t+52,917+q),(sign*(111-36*t*t),76*t-28,885+q),(sign*(92-34*t*t),67*t+4,834+q+13*t)],U(4,10))
for j in range(145):
 t=U(-1,1);w=U(-26,26)
 guide([(t*64,25,884),(t*102-42,105,953+w-54*t*t),(t*105+25,132-39*t*t,858+w),(t*88,83-38*t*t,766+w)],U(6,13))
for j in range(100):
 t=U(-1,1);w=U(-18,18)
 guide([(68*t,74,864),(108*t+29,61,981-46*t*t+w),(99*t-30,-86,972-41*t*t+w),(74*t-22,-108+46*t*t,881+w)],U(5,11))
for j in range(75):
 t=U(-1,1);w=U(-22,22)
 guide([(-61,56*t,863),(-112,56*t-2,929+w),(-83,57*t-83,912+w),(-72,53*t-74,853+w)],U(3,9))
def path(P,t):
 a,b,c,d=P;return a*(1-t)**3+b*3*t*(1-t)**2+c*3*t*t*(1-t)+d*t**3
strands=curve('Swept layers • crown and nape',hair);tips=curve('Loose fibres',brown)
for guide_index,(P,w) in enumerate(guides):
 axis=Vector([U(-1,1) for _ in range(3)]).normalized()
 pts=[path(P,k/12)+axis*.0047*sin(k*.81+guide_index*.13) for k in range(13)]
 for j in range(23):
  jitter=Vector([U(-1,1) for _ in range(3)]).normalized()*w*U(.13,1.2)
  r=U(.000095,.00025) if j>3 else .00095
  if j==22:r=.000084;jitter*=1.52
  stroke(tips if j%7==6 else strands,[pt+jitter*(.85+.19*sin(j+k*.7))+axis*.0013*sin(k*.86+j) for k,pt in enumerate(pts)],[r*(.03+.97*sin(pi*(.12+.88*k/12))**.64) for k in range(13)])
