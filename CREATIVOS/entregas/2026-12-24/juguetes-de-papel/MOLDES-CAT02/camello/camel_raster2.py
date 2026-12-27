import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
out=np.load('out0.npy'); bg=np.load('bg.npy'); H,W=out.shape[:2]
out=out.astype(np.uint8)
CAM=(201,139,78); CAM2=(238,203,156); CAM3=(160,100,52)
# limpiar bg a blanco puro (incluye los rectángulos borrados)
out[bg]=255
for (x0,y0,x1,y1) in ((0,0,W,200),(880,700,1135,1060),(900,596,W,700),(800,1650,W,H)): out[y0:y1,x0:x1]=255
body=out[960:1380,200:540].reshape(-1,3); cnt={}
for p in body[::7]:
    k=tuple((p//4*4).tolist()); cnt[k]=cnt.get(k,0)+1
CAMB=np.array(max(cnt,key=cnt.get))+2; print('cuerpo',CAMB)
# --- manchas del cuerpo -> color base
tan=(np.abs(out.astype(int)-np.array(CAM2)).sum(axis=2)<40).astype(np.uint8)
n,lab,st,cen=cv2.connectedComponentsWithStats(tan,connectivity=8)
for i in range(1,n):
    cx,cy=cen[i]; a=st[i,4]
    if 190<cx<515 and 990<cy<1350 and a<14000:
        m=cv2.dilate((lab==i).astype(np.uint8),np.ones((15,15),np.uint8))>0
        out[m]=CAMB
# --- ojos: tapar y dibujar ojos de camello
def ell(img,c,r,col): cv2.ellipse(img,c,r,0,0,360,col,-1,cv2.LINE_AA)
for cx in (452,790):
    ell(out,(cx,505),(78,104),CAM2)
    ell(out,(cx,512),(30,38),(35,25,20))
    ell(out,(cx+11,495),(9,9),(255,255,255))
    cv2.ellipse(out,(cx,512),(46,50),0,200,340,(35,25,20),6,cv2.LINE_AA)       # párpado/pestañas
    cv2.ellipse(out,(cx,512),(52,56),0,205,335,(35,25,20),3,cv2.LINE_AA)
# nariz: tapar el circulo negro y poner fosas nasales
ell(out,(622,584),(32,32),CAM2)
ell(out,(603,588),(8,13),(110,60,30)); ell(out,(641,588),(8,13),(110,60,30))
# --- cuello largo: alargar la tira oscura hacia arriba
x0,x1=566,676; ytop=214
band=out[ytop+20:ytop+110,x0:x1].copy()           # franja uniforme
extra=130
# borrar linea superior original
out[ytop-3:ytop+6,x0:x1]=band[:9,:].mean(axis=0).astype(np.uint8)[None,:,:]*np.ones((9,1,1),np.uint8)
newtop=ytop-extra
stack=np.concatenate([band]*3,axis=0)[:extra+6]
out[newtop+0:newtop+extra+6,x0:x1]=stack[:extra+6]
cv2.line(out,(x0,newtop),(x1,newtop),(0,0,0),3,cv2.LINE_AA)
cv2.line(out,(x0,newtop),(x0,ytop+20),(0,0,0),3,cv2.LINE_AA); cv2.line(out,(x1,newtop),(x1,ytop+20),(0,0,0),3,cv2.LINE_AA)
# --- espina: color del camello
# guias de las jorobas sobre la franja del lomo
im=Image.fromarray(out); d=ImageDraw.Draw(im)
def dashed(box,col=(255,255,255),w=3,dash=12):
    x0,y0,x1,y1=box
    for x in range(x0,x1,dash*2): d.line([(x,y0),(min(x+dash,x1),y0)],fill=col,width=w); d.line([(x,y1),(min(x+dash,x1),y1)],fill=col,width=w)
    for y in range(y0,y1,dash*2): d.line([(x0,y),(x0,min(y+dash,y1))],fill=col,width=w); d.line([(x1,y),(x1,min(y+dash,y1))],fill=col,width=w)
F=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf',22)
for k,(a,b) in enumerate(((235,330),(395,490))):
    dashed((a,1140,b,1230)); d.text(((a+b)//2,1185),f'J{k+1}',font=F,fill=(255,255,255),anchor='mm')
im.save('camel_step2.png')
