import os,cv2,numpy as np
os.chdir(os.path.dirname(os.path.abspath(__file__)))
prefix='Sandeep_Avatar_'
def sheet(name,images):
 frames=[cv2.imread(f+'.png') for f in images]
 assert all(i is not None for i in frames)
 cv2.imwrite(prefix+name+'.png',np.hstack(frames))
sheet('Facial_Details',['Portrait','Oblique','Profile'])
sheet('Turnaround',['frames/%03d'%i for i in [0,12,24,48,72]])
out=prefix+'360.mp4'
v=cv2.VideoWriter(out,cv2.VideoWriter_fourcc(*'avc1'),24,(448,720))
assert v.isOpened()
for i in range(96):
 im=cv2.imread('frames/%03d.png'%i)
 assert im is not None
 v.write(im)
v.release()
video=cv2.VideoCapture(out)
assert video.isOpened()
n=0
while video.read()[0]:n+=1
assert n==96
print('Decoded',n,'frames')
