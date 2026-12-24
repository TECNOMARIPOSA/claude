# Moldes originales de los 39 personajes nuevos (REC_02, REC_04 y VAL_01).
# Usa las piezas de generar_moldes.py (cabeza en cruz, torso, tubos, solapas, sombreros 3D).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import generar_moldes as G
from generar_moldes import *   # noqa
from reportlab.lib.utils import ImageReader

HERE = os.path.dirname(os.path.abspath(__file__))
FACES2 = os.path.join(HERE, 'caras2', 'listas')
_cache = {}
def face2(slug):
    if slug not in _cache: _cache[slug] = ImageReader(os.path.join(FACES2, slug + '.png'))
    return _cache[slug]
def border2(slug):
    im = Image.open(os.path.join(FACES2, slug + '.png')).convert('RGB').resize((64, 64))
    px = []
    for i in range(64):
        for j in (0, 1, 62, 63): px += [im.getpixel((i, j)), im.getpixel((j, i))]
    return tuple(sum(p[k] for p in px) / len(px) / 255 for k in range(3))

# ---- paleta ----
DSK = C('7A4A2E'); TAN = C('C98B5E'); PEACH = C('F6C9A0'); PALE = C('F8D8BE')
GOLD = C('E8B84A'); PNK = C('F06FA8'); LPNK = C('F77FB5'); MINT = C('5FCFA8'); TURQ = C('35C2B0'); LIME = C('9BDB2E')
BLK2 = C('1E1A1A'); VIO = C('7B4CC2'); SKYB = C('7FC3F2'); BLU = C('2F6FD6'); RED2 = C('E5484D'); WHT = C('FFFFFF')
SIL = C('C9D2DE'); CHST = C('7A4B2A'); GRN = C('3DAA55')

def person(skin, hair, dress, legs=None, shoes=None, torso_deco=None, arm=None):
    return Spec(head=skin, cover=(hair, 'hair'), torso=dress, torso_front=torso_deco, legs=legs or dress,
                arm=arm or skin, arm_tip=skin, leg=legs or dress, leg_tip=shoes or skin, skin_char=True)
def animal(slug, belly=None, tip=None, torso=None, legcol=None):
    return Spec(animal=True, belly=belly, tipc=tip, torsoc=torso, legc=legcol)

WINGS = lambda col, col2: ('Alas', 30, 34, 'wing', col, col2, 2)
WAND = ('Varita', 18, 30, 'star_wand', YEL, YEL, 1)
def EARS(c1, c2, n=2, w=14, h=12): return ('Orejas', w, h, 'ear', c1, c2, n)
def TAIL(c1, c2, h=32): return ('Cola', 12, h, 'tail', c1, c2, 1)

# entradas: (slug, nombre, spec, accesorios, sombreros, extra)
def crown(col, gem): return ('crown', col, gem)
E = []
def add(slug, nombre, spec, accs=(), hats=(), long=False): E.append(dict(slug=slug, name=nombre, spec=spec, accs=list(accs), hats=list(hats), long=long))

