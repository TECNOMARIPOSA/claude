import numpy as np, cv2, sys
from PIL import Image
W,H=1080,1920
def build(src,out,y_off=200):
    im=Image.open(src).convert('RGB')
    img=im.resize((W,int(im.height*W/im.width)),Image.LANCZOS);h=img.height
    a=np.array(img).astype(np.float32)
    canvas=np.zeros((H,W,3),np.float32)
    top=cv2.GaussianBlur(a[:14].mean(axis=0).reshape(1,W,3),(0,0),sigmaX=160).reshape(W,3)
    bot=cv2.GaussianBlur(a[-14:].mean(axis=0).reshape(1,W,3),(0,0),sigmaX=160).reshape(W,3)
    canvas[:y_off]=top;canvas[y_off+h:]=bot;canvas[y_off:y_off+h]=a
    blur=cv2.GaussianBlur(canvas,(0,0),sigmaX=30,sigmaY=30)
    mask=np.zeros((H,W),np.float32);mask[:y_off]=1;mask[y_off+h:]=1
    mask=cv2.GaussianBlur(mask,(0,0),sigmaX=18,sigmaY=18);mask[y_off+30:y_off+h-30]=0
    res=canvas*(1-mask[...,None])+blur*mask[...,None]
    Image.fromarray(np.clip(res,0,255).astype(np.uint8)).save(out)
if __name__=='__main__': build(sys.argv[1],sys.argv[2])
