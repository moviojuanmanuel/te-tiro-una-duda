exec(open('/home/claude/ttudgen/gen.py').read().split("def label(")[0])  # colores e iso_B
import re,asyncio
logo=open('/home/claude/ttudgen/logos/_h.svg').read()
logo=re.sub(r'<title>.*?</title>','',logo)
logo=re.sub(r' width="([\d.]+)" height="([\d.]+)"',' style="display:block;height:250px;width:auto"',logo,count=1)
SX,SY,SW,SH=(2560-1546)//2,(1440-423)//2,1546,423
def pill(x,y,w,h,c,op=1,t='',tc=None):
    tc=tc or (BN if c in (L,W) else W)
    return f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:{h//2}px;background:{c};opacity:{op};display:flex;align-items:center;justify-content:center;font-family:Unbounded;font-weight:800;font-size:{int(h*0.36)}px;color:{tc};white-space:nowrap">{t}</div>'
deco=(f'<div style="position:absolute;inset:0;background-image:radial-gradient(#FFFFFF 5px, transparent 6px);background-size:56px 56px;opacity:0.10"></div>'
 # franja visible en compu (y 508–931), fuera de la zona del celu (x 507–2053)
 +pill(90,560,330,130,BN,0.75,'¿por qué?')+pill(200,740,310,96,L,1,'¿qué pasa?')
 +f'<div style="position:absolute;left:2140px;top:540px">{iso_B(240,bub=W,q=B_)}</div>'+pill(2090,760,360,108,L,1,'¿cuánto?')
 # arriba y abajo (solo TV)
 +pill(380,180,460,170,L,1,'¿y si…?')+pill(1700,140,340,120,BN,0.75,'¿dónde?')+pill(1880,1180,520,170,W,1,'¿quién fue?')+pill(260,1150,300,110,BN,0.75,'¿cómo?')
 +f'<div style="position:absolute;left:1120px;top:1080px;opacity:0.35">{iso_B(200,bub=BN,q=B_)}</div>')
safe=f'<div style="position:absolute;left:{SX}px;top:{SY}px;width:{SW}px;height:{SH}px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:26px">{logo}<span style="font-family:\'JetBrains Mono\';font-weight:700;font-size:34px;letter-spacing:0.14em;text-transform:uppercase;color:#FFFFFF">Nuevas dudas todos los días</span></div>'
css=open('/mnt/user-data/outputs/claude-root/te tiro una duda/02_manual/ttud-B-manual.html').read().split('<style>')[1].split('</style>')[0].replace("url('fuentes/","url('/home/claude/ttudgen/fx/")
import shutil,os,glob
os.makedirs('/home/claude/ttudgen/fx',exist_ok=True)
for f in glob.glob('/mnt/user-data/outputs/claude-root/te tiro una duda/02_manual/fuentes/*'): shutil.copy(f,'/home/claude/ttudgen/fx/')
css=css.replace("url('/home/claude/ttudgen/fx/","url('file:///home/claude/ttudgen/fx/")
def html(guides):
    g=''
    if guides:
        g=(f'<div style="position:absolute;left:0;right:0;top:{(1440-423)//2}px;height:423px;border-top:4px dashed #FF2D55;border-bottom:4px dashed #FF2D55"></div>'
           f'<div style="position:absolute;left:{SX}px;top:{SY}px;width:{SW}px;height:{SH}px;outline:4px dashed #FFE600"></div>'
           f'<span style="position:absolute;left:30px;top:{SY+8}px;font:700 28px JetBrains Mono;color:#FF2D55">COMPU 2560×423</span>'
           f'<span style="position:absolute;left:{SX+12}px;top:{SY+SH-40}px;font:700 28px JetBrains Mono;color:#FFE600">CELU / TEXTO 1546×423</span>'
           f'<span style="position:absolute;left:30px;top:30px;font:700 28px JetBrains Mono;color:#fff">TV: todo 2560×1440</span>')
    return f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{css}</style></head><body style="margin:0"><div style="position:relative;width:2560px;height:1440px;overflow:hidden;background:{B_}">{deco}{safe}{g}</div></body></html>'
open('/tmp/banner.html','w').write(html(False)); open('/tmp/banner_g.html','w').write(html(True))
from playwright.async_api import async_playwright
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files'])
    pg=await b.new_page(viewport={'width':2560,'height':1440})
    for n in ['banner','banner_g']:
      await pg.goto(f'file:///tmp/{n}.html'); await pg.wait_for_timeout(700); await pg.screenshot(path=f'/tmp/{n}.png')
    await b.close()
asyncio.run(m())