# REC_04
add('r4_princesa_trenza', 'Princesa de la trenza', person(PEACH, GOLD, PNK, shoes=LPNK), [('Trenza', 12, 36, 'tail', GOLD, GOLD, 1)], [crown(YEL, RED2)])
add('r4_hada_magenta', 'Hada magenta', person(PEACH, C('C03A9A'), VIO, shoes=C('B79BEB')), [WINGS(C('BFE6FF'), C('E6F5FF')), WAND])
add('r4_princesa_tiara', 'Princesa de la tiara', person(PALE, C('F3E7B0'), SKYB, shoes=WHT), [], [crown(SIL, BLU)])
add('r4_nena_flor_rosa', 'Nena de la flor rosa', person(DSK, BLK2, MINT, shoes=DSK), [('Flor rosa', 14, 14, 'knob', LPNK, YEL, 1)])
add('r4_nena_flores_rojas', 'Nena de las flores rojas', person(TAN, BLK2, RED2, shoes=TAN), [('Flores', 12, 12, 'knob', RED2, ORG, 3)])
add('r4_hada_pelo_negro', 'Hada de pelo negro', person(TAN, BLK2, C('F7D23F'), shoes=TAN), [WINGS(C('FFF3B0'), C('FFFBE0')), WAND])
# REC_02
add('r2_princesa_miel', 'Princesa miel', person(PEACH, C('D9A441'), LPNK, shoes=PNK), [], [crown(YEL, RED2)])
add('r2_nena_afro_turquesa', 'Nena de los chonguitos', person(DSK, BLK2, TURQ, shoes=DSK), [('Chonguitos', 16, 16, 'knob', BLK2, TURQ, 2)])
add('r2_nena_bob_lavanda', 'Nena de la vincha lavanda', person(PALE, BLK2, VIO, shoes=WHT), [], [crown(SIL, C('B79BEB'))])
add('r2_hada_fucsia', 'Hada fucsia', person(PEACH, C('E0148C'), LIME, shoes=GRN), [WINGS(C('C8F0A0'), C('E8FFD0')), WAND])
# VAL_01 · animales
add('v_zorro_rojo', 'Zorro rojo', Spec(animal=True, torsoc=C('C8392B'), belly=C('FFE9D0'), tipc=C('7A2A1E')), [EARS(C('C8392B'), C('FFE9D0')), TAIL(C('C8392B'), WHT)])
add('v_zorro_naranja', 'Zorro naranja', Spec(animal=True, torsoc=C('EE7A1E'), belly=C('FFE9D0'), tipc=C('7A3A12')), [EARS(C('EE7A1E'), C('FFE9D0')), TAIL(C('EE7A1E'), WHT)])
add('v_zorro_cejas', 'Zorro de las cejas', Spec(animal=True, torsoc=C('F26E1A'), belly=WHT, tipc=C('7A3A12')), [EARS(C('F26E1A'), WHT), TAIL(C('F26E1A'), WHT)])
add('v_osito_naranja', 'Osito naranja', Spec(animal=True, torsoc=C('F0A860'), belly=C('FFE9D0'), tipc=C('C77A2E')), [EARS(C('F0A860'), C('FFE9D0')), ('Colita', 10, 10, 'knob', C('F0A860'), C('F0A860'), 1)])
add('v_pinguino_azul', 'Pingüino azul', Spec(animal=True, torsoc=BLU, belly=WHT, tipc=ORG, legc=ORG), [('Aletas', 14, 26, 'fin', BLU, BLU, 2), ('Pico (decoración)', 10, 8, 'spike', ORG, ORG, 1)])
add('v_oso_chocolate', 'Oso chocolate', Spec(animal=True, torsoc=C('6B3E1E'), belly=C('C9A27A'), tipc=C('3C2412')), [EARS(C('6B3E1E'), C('C9A27A')), ('Colita', 10, 10, 'knob', C('6B3E1E'), C('6B3E1E'), 1)])
add('v_oso_caramelo', 'Oso caramelo', Spec(animal=True, torsoc=GRN, belly=None, tipc=C('B0732E'), legc=C('B0732E')), [EARS(C('B0732E'), C('F0D2A8')), ('Colita', 10, 10, 'knob', C('B0732E'), C('B0732E'), 1)])
# VAL_01 · personas
add('v_chico_pelo_verde', 'Chico de pelo verde', person(PEACH, C('4CB84A'), C('9ED86A'), legs=BLU, shoes=C('2A4F9C'), torso_deco=lambda c, r: rect(c, r[0] + r[2]*.15, r[1] + r[3]*.45, r[2]*.7, r[3]*.55, BLU)), [('Tirantes (decoración)', 14, 14, 'knob', BLU, BLU, 1)])
add('v_duende', 'Duende', person(PEACH, C('C8571E'), GRN, legs=BRN, shoes=C('3C2412')), [('Orejas de duende', 12, 14, 'spike', PEACH, PEACH, 2)], [('cone', GRN, 48, 172)])
add('v_nena_pelo_rojo', 'Nena de pelo rojo', person(PEACH, C('D6321E'), BLU, shoes=C('B8321E')), [('Moños', 14, 12, 'knob', BLU, BLU, 2)])
add('v_pirata_parche_der', 'Pirata de parche derecho', person(PEACH, C('6B3E1E'), WHT, legs=BRN, shoes=BLK2, torso_deco=lambda c, r: stripes(c, r, BLU, (.1, .3, .5, .7), .1)), [('Espada', 12, 36, 'sword', GRY, GRY, 1)], [('lid', BLU, BLU, WHT)])
add('v_pirata_capitan', 'Capitán pirata', person(PEACH, BLK2, C('8E1B2E'), legs=BLK2, shoes=BLK2, torso_deco=lambda c, r: [rect(c, r[0] + r[2]*.45, r[1], r[2]*.1, r[3], YEL)]), [('Espada', 12, 36, 'sword', GRY, GRY, 1)], [('lid', BLK2, BLK2, None), ('crown_gold', None)])
add('v_princesa_coleta', 'Princesa de la coleta', person(PEACH, C('F2CB5A'), C('F7D23F'), shoes=YEL), [('Coleta', 12, 34, 'tail', C('F2CB5A'), C('F2CB5A'), 1)], [crown(YEL, BLU)])
add('v_hada_celeste', 'Hada celeste', person(PEACH, C('8FD3F0'), C('35B6C2'), shoes=C('7FC3F2')), [WINGS(C('BFE6FF'), C('E6F5FF')), WAND])
add('v_caballera', 'Caballera', Spec(animal=True, torsoc=C('9AA5B5'), belly=C('B8C2CF'), tipc=C('6E7A8C'), legc=C('7C8796')), [('Penacho', 12, 26, 'plume', C('7B4CC2'), C('7B4CC2'), 1), ('Escudo', 24, 28, 'shield', RED2, RED2, 1)], [('lid', C('9AA5B5'), C('B8C2CF'), None)])
add('v_nena_castana', 'Nena de pelo castaño', person(PALE, C('7A4B2A'), LPNK, shoes=PNK), [('Moño rosa', 16, 12, 'knob', LPNK, LPNK, 1)])
add('v_bebe_rosa', 'Bebé', person(C('F6B3C0'), C('C9A27A'), SKYB, shoes=C('F6B3C0')), [('Rulito', 10, 14, 'tail', C('C9A27A'), C('C9A27A'), 1)])
# criaturas
add('v_pollito', 'Pollito', Spec(animal=True, torsoc=C('F7D23F'), belly=C('FFF0A0'), tipc=ORG, legc=ORG), [('Alitas', 22, 24, 'wing', C('F7D23F'), C('FFF0A0'), 2), ('Penacho', 12, 14, 'spike', ORG, ORG, 1)])
add('v_monstruo_celeste', 'Monstruo celeste', Spec(animal=True, torsoc=C('7FC8EC'), belly=WHT, tipc=C('4FA3CF')), [('Cuernitos', 12, 16, 'spike', WHT, WHT, 2), TAIL(C('7FC8EC'), WHT, 22)])
add('v_monstruo_verde', 'Monstruo verde', Spec(animal=True, torsoc=C('86C61B'), belly=C('C5E98A'), tipc=C('5E8F10')), [('Cuernitos', 12, 16, 'spike', C('5E8F10'), C('5E8F10'), 2), TAIL(C('86C61B'), C('5E8F10'), 24)])
add('v_dino_bebe', 'Dino bebé', Spec(animal=True, torsoc=C('27A5A0'), belly=C('F5E3B8'), tipc=C('F28B30')), [('Cresta', 12, 14, 'spike', ORG, ORG, 4), TAIL(C('27A5A0'), ORG, 36)])
add('v_gato_rosa', 'Gato rosa', Spec(animal=True, torsoc=C('F5B5D6'), belly=WHT, tipc=C('B060A8')), [EARS(C('F5B5D6'), C('B060A8')), TAIL(C('F5B5D6'), C('B060A8'), 36)])
# robots
add('v_robot_gris', 'Robot gris', Spec(animal=True, torsoc=C('9AA5B5'), belly=C('6E7A8C'), tipc=C('3A4A66')), [('Antena', 12, 24, 'antenna', YEL, YEL, 1), ('Tornillos', 9, 9, 'knob', SIL, GRY, 2)])
add('v_robot_azul', 'Robot azul', Spec(animal=True, torsoc=C('9CC1D8'), belly=C('6F9CB8'), tipc=ORG), [('Antena', 12, 24, 'antenna', ORG, ORG, 1), ('Tornillos', 9, 9, 'knob', SIL, GRY, 2)])
add('v_robot_visor', 'Robot del visor', Spec(animal=True, torsoc=C('A9A296'), belly=YEL, tipc=C('3A4A66')), [('Antena', 12, 24, 'antenna', YEL, YEL, 1), ('Tornillos', 9, 9, 'knob', SIL, GRY, 2)])
# castillos y cohetes
add('v_castillo_blanco', 'Castillo blanco', Spec(animal=True, torsoc=C('C9D0D8'), belly=None, tipc=C('9AA5B5'), brick=True), [('Banderines', 18, 26, 'flag', BLU, BLU, 2)], [('almenas', C('C9D0D8'))])
add('v_castillo_arena', 'Castillo de arena', Spec(animal=True, torsoc=C('D9BC7A'), belly=None, tipc=C('B09550'), brick=True), [('Banderines', 18, 26, 'flag', YEL, YEL, 2)], [('almenas', C('D9BC7A'))])
add('v_cohete_blanco', 'Cohete blanco', Spec(animal=True, torsoc=WHT, belly=None, tipc=RED2, legc=ORG, rocket=C('E5484D')), [('Aletas', 22, 30, 'fin', RED2, RED2, 3), ('Punta del cohete', 16, 20, 'spike', RED2, RED2, 1)], long=True)
add('v_cohete_naranja', 'Cohete naranja', Spec(animal=True, torsoc=C('F2A33A'), belly=None, tipc=BLU, legc=YEL, rocket=BLU), [('Aletas', 22, 30, 'fin', BLU, BLU, 3), ('Punta del cohete', 16, 20, 'spike', BLU, BLU, 1)], long=True)

