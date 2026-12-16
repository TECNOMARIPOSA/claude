import math
from shapely.geometry import Polygon, box, Point
from shapely.affinity import scale, translate
from shapely.ops import unary_union
from reportlab.lib.units import cm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor, black, white
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle

F='/usr/share/fonts/truetype/crosextra/'
pdfmetrics.registerFont(TTFont('T',F+'Carlito-Regular.ttf'))
pdfmetrics.registerFont(TTFont('TB',F+'Carlito-Bold.ttf'))
pdfmetrics.registerFont(TTFont('TI',F+'Carlito-Italic.ttf'))
pdfmetrics.registerFont(TTFont('TBI',F+'Carlito-BoldItalic.ttf'))
pdfmetrics.registerFont(TTFont('H',F.replace('crosextra','crosextra')+'Caladea-Bold.ttf'))
from reportlab.pdfbase.pdfmetrics import registerFontFamily
registerFontFamily('T',normal='T',bold='TB',italic='TI',boldItalic='TBI')

BLUE=HexColor('#35639c'); PINK=HexColor('#d9748f'); MUST=HexColor('#e0a82e'); CREAM=HexColor('#fbf5ea')
INK=HexColor('#33332f'); GREY=HexColor('#7a766d'); SAGE=HexColor('#6f9a6b'); SOFTBLUE=HexColor('#e6eef8'); SOFTPINK=HexColor('#fbe9ee')
P=lambda v: v*cm

# ---------- geometry ----------
def norm(g):
    x0,y0,_,_=g.bounds; return translate(g,-x0,-y0)
def _arc(cx,cy,r,a0,a1,n=10):
    if r<=0: return [(cx,cy)]
    return [(cx+r*math.cos(math.radians(a0+(a1-a0)*i/n)), cy+r*math.sin(math.radians(a0+(a1-a0)*i/n))) for i in range(n+1)]
def rpoly(w,h,tl=0.4,tr=None,br=None,bl=None):
    tr=tl if tr is None else tr; br=tl if br is None else br; bl=tl if bl is None else bl
    pts=_arc(bl,bl,bl,180,270)+_arc(w-br,br,br,270,360)+_arc(w-tr,h-tr,tr,0,90)+_arc(tl,h-tl,tl,90,180)
    return Polygon(pts)
def ell(w,h):
    return norm(scale(Point(0,0).buffer(1,48),w/2,h/2))
def trap(bw,tw,h):
    return Polygon([(0,0),(bw,0),((bw+tw)/2,h),((bw-tw)/2,h)])
def leaf(h,w):
    n=24; r=[]; l=[]
    for i in range(n+1):
        t=i/n; half=w/2*math.sin(math.pi*t)**0.85
        r.append((w/2+half,t*h)); l.append((w/2-half,t*h))
    return Polygon(r+l[::-1])
def arch(w,h):
    return norm(unary_union([box(0,0,w,h-w/2),Point(w/2,h-w/2).buffer(w/2,48)]))
def curtain(w,h,wave=0.5):
    pts=[(0,h),(w,h)]
    for i in range(0,21):
        x=w-w*i/20; pts.append((x,wave+wave*math.sin(i/20*math.pi*2.5)*0.7))
    return Polygon(pts)
def poly(pts): return Polygon(pts)
def semicircle(w,h):
    return norm(scale(Point(0,0).buffer(1,48),w/2,h).intersection(box(-w,-h,w,0)))
def tri(w,h): return Polygon([(0,h),(w,h),(w/2,0)])
def ring_half(w,h,iw,ih):
    e=ell(w,h); i=translate(ell(iw,ih),(w-iw)/2,(h-ih)/2+0.15)
    return norm(e.difference(i).intersection(box(0,0,w,h/2+0.4)))

# ---------- drawing ----------
def path_of(c,g,ox,oy):
    p=c.beginPath()
    def ring(coords):
        co=list(coords); p.moveTo(P(ox+co[0][0]),P(oy+co[0][1]))
        for x,y in co[1:]: p.lineTo(P(ox+x),P(oy+y))
        p.close()
    geoms=getattr(g,'geoms',[g])
    for gg in geoms:
        ring(gg.exterior.coords)
        for it in gg.interiors: ring(it.coords)
    return p
def draw_poly(c,g,ox,oy,fill=None,stroke=INK,lw=1.0,dash=None):
    p=path_of(c,g,ox,oy)
    c.setLineWidth(lw); c.setStrokeColor(stroke)
    if dash: c.setDash(*dash)
    else: c.setDash()
    if fill is not None: c.setFillColor(fill)
    c.drawPath(p,stroke=1,fill=1 if fill is not None else 0); c.setDash()
def draw_piece(c,g,ox,oy,seam=False):
    draw_poly(c,g,ox,oy,stroke=INK,lw=1.2)
    if seam:
        s=g.buffer(-0.5,join_style=1)
        if not s.is_empty: draw_poly(c,s,ox,oy,stroke=GREY,lw=0.6,dash=(2,2))

# ---------- text ----------
def style(size=11,lead=None,font='T',color=INK,align=0,**k):
    return ParagraphStyle('s',fontName=font,fontSize=size,leading=lead or size*1.32,textColor=color,alignment=align,**k)
def text(c,x,ytop,w,html,size=11,lead=None,font='T',color=INK,align=0):
    p=Paragraph(html,style(size,lead,font,color,align)); _,h=p.wrapOn(c,P(w),P(60))
    p.drawOn(c,P(x),P(ytop)-h); return ytop-h/cm
def bullets(c,x,ytop,w,items,size=11,gap=0.16,mark='•'):
    y=ytop
    for it in items:
        c.setFillColor(PINK); c.setFont('TB',size); c.drawString(P(x),P(y)-size*0.95,mark)
        y=text(c,x+0.5,y,w-0.5,it,size)-gap
    return y
def numbered(c,x,ytop,w,items,size=11,gap=0.25,start=1):
    y=ytop
    for i,it in enumerate(items,start):
        c.setFillColor(BLUE); c.circle(P(x+0.32),P(y)-size*0.5,P(0.33),stroke=0,fill=1)
        c.setFillColor(white); c.setFont('TB',size-1); c.drawCentredString(P(x+0.32),P(y)-size*0.5-size*0.16,str(i))
        y=text(c,x+0.9,y,w-0.9,it,size)-gap
    return y
