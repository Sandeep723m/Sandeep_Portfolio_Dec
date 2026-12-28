import cv2,numpy as np
for name in ['BaseColor','Normal','Roughness']:
 im=cv2.imread('Sandeep_'+name+'.png')
 strip=np.zeros((2048,128,3),np.uint8)
 strip[:]=[18,19,23];strip[880:1100]=235
 y,x=np.mgrid[:2048,:128];r=np.hypot(x-64,y-128)
 strip[:256]=[162,175,190];strip[r<22]=[11,14,19];strip[r<19]=[20,32,49];strip[r<10]=[6,7,9];strip[(x-57)**2+(y-121)**2<12]=235
 if name=='Normal':strip[:]=[255,128,128]
 if name=='Roughness':strip[:]=145;strip[:256]=105
 out=np.hstack([im,strip]);cv2.imwrite('Atlas_'+name+'.png',out)
 if name=='BaseColor':out[:256,2048:][r[:256]>21]=[83,95,107];cv2.imwrite('Web.jpg',out,[1,94])