def make_spec(ent):
    s = Spec(ent['spec'])
    slug = ent['slug']
    if s.get('animal'):
        head = border2(slug); body = s.get('torsoc') or head
        if s.get('rocket'): head = body
        s['head'] = head; s['torso'] = body
        if s.get('belly') is not None:
            bel = s['belly']; s['torso_front'] = (lambda b: (lambda c, r: ell(c, r[0] + r[2]/2, r[1] + r[3]*.55, r[2]*.25, r[3]*.32, b)))(bel)
        if s.get('brick'): s['torso_front'] = lambda c, r: [bricks(c, r, C('7C8796')), rect(c, r[0] + r[2]*.32, r[1] + r[3]*.45, r[2]*.36, r[3]*.55, C('8B5A2B'))]
        if s.get('rocket'):
            rc = s['rocket']; s['torso_front'] = (lambda rc: (lambda c, r: [stripes(c, r, rc, (.08, .85), .08), ell(c, r[0] + r[2]*.5, r[1] + r[3]*.5, r[2]*.14, r[2]*.14, C('9ED8FF'), BLACK)]))(rc)
        tip = s.get('tipc') or body
        s['arm'] = body; s['arm_tip'] = tip; s['leg'] = s.get('legc') or body; s['leg_tip'] = tip
        s['legs'] = s['leg']
    return s

