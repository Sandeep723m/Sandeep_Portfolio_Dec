import cv2,numpy as np,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
N=2048
if not os.path.exists('coords.npy'):
 d=np.load('surface.npz'); t=(d['uv'].reshape(-1,3,2)*[N,-N]+[-.5,N-.5]).astype('f')
 p=d['p'][d['idx']].reshape(-1,3,3).astype('f')
 ids=np.zeros((N,N),np.int32)
 for k,tri in enumerate(np.rint(t).astype('i')):cv2.fillConvexPoly(ids,tri,k+1)
 _,labels=cv2.distanceTransformWithLabels((ids==0).astype('uint8'),cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL)
 ids=ids[ids>0][labels-1]-1
 xyz=np.zeros((N,N,3),'f')
 for row in range(0,N,64):
  sl=slice(row,row+64);j=ids[sl];a,b,c=t[j].transpose(2,0,1,3);A,B,C=p[j].transpose(2,0,1,3)
  def cross(a,b):return a[:,:,0]*b[:,:,1]-a[:,:,1]*b[:,:,0]
  v=np.mgrid[row:row+64,:N][::-1].transpose(1,2,0)-a
  den=cross(b-a,c-a);den[abs(den)<.001]=1
  xyz[sl]=A+(B-A)*np.clip(cross(v,c-a)/den,0,1)[:,:,None]+(C-A)*np.clip(cross(b-a,v)/den,0,1)[:,:,None]
 np.save('coords',xyz)
x,y,z=np.load('coords.npy').transpose(2,0,1)
im=cv2.imread('source.webp')[:,:,::-1].astype('f')
ref=cv2.imread('../../public/assets/ref_model.webp')[:,:,::-1].copy()
def sat(v):return np.clip(v,0,1)
def mix(mask,rgb):
 im[:]+=mask[:,:,None]*(rgb-im)
L=im.mean(2);R=im[:,:,0];B=im[:,:,2];u=abs(x)
rng=np.random.default_rng(44);noise=rng.normal(size=L.shape).astype('f')
shirt=(z>-.12)&(z<.67)&(L>95)&(R-B<33)
mix(shirt,(np.maximum(0,L-165)*.39+8+noise*2)[:,:,None]*[.94,.93,1.04])
jean=(z<.01)&(z>-.91)&(u<.27)&(L<135)&(R-B<25)
Y,X=np.indices(L.shape,dtype='f')
weave=np.sin((X+Y*.6)*2.4)
mix(jean,(L*1.08+20+noise*6+weave*4+11*np.cos(z*12)*np.exp(-((z+.4)/.25)**2))[:,:,None]*[.76,1.09,1.54])
skin=(R-B>=33)&(z>-.31)
mix(skin,im*[1.06,.98,.91])
face=z>.64
xx=x[face];yy=y[face];zz=z[face]
def sample(a,b):return np.vstack([cv2.remap(ref,a.astype('f')[k:k+30000].reshape(-1,1),b.astype('f')[k:k+30000].reshape(-1,1),cv2.INTER_CUBIC).reshape(-1,3).astype('f') for k in range(0,len(a),30000)])
v=np.interp(zz,[.64,.66,.68,.706,.718,.74,.76,.798,.82,.87,.95],[350,326,307,277,262,237,218,181,160,107,36])
fx=1473+xx*np.interp(zz,[.66,.735,.8,.88],[980,995,1090,930])
front=sample(fx,v)
sx=1511+yy*1050
side=sample(sx,np.interp(zz,[.64,.66,.718,.74,.76,.798,.82,.89,.95],[781,758,704,680,666,630,606,538,488]))
def soften(t):
 blur=cv2.GaussianBlur(t,(0,0),12);return np.clip(t.astype('f')+(.16*(135-blur.astype('f'))),0,255)
alpha=sat((abs(xx)-.054)/.028)*sat((yy+.141)/.041)
sideweight=np.maximum(alpha,sat((yy+.09)/.065))
eye=np.exp(-((zz-.798)/.009)**2-((abs(xx)-.039)/.025)**2);front+=eye[:,None]*30;front*=.92;side*=.89; color=front+(side-front)*sideweight[:,None]
weight=sat((zz-.652)/.012)*sat((.909-zz)/.017)*sat((.015-yy)/.042)
weight*=sat((zz-.664)/.032+(-yy-.09)*40)
weight*=1-sat((abs(xx)-.104)/.009)*sat((yy+.068)/.023)
base=im[face]
im[face]=base+(color*[.98,1.01,1.03]-base)*weight[:,None]
mix((z>.76)&(L<58)&(y>-.085),im*.54)
cv2.imwrite('Sandeep_BaseColor.png',np.clip(im[:,:,::-1],0,255).astype('uint8'))
rough=np.where(shirt,225,np.where(jean,201,np.where(skin,151,178)))+noise*5
cv2.imwrite('Sandeep_Roughness.png',rough.astype('uint8'))
h=noise*.1+shirt*weave*.12+jean*weave*.18
ny,nx=np.gradient(h);norm=np.stack([-nx,-ny,np.ones_like(nx)],2);norm/=np.linalg.norm(norm,axis=2,keepdims=True)
cv2.imwrite('Sandeep_Normal.png',((norm[:,:,::-1]+1)*127.5).astype('uint8'))
