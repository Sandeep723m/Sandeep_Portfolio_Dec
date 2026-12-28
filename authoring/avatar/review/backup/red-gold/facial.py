def refine_face(col,x,y,z):
 src=bpy.data.images.load(os.path.abspath('../../../public/assets/Six-view facial modeling turnaround.png'))
 buf=np.empty((1024,1536,4),'f');src.pixels.foreach_get(buf.ravel())
 # Blend surface color in the nasal, cheek and brow regions using front and profile landmarks.
 img=buf[::-1,:,:3]
 mask=(z>.648)&(z<.88)&(y<-.023)
 X,Y,Z=x[mask],y[mask],z[mask]
 def sample(u,v):
  i=u.astype(int);j=v.astype(int);a=(u-i)[:,None];b=(v-j)[:,None]
  return (img[j,i]*(1-a)+img[j,i+1]*a)*(1-b)+(img[j+1,i]*(1-a)+img[j+1,i+1]*a)*b
 d=[.65,.664,.68,.697,.718,.74,.76,.798,.82,.866,.88]
 f=sample(261+X*np.interp(Z,[.65,.72,.76,.8,.85],[1080,1120,1150,1220,1030]),np.interp(Z,d,[362,346,331,303,284,259,242,189,171,118,102]))
 p=sample(1333+Y*1180,np.interp(Z,d,[359,344,329,309,282,257,236,185,162,113,97]))
 mix=np.clip((abs(X)-.057)/.038,0,1)*np.clip((Y+.146)/.053,0,1)
 weight=np.clip((Z-.65)/.027,0,1)*np.clip((.875-Z)/.032,0,1)*np.clip((-.032-Y)/.057,0,1)
 weight*=np.clip((Z-.67)/.052+(-Y-.084)*29,0,1)
 tone=(f+(p-f)*mix[:,None])*[.86,.8,.78]+.018
 col[mask]+=((tone-col[mask])*(weight*(.57-.36*np.exp(-((Z-.733)/.01)**2)))[:,None])