def hats_for(c, ent, spec):
    P = []
    for h in ent['hats']:
        kind = h[0]
        if kind == 'crown':
            col, gem = h[1], h[2]
            P.append(('Corona', 176, 30, lambda ox, oy, col=col, gem=gem: crown_tube(c, ox, oy, 42, 8, 3, 8, col, gem)))
        elif kind == 'crown_gold': continue
        elif kind == 'almenas':
            col = h[1]; P.append(('Almenas (se pegan arriba)', 176, 30, lambda ox, oy, col=col: crown_tube(c, ox, oy, 42, 8, 3, 8, col, None, tri=False)))
        elif kind == 'lid':
            top, side, dot = h[1], h[2], h[3]
            def deco(c_, cl, dot=dot):
                if dot: [ell(c_, cl['top'][0] + cl['top'][2]*fx, cl['top'][1] + cl['top'][3]*fy, 1.8, 1.8, dot) for fx, fy in ((.2, .2), (.5, .3), (.8, .2), (.3, .6), (.7, .6), (.5, .85), (.15, .85), (.85, .85))]
            title = 'Gorro / tapa' if not dot else 'Pañuelo'
            P.append((title, 66, 66, lambda ox, oy, top=top, side=side, deco=deco: lid(c, ox, oy, 43, 12, top, side, deco)))
        elif kind == 'cone':
            col, R, circ = h[1], h[2], h[3]
            P.append(('Gorro de duende (cono)', int(2*R*0.95) + 8, R + 12, lambda ox, oy, col=col, R=R, circ=circ: cone(c, ox, oy, R, circ, col, None, False)))
    return P

