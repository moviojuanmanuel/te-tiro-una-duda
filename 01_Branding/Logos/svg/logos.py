# Logos B «Globo» con texto convertido a curvas (Unbounded 800, -0.03em)
import io, os, uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
OUT='/home/claude/ttudgen/logos'
f=TTFont('node_modules/@fontsource-variable/unbounded/files/unbounded-latin-wght-normal.woff2')
f=instantiateVariableFont(f,{'wght':800}); f.flavor=None
buf=io.BytesIO(); f.save(buf); data=buf.getvalue()
UPM=f['head'].unitsPerEm; gs=f.getGlyphSet(); order=f.getGlyphOrder()
face=hb.Face(data); font=hb.Font(face)
asc=f['hhea'].ascent; xh=f['OS/2'].sxHeight
def text(s, size, x, y, fill, track=-0.03):
    """devuelve (svg_path, ancho). y = línea base."""
    b=hb.Buffer(); b.add_str(s); b.guess_segment_properties(); hb.shape(font,b)
    sc=size/UPM; pen=SVGPathPen(gs); cx=0
    for inf,pos in zip(b.glyph_infos,b.glyph_positions):
        tp=TransformPen(pen,(sc,0,0,-sc,x+(cx+pos.x_offset)*sc,y))
        gs[order[inf.codepoint]].draw(tp); cx+=pos.x_advance+track*UPM
    w=(cx-track*UPM)*sc
    return f'<path d="{pen.getCommands()}" fill="{fill}"/>', w
def bbox(s,size,track=-0.03):
    b=hb.Buffer(); b.add_str(s); b.guess_segment_properties(); hb.shape(font,b)
    sc=size/UPM; bp=BoundsPen(gs); cx=0
    for inf,pos in zip(b.glyph_infos,b.glyph_positions):
        gs[order[inf.codepoint]].draw(TransformPen(bp,(sc,0,0,-sc,(cx+pos.x_offset)*sc,0))); cx+=pos.x_advance+track*UPM
    return bp.bounds  # xmin,ymin(top),xmax,ymax(bottom) relativo a la base
def capH(size): return f['OS/2'].sCapHeight*size/UPM
def xH(size): return xh*size/UPM
B_,L,W,BN='#2340FF','#C6F432','#FFFFFF','#0A0F3D'
def iso(x,y,s,bub,q):
    k=s/200
    return f'<g transform="translate({x} {y}) scale({k:.4f})"><path d="M40 22 H160 Q186 22 186 48 V122 Q186 148 160 148 H96 L52 184 L60 148 H40 Q14 148 14 122 V48 Q14 22 40 22 Z" fill="{bub}"/><path d="M78 66 Q78 42 100 42 Q124 42 124 62 Q124 76 110 83 Q100 88 100 102 V106" fill="none" stroke="{q}" stroke-width="17" stroke-linecap="round" stroke-linejoin="round"/><circle cx="100" cy="128" r="10" fill="{q}"/></g>'
def svg(w,h,body,bg=None,title='te tiro una duda'):
    b=f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.0f}" width="{w:.0f}" height="{h:.0f}" role="img"><title>{title}</title>{b}{body}</svg>'
def stack(top,bub,on,bg=None,pad=60,knock=False):
    s1,s2=86,150
    p1,w1=text('te tiro una',s1,0,0,top)
    p2,w2=text('duda',s2,0,0,on)
    # caja del globo alrededor de «duda», medida sobre el contorno real
    x0,yt,x1,yb=bbox('duda',s2)
    px,py=38,30
    bw=(x1-x0)+2*px; bh=(yb-yt)+2*py
    y1=pad+capH(s1); gap=30
    by=y1+gap; bx=pad
    base2=by+py-yt
    tx=bx+px-x0
    tail=f'<path d="M{bx+78:.1f} {by+bh-24:.1f} H{bx+150:.1f} V{by+bh-1:.1f} L{bx+84:.1f} {by+bh+48:.1f} Z" fill="{bub}"/>'
    if knock:
        pk,_=text('duda',s2,0,0,'#000')
        mask=f'<defs><mask id="k" maskUnits="userSpaceOnUse"><rect x="0" y="0" width="4000" height="4000" fill="#fff"/><g transform="translate({tx:.1f} {base2:.1f})">{pk}</g></mask></defs>'
        body=f'{mask}<g transform="translate({pad} {y1})">{p1}</g><g mask="url(#k)"><rect x="{bx}" y="{by:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="{bh/2.6:.1f}" fill="{bub}"/>{tail}</g>'
    else:
        body=f'<g transform="translate({pad} {y1})">{p1}</g><rect x="{bx}" y="{by:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="{bh/2.6:.1f}" fill="{bub}"/>{tail}<g transform="translate({tx:.1f} {base2:.1f})">{p2}</g>'
    W_=max(w1,bw)+2*pad; H_=by+bh+44+pad
    return svg(W_,H_,body,bg)
def line(top,bub,on,isobub,isoq,bg=None,pad=40):
    s=52; isz=96
    p1,w1=text('te tiro una',s,0,0,top); p2,w2=text('duda',s,0,0,on)
    ch=capH(s); x0,yt,x1,yb=bbox('duda',s); px,py=20,14
    bw=(x1-x0)+2*px; bh=(yb-yt)+2*py
    H_=max(isz,bh)+2*pad; cy=H_/2
    x=pad; out=iso(x,cy-isz/2-4,isz,isobub,isoq); x+=isz+16
    base=cy+ch/2
    out+=f'<g transform="translate({x:.1f} {base:.1f})">{p1}</g>'; x+=w1+18
    by=cy-bh/2
    out+=f'<rect x="{x:.1f}" y="{by:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="{bh/2:.1f}" fill="{bub}"/><g transform="translate({x+px-x0:.1f} {by+py-yt:.1f})">{p2}</g>'
    x+=bw+pad
    return svg(x,H_,out,bg)
def isotipo(bub,q,bg=None,size=512):
    return svg(size,size,iso(size*0.06,size*0.04,size*0.88,bub,q),bg,'Isotipo te tiro una duda')
def avatar(size=800):
    r=size/2; b=size*0.03
    body=f'<circle cx="{r}" cy="{r}" r="{r-b/2}" fill="{B_}" stroke="{L}" stroke-width="{b}"/>'+iso(size*0.15,size*0.15,size*0.7,L,B_)
    return svg(size,size,body,None,'Foto de perfil te tiro una duda')
files={
 'ttud-logo-principal-color.svg':stack(W,L,B_,bg=B_),
 'ttud-logo-principal-color-transparente.svg':stack(W,L,B_),
 'ttud-logo-principal-positivo.svg':stack(BN,L,B_),
 'ttud-logo-principal-mono-blanco.svg':stack(W,W,W,knock=True),
 'ttud-logo-horizontal-color.svg':line(W,L,B_,L,B_,bg=B_),
 'ttud-logo-horizontal-positivo.svg':line(BN,L,B_,B_,W),
 'ttud-isotipo-color.svg':isotipo(L,B_),
 'ttud-isotipo-azul.svg':isotipo(B_,W),
 'ttud-isotipo-mono-negro.svg':isotipo('#000000','#FFFFFF'),
 'ttud-foto-de-perfil.svg':avatar(),
}
# mono negro real: todo negro, «duda» calada (blanco)
files['ttud-logo-principal-mono-negro.svg']=stack('#000000','#000000','#000000',knock=True)
for k,v in files.items(): open(f'{OUT}/{k}','w').write(v)
print(list(files))
