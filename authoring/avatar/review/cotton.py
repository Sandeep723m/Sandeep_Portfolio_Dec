rib=material('Rib knit',(.013,.012,.016),.9)
thread=material('Coal thread',(.034,.033,.037),.89)
indigo=material('Folded indigo',(.057,.099,.18),.86)
tan=material('Tobacco stitching',(.255,.143,.064),.76)
def radial(t,z,off=0,center=(0,.024)):
 v=Vector((sin(t),-cos(t),0));p=Vector((*center,z))
 pt,no,_,_=ray(p,v)
 return pt+v*off if pt else p+v*.08
def hem(name,fun,width,mt):
 rows=[[fun(t,d) for t in np.linspace(-pi,pi,65)] for d in [0,width*.28,width*.7,width]]
 mesh(name,*strip(rows),mt)
 tubes(name+' • piping',[rows[0],rows[-1]],.00135,mt,res=4)
 tubes(name+' • stitch',[rows[1]],.00046,thread,res=3)
hem('Bound crew neck',lambda t,d:radial(t,.577+.038*(1-cos(t))+.016*sin(t)**2+d,.003),.019,rib)
hem('Double needle hem',lambda t,d:radial(t,-.072+d,.002),.015,rib)
def project(x,z,back,off=.002):
 p,no,_,_=ray((x,.37 if back else -.37,z),(0,-1 if back else 1,0))
 return p+Vector((0,off if back else -off,0)) if p else Vector((x,0,z))
for sign in [-1,1]:
 lines=[]
 for offset in [0,.0035]:
  for back in [True,False]:
   lines.append([project(sign*u,.225+(u-.22)*.39+offset,back) for u in np.linspace(.244,.357,23) if ray((sign*u,.37 if back else -.37,.225+(u-.22)*.39+offset),(0,-1 if back else 1,0))[0]])
 pts=[]
 for u in np.linspace(.099,.252,28):
  p=ray((sign*u,.018,.8),(0,0,-1))[0]
  if p:pts.append(p+Vector((0,0,.001)))
 tubes('Set-in sleeve',[pts]+lines,.00086,thread,res=4)
 def pocket(t,h,off=.003):
  return project(sign*(.102+t*(.062-.006*h)), -.118-.109*h+.021*h*abs(t)-.009*t,True,off)
 rows=[[pocket(t,h) for t in np.linspace(-1,1,13)] for h in np.linspace(0,1,9)]
 mesh('Rear patch pocket',*strip(rows,False,sign<0),indigo)
 seams=[]
 for w in [.025,.074]:
  seams.extend([[pocket(t,h,.004) for t in np.linspace(-1+w,1-w,16)] for h in [w,1-w]])
  seams.extend([[pocket(t,h,.004) for h in np.linspace(w,1-w,12)] for t in [-1+w,1-w]])
  seams.append([project(sign*(.126+t*.065),-.104-.081*t+.003*w*20,False) for t in np.linspace(0,1,13)])
 seams.append([pocket(t,.43-.13*abs(t),.004) for t in np.linspace(-.93,.93,16)])
 seams.append([project(sign*.013,-.08-h,False) for h in np.linspace(0,.073,12)])
 tubes('Jeans • lockstitch',seams,.00056,tan,res=4)
 edge=[]
 for z in np.linspace(-.8,-.186,60):
  p=ray((sign*.267,.027,z),(-sign,0,0))[0]
  if p:edge.append(p+Vector((.001*sign,0,0)))
 tubes('Selvedge',[edge],.00165,indigo,res=4)
 tubes('Outseam',[[p+Vector((sign*.001,0,0)) for p in edge]],.00066,tan,res=3)
hem('Waist facing',lambda t,d:radial(t,-.112+d,.0014),.012,indigo)