def page_body2(c, ent, spec, n, total):
    slug, name = ent['slug'], ent['name']
    c.saveState(); c.translate(0, PH*mm); c.scale(mm, -mm)
    hs = 42
    def hp(k, r):
        draw_face_cell(c, spec, k, r)
        if k == 'front': draw_img(c, face2(slug), r)
    hw, hh = cross(c, 14, 12, hs, hs, hs, hp)
    if not ent['long']: torso(c, 22, 12 + hh + 10, 32, 18, 34, spec)
    ox = 148
    limb(c, ox, 18, 11, 30, spec.get('arm', WHITE), spec.get('arm_tip', SKIN), .28)
    limb(c, ox, 62, 11, 30, spec.get('arm', WHITE), spec.get('arm_tip', SKIN), .28)
    limb(c, ox, 108, 11, 26, spec.get('leg', WHITE), spec.get('leg_tip', BLACK), .3)
    limb(c, ox, 148, 11, 26, spec.get('leg', WHITE), spec.get('leg_tip', BLACK), .3)
    c.restoreState()
    c.setFillColorRGB(.1, .1, .1); c.setFont('Helvetica-Bold', 14); c.drawString(104*mm, (PH - 232)*mm, name)
    c.setFont('Helvetica', 7.5)
    lines = ['Hoja 1 de 2: cuerpo.', 'Línea negra continua: cortar.', 'Línea punteada: doblar hacia adentro.', 'Solapas grises: llevan el pegamento.', 'Cabeza: 1 · Torso: 1 · Brazos: 2 · Piernas: 2', 'Papel ilustración 150–200 g, sin escalar.']
    if ent['long']: lines.insert(1, 'El torso largo está en la hoja 2.')
    for i, t in enumerate(lines): c.drawString(104*mm, (PH - 239 - i*4.4)*mm, t)
    c.setFont('Helvetica-Bold', 8); c.drawRightString(200*mm, 10*mm, f'{n:02d} / {total}')
    c.showPage()

def page_acc2(c, ent, spec, n, total):
    name = ent['name']
    c.saveState(); c.translate(0, PH*mm); c.scale(mm, -mm)
    pieces = []
    if ent['long']:
        pieces.append(('Torso largo (doble)', 18*2 + 32, 18*2 + 68*2, lambda ox, oy: torso(c, ox, oy, 32, 18, 68, spec)))
    pieces += hats_for(c, ent, spec)
    for A in ent['accs']:
        title, w, h, shape, col, col2, cnt = A[:7]; side = A[7] if len(A) > 7 else 'bottom'
        for k in range(cnt):
            t = f'{title}' + (f' ({k+1}/{cnt})' if cnt > 1 else '')
            pieces.append((t, max(w, 18) + 4, h + 12, (lambda ox, oy, w=w, h=h, shape=shape, col=col, col2=col2, side=side: flat(c, ox, oy + (7 if side == 'top' else 0), w, h, shape, col, col2, side))))
    if not pieces:
        pass
    pack_pieces(c, pieces)
    c.restoreState()
    c.setFillColorRGB(.1, .1, .1); c.setFont('Helvetica-Bold', 14); c.drawString(14*mm, (PH - 12)*mm, f'{name} · accesorios')
    c.setFont('Helvetica', 7.5)
    c.drawString(14*mm, 10*mm, 'Hoja 2 de 2: piezas con solapa gris. Pegá cada pieza por su solapa (línea punteada = doblez).')
    c.setFont('Helvetica-Bold', 8); c.drawRightString(200*mm, 10*mm, f'{n:02d} / {total}')
    c.showPage()

def cover2(c):
    c.setFont('Helvetica-Bold', 22); c.drawString(20*mm, (PH - 30)*mm, 'Moldes de papel · 39 personajes más')
    c.setFont('Helvetica', 11)
    for i, l in enumerate(['Colección Mundo Papel · diseños originales (caras ilustradas con IA).', '', 'Cada personaje tiene 2 hojas A4: (1) cuerpo y (2) accesorios y sombrero.',
                           'Imprimí al 100% (sin ajustar a la página), en papel de 150 a 200 g.',
                           'Cortá por la línea negra, doblá por las punteadas y pegá las solapas grises.',
                           'Armá primero la cabeza, después el torso, y por último brazos y piernas.', '', 'Personajes:']):
        c.drawString(20*mm, (PH - 45 - i*6.5)*mm, l)
    c.setFont('Helvetica', 9.5)
    for i, e in enumerate(E):
        col, row = i // 20, i % 20
        c.drawString((22 + col*90)*mm, (PH - 105 - row*7.2)*mm, f"{i+1:02d}  {e['name']}")
    c.showPage()

def build_rv(path):
    c = canvas.Canvas(path, pagesize=(PW*mm, PH*mm))
    c.setTitle('Moldes de papel — 39 personajes más'); c.setAuthor('Mundo Papel')
    cover2(c)
    for i, ent in enumerate(E, 1):
        spec = make_spec(ent)
        page_body2(c, ent, spec, i, len(E)); page_acc2(c, ent, spec, i, len(E))
    c.save()

if __name__ == '__main__':
    build_rv(sys.argv[1] if len(sys.argv) > 1 else 'MOLDES-REC-VAL.pdf')
