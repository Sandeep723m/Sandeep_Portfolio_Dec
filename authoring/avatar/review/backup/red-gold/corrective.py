# Editable corrective for the relaxed fingertips without changing the bone tree.
m.shape_key_add(name="Basis")
for sign,label in [(1,"L"),(-1,"R")]:
 key=m.shape_key_add(name="Finger flex."+label);key.slider_min=-.6
 for v in key.data:
  x,y,z=v.co;u=sign*x
  if .252<u<.46 and -.345<z<-.15:
   amount=sat((-.15-z)/.105)*sat((u-.252)/.052);angle=.46*amount
   du=u-.324;dz=z+.172;v.co.x=sign*(.324+du*cos(angle)+dz*sin(angle));v.co.z=-.172-du*sin(angle)+dz*cos(angle)
 key.value=-.25
