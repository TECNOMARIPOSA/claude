import numpy as np, math, colorsys
from PIL import Image, ImageDraw, ImageFilter
im=Image.open('src.jpg').convert('RGB'); W,H=im.size
hsv=np.array(im.convert('HSV')).astype(np.float32)
h=hsv[...,0]*360/255; s=hsv[...,1]/255
green=(h>70)&(h<175)&(s>0.15)
# suavizar mascara para bordes
m=Image.fromarray((green*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.8))
mf=np.array(m).astype(np.float32)/255
newh=(215/360*255)  # azul
hsv2=hsv.copy(); hsv2[...,0]=newh; hsv2[...,1]=np.clip(hsv[...,1]*1.35,0,255)
rec=np.array(Image.fromarray(hsv2.astype(np.uint8),'HSV').convert('RGB')).astype(np.float32)
src=np.array(im).astype(np.float32)
out=(src*(1-mf[...,None])+rec*mf[...,None]).astype(np.uint8)
im2=Image.fromarray(out)
def star(img,cx,cy,R,rot=-90,sc=1.0):
    S=6; big=Image.new('RGBA',(img.width*0+int(4*R*S),int(4*R*S)),(0,0,0,0)); d=ImageDraw.Draw(big)
    c=2*R*S; pts=[]
    for i in range(10):
        r=R*S if i%2==0 else R*S*0.40
        a=math.radians(rot+i*36); pts.append((c+r*math.cos(a),c+r*sc*math.sin(a)))
    d.polygon(pts,fill=(236,238,244,255),outline=(25,25,35,255)); d.line(pts+[pts[0]],fill=(25,25,35,255),width=int(max(2,R*S*0.09)),joint='curve')
    big=big.resize((int(4*R),int(4*R)),Image.LANCZOS)
    img.paste(big,(int(cx-2*R),int(cy-2*R)),big)
import cv2
def patch(img,box,col):
    a=np.array(img); x0,y0,x1,y1=box
    sub=a[y0:y1,x0:x1]; g=cv2.cvtColor(sub,cv2.COLOR_RGB2HSV)
    bl=(abs(g[...,0].astype(int)-int(newh))<14)&(g[...,1]>60)
    mask=(~bl).astype(np.uint8)*255
    mask[:3,:]=0;mask[-3:,:]=0;mask[:,:3]=0;mask[:,-3:]=0
    mask=cv2.dilate(mask,np.ones((5,5),np.uint8))
    # no tocar el cuello amarillo: solo pixeles blanquecinos/oscuros del emblema
    gr=cv2.cvtColor(sub,cv2.COLOR_RGB2GRAY); emb=((gr>170)|(gr<70)).astype(np.uint8)*255
    emb=cv2.dilate(emb,np.ones((5,5),np.uint8)); mask=cv2.bitwise_and(mask,emb)
    yel=((g[...,0]>=10)&(g[...,0]<=40)&(g[...,1]>110)).astype(np.uint8)*255
    mask=cv2.bitwise_and(mask,cv2.bitwise_not(cv2.dilate(yel,np.ones((3,3),np.uint8))))
    a[y0:y1,x0:x1]=cv2.inpaint(sub,mask,4,cv2.INPAINT_TELEA); return Image.fromarray(a)
def patch_old(img,box,col):
    a=np.array(img); x0,y0,x1,y1=box
    reg=a[y0:y1,x0:x1].astype(np.float32)
    # el color del traje: mediana de los pixeles azules de la caja
    hh=np.array(img.crop(box).convert('HSV')).astype(np.float32)
    ok=(abs(hh[...,0]-newh)<12)&(hh[...,1]>70)
    med=np.median(reg[ok],axis=0) if ok.any() else col
    noise=np.random.default_rng(1).normal(0,2.2,reg.shape[:2])[...,None]
    fill=np.clip(med+noise,0,255)
    msk=Image.new('L',(x1-x0,y1-y0),0); ImageDraw.Draw(msk).rectangle((3,3,x1-x0-4,y1-y0-4),fill=255); msk=np.array(msk.filter(ImageFilter.GaussianBlur(2))).astype(np.float32)[...,None]/255
    a[y0:y1,x0:x1]=(reg*(1-msk)+fill*msk).astype(np.uint8); return Image.fromarray(a)
im2=patch(im2,(486,636,552,716),None)
star(im2,519,678,31)
im2=patch(im2,(838,416,912,466),None)
star(im2,866,440,19,sc=0.92)
im2.save('hero_azul.jpg',quality=95)
im2.crop((440,600,620,740)).resize((540,420)).save('z1.png'); im2.crop((780,380,960,500)).resize((540,360)).save('z2.png')
