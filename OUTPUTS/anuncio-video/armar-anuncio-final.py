import subprocess
F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
caps=[(0,3.05,'Puedes hacer este libro casita','de tela con su muñequito'),
(3.05,4.95,'en solo un fin de semana',''),
(4.95,8.8,'usando retazos de tela o fieltro','que ya tenés en casa'),
(9.0,11.7,'Si nunca cosiste,','no te preocupes'),
(11.8,16.4,'Con los patrones en PDF y las','instrucciones lo armás paso a paso'),
(16.8,20.4,'Se cose a mano, a máquina','o se pega con pegamento para tela'),
(20.4,22.9,'y cada paso bien explicado',''),
(23.0,26.0,'Es un regalo hecho a mano,','lleno de cariño'),
(26.2,27.5,'¿O hasta puedes venderlo?',''),
(27.5,33.0,'Conseguí tus patrones hoy dando clic','en ver más detalles y empezá a coser')]
def dt(txt,i,j,a,b,y,color,size=44):
    fn=f'c{i}_{j}.txt';open(fn,'w').write(txt)
    return f"drawtext=fontfile={F}:textfile={fn}:fontsize={size}:fontcolor={color}:borderw=5:bordercolor=0x1b3a78:x=(w-text_w)/2:y={y}:enable='between(t,{a},{b})'"
def chain(y1,y2):
    out=[]
    for i,(a,b,l1,l2) in enumerate(caps):
        if l1: out.append(dt(l1,i,1,a,b,y1 if l2 else (y1+35),'white'))
        if l2: out.append(dt(l2,i,2,a,b,y2,'0xffd23f'))
    return ','.join(out)
# 9:16
fc=("color=c=0xbfe1f5:s=1080x1920:d=33[bg];[bg][0:v]overlay=0:420[v1];"
    "[2:v]scale=150:-1[logo];[v1][logo]overlay=(W-w)/2:120[v2];"
    f"[v2]drawtext=fontfile={F}:text='Mundo Pequeños':fontsize=52:fontcolor=0x1b3a78:x=(w-text_w)/2:y=290,{chain(1555,1620)}[v]")
subprocess.run(['ffmpeg','-v','error','-y','-i','media.mp4','-i','/tmp/claude-0/s/664779842262/scratchpad/ad/voz.mp3','-i','/home/user/claude/OUTPUTS/mundo-pequenos-fb/icono-original.png','-filter_complex',fc,'-map','[v]','-map','1:a','-c:v','libx264','-pix_fmt','yuv420p','-crf','21','-c:a','aac','-b:a','160k','-t','33','anuncio-9x16.mp4'],check=True)
# 1:1
fc=("color=c=0xbfe1f5:s=1080x1080:d=33[bg];[0:v]scale=880:880[m];[bg][m]overlay=100:0[v1];[2:v]scale=100:-1[logo];[v1][logo]overlay=W-w-14:14[v2];"
    f"[v2]{chain(895,962)}[v]")
subprocess.run(['ffmpeg','-v','error','-y','-i','media.mp4','-i','/tmp/claude-0/s/664779842262/scratchpad/ad/voz.mp3','-i','/home/user/claude/OUTPUTS/mundo-pequenos-fb/icono-original.png','-filter_complex',fc,'-map','[v]','-map','1:a','-c:v','libx264','-pix_fmt','yuv420p','-crf','21','-c:a','aac','-b:a','160k','-t','33','anuncio-1x1.mp4'],check=True)
print('ok')
