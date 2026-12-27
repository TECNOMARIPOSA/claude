import numpy as np, cv2
im=cv2.imread('base.png'); H,W=im.shape[:2]
rgb=cv2.cvtColor(im,cv2.COLOR_BGR2RGB).astype(np.float32)
# 1) limpiar textos, vista previa y simbolos de la plantilla original
for (x0,y0,x1,y1) in ((0,0,W,200),(880,700,1135,1060),(900,596,W,700),(800,1650,W,H)):
    rgb[y0:y1,x0:x1]=250
# 2) fondo = blanco conectado al borde
near_white=(rgb.min(axis=2)>=232).astype(np.uint8)
n,lab=cv2.connectedComponents(near_white,connectivity=4)
bgid=set(np.unique(np.concatenate([lab[0,:],lab[-1,:],lab[:,0],lab[:,-1]])))-{0}
bg=np.isin(lab,list(bgid))
# 3) recolor por anclas (marron -> camello)
A_old={'M':(152,80,24),'D':(128,48,0),'T':(240,184,128)}
A_new={'M':(201,139,78),'D':(160,100,52),'T':(238,203,156)}
lum=lambda c:0.299*c[...,0]+0.587*c[...,1]+0.114*c[...,2]
L=lum(rgb)
def chroma(c):
    s=c.sum(axis=-1,keepdims=True)+1e-3; return c/s
ch=chroma(rgb)
names=list(A_old)
dist=np.stack([np.linalg.norm(ch-chroma(np.array(A_old[k],np.float32)),axis=2) for k in names],axis=2)
idx=dist.argmin(axis=2)
out=rgb.copy()
mask_col=(~bg)&(L>45)&(rgb.min(axis=2)<225)&(dist.min(axis=2)<0.09)
for i,k in enumerate(names):
    sel=mask_col&(idx==i)
    f=(L[sel]/lum(np.array(A_old[k],np.float32)))[:,None]
    out[sel]=np.clip(np.array(A_new[k],np.float32)[None,:]*f,0,255)
np.save('out0.npy',out); np.save('bg.npy',bg)
cv2.imwrite('camel_step1.png',cv2.cvtColor(out.astype(np.uint8),cv2.COLOR_RGB2BGR))
