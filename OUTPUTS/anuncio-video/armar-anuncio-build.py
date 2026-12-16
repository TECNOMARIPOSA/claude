import subprocess,os
from PIL import Image,ImageDraw,ImageFont,ImageFilter
W=1080
IM='/home/user/claude/OUTPUTS/imagenes-cuentos-de-tela/web/'
seg=[ # (img, t0, t1)
 (IM+'22-bono6-materiales-e-impresion.jpg',3.04,6.0),
 (IM+'04-casita-tapa-con-munecos.jpg',6.0,9.0),
 (IM+'18-bono2-primer-proyecto-costura.jpg',9.0,12.0),
 (IM+'23-paso1-imprimi.jpg',12.0,14.2),
 ('pdf-17.png',14.2,16.8),
 (IM+'19-bono3-a-mano-sin-maquina.jpg',16.8,18.8),
 (IM+'24-paso2-corta-cose-pega.jpg',18.8,20.5),
 ('pdf-11.png',20.5,23.0),
 (IM+'25-paso3-juga-regala-vende.jpg',23.0,25.2),
 (IM+'21-bono5-etiquetas-y-tarjetas.jpg',25.2,27.5),
 (IM+'01-hero-pack-4-libros.jpg',27.5,33.0)]
fb=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',46)
def window(path,i,cta=False):
    im=Image.open(path).convert('RGB')
    bg=im.copy();r=max(W/bg.width,W/bg.height);bg=bg.resize((int(bg.width*r)+1,int(bg.height*r)+1))
    l=(bg.width-W)//2;t=(bg.height-W)//2;bg=bg.crop((l,t,l+W,t+W)).filter(ImageFilter.GaussianBlur(28))
    bg=Image.blend(bg,Image.new('RGB',(W,W),(255,255,255)),0.25)
    box=W-120 if cta else W
    r=min(box/im.width,box/im.height);fg=im.resize((int(im.width*r),int(im.height*r)),Image.LANCZOS)
    y=(W-fg.height)//2-(55 if cta else 0)
    bg.paste(fg,((W-fg.width)//2,y))
    if cta:
        d=ImageDraw.Draw(bg);bw,bh=560,92;x0=(W-bw)//2;y0=W-bh-34
        d.rounded_rectangle([x0,y0,x0+bw,y0+bh],radius=46,fill=(255,138,61),outline=(255,255,255),width=5)
        tw=d.textlength('Ver más detalles',font=fb);d.text(((W-tw)/2,y0+20),'Ver más detalles',font=fb,fill=(255,255,255))
    p=f'win{i}.png';bg.save(p);return p
parts=[]
# avatar
subprocess.run(['ffmpeg','-v','error','-y','-i','/home/user/claude/OUTPUTS/anuncio-video/clip-avatar-3s-sincronizado.mp4','-an','-vf','scale=1080:1080,fps=30','-t','3.04','-pix_fmt','yuv420p','s00.mp4'],check=True);parts.append('s00.mp4')
for i,(p,a,b) in enumerate(seg,1):
    w=window(p,i,cta=(i==len(seg)));d=b-a;n=round(d*30)
    z='min(zoom+0.0006,1.12)' if i%2 else 'if(eq(on,1),1.12,max(zoom-0.0006,1.0))'
    subprocess.run(['ffmpeg','-v','error','-y','-loop','1','-i',w,'-vf',f"scale=2160:2160,zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s=1080x1080:fps=30","-frames:v",str(n),'-pix_fmt','yuv420p',f's{i:02d}.mp4'],check=True);parts.append(f's{i:02d}.mp4')
open('list.txt','w').write(''.join(f"file '{p}'\n" for p in parts))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','list.txt','-c','copy','media.mp4'],check=True)
print('ok')
