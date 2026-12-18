# Helpers compartidos por los bonos (se importa después de common)
from common import *
def fig_label(x,y,t):
    c.setFont('TB',9.5); c.setFillColor(BLUE); c.drawString(P(x),P(y),t)
def frame(x,y,w=5.4,h=3.2):
    c.setFillColor(HexColor('#fffdf8')); c.setStrokeColor(GREY); c.setLineWidth(.8); c.rect(P(x),P(y-h),P(w),P(h),stroke=1,fill=1)
def d_running(x,y):
    frame(x,y); c.setStrokeColor(HexColor('#cfe0f4')); c.setLineWidth(10); c.line(P(x+.3),P(y-1.6),P(x+5.1),P(y-1.6))
    c.setStrokeColor(INK); c.setLineWidth(1.6)
    for i in range(6): c.line(P(x+.5+i*.8),P(y-1.6),P(x+.5+i*.8+.4),P(y-1.6))
def d_back(x,y):
    frame(x,y); c.setStrokeColor(HexColor('#cfe0f4')); c.setLineWidth(10); c.line(P(x+.3),P(y-1.6),P(x+5.1),P(y-1.6))
    c.setStrokeColor(INK); c.setLineWidth(1.6)
    for i in range(6): c.line(P(x+.5+i*.7),P(y-1.6),P(x+.5+i*.7+.7),P(y-1.6))
    c.setFillColor(PINK); c.setFont('TB',7); c.drawString(P(x+.5),P(y-2.6),'adelante y atrás')
def d_blanket(x,y):
    frame(x,y); c.setFillColor(HexColor('#f8d6df')); c.rect(P(x+.4),P(y-2.6),P(4.6),P(1.8),stroke=0,fill=1)
    c.setStrokeColor(INK); c.setLineWidth(1.3); c.line(P(x+.4),P(y-.8),P(x+5.0),P(y-.8))
    for i in range(7): c.line(P(x+.7+i*.65),P(y-.8),P(x+.7+i*.65),P(y-1.6))
def d_ladder(x,y):
    frame(x,y); c.setStrokeColor(HexColor('#cfe0f4')); c.setLineWidth(12); c.line(P(x+.3),P(y-1.0),P(x+5.1),P(y-1.0)); c.line(P(x+.3),P(y-2.2),P(x+5.1),P(y-2.2))
    c.setStrokeColor(INK); c.setLineWidth(1.0)
    for i in range(6): c.line(P(x+.5+i*.75),P(y-1.0),P(x+.9+i*.75),P(y-2.2))
def tech(y,title,steps,fn,h=3.4,w=12.2):
    fig_label(1.6,y,title)
    fn(14.2,y+0.2)
    yy=numbered(c,1.6,y-0.4,w,steps,size=10.5,gap=0.16)
    return min(yy,y-h)-0.4
def portada(libro,t1,t2,sub,img,imgbox=(2.2,6.6,16.6,11.0)):
    newpage(outline='Portada')
    c.setFillColor(BLUE); c.rect(0,P(H-7.6),P(W),P(7.6),stroke=0,fill=1)
    c.setFillColor(HexColor('#f6dfe5')); c.setFont('TB',11); c.drawCentredString(P(W/2),P(H-1.8),libro)
    c.setFillColor(white); c.setFont('H',36); c.drawCentredString(P(W/2),P(H-4.0),t1)
    if t2: c.drawCentredString(P(W/2),P(H-5.5),t2)
    c.setFont('T',13.5); c.drawCentredString(P(W/2),P(H-6.8),sub)
    x,y,w,h=imgbox
    c.drawImage(ImageReader(IMG+img),P(x),P(y),P(w),P(h),preserveAspectRatio=True)
    c.setFillColor(PINK); c.setFont('TB',13); c.drawCentredString(P(W/2),P(2.7),'Mundo Pequeños')
    footer()
def cierre():
    newpage('Para seguir',None,outline='Para seguir')
    y=H-3.4
    y=box_note(1.6,y,17.8,'Mundo Pequeños','© Mundo Pequeños. Todos los derechos reservados. Este bono es parte de la Colección de Cuentos de Tela y es para tu uso personal. No lo compartas, reenvíes ni revendas. Podés vender lo que cosas con los patrones.',col=SOFTPINK,edge=PINK)
    c.setFillColor(BLUE); c.setFont('H',20); c.drawCentredString(P(W/2),P(5.5),'¡Gracias por coser con nosotras!')
    c.setFillColor(GREY); c.setFont('T',11); c.drawCentredString(P(W/2),P(4.7),'Contanos cómo te quedó: Mundo Pequeños en Facebook')
    c.showPage(); c.save()
