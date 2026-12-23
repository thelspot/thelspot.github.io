"""Original synthetic top-down warehouse tracking benchmark.
Produces an MP4 and withheld geometric reference; no external imagery.
"""
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import json, math, subprocess
P=Path(__file__).resolve().parent; frames=P/'frames'; frames.mkdir(exist_ok=True)
W,H,N=640,360,64
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',12)
small=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',10)
ref=[]
def draw_cart(d,x,y,flip=False):
    # Coordinates include the outer wheels and handle.
    d.rounded_rectangle((x-28,y-15,x+28,y+15),5,fill='#386f9e',outline='#183f60',width=2)
    for dx in (-19,19):
        for dy in (-18,15):
            d.rectangle((x+dx-5,y+dy,x+dx+5,y+dy+3),fill='#202b32')
    d.rounded_rectangle((x-19,y-10,x+20,y+10),3,fill='#d8b77c',outline='#8b6336',width=1)
    d.line((x,y-9,x,y+9),fill='#8b6336',width=2)
    hx=x-32 if flip else x+32
    d.line((hx,y-10,hx,y+10),fill='#163c58',width=3)
    d.line((hx,y-10,x-26 if flip else x+26,y-10),fill='#163c58',width=2)
    d.line((hx,y+10,x-26 if flip else x+26,y+10),fill='#163c58',width=2)
def draw_person(d,x,y):
    d.ellipse((x-11,y-15,x+11,y+15),fill='#df852f',outline='#653d23',width=1)
    d.rounded_rectangle((x-7,y-10,x+7,y+7),3,fill='#f1c95c',outline='#5b4326')
    d.ellipse((x-6,y-12,x+6,y),fill='#f2dfcb',outline='#876c59')
    d.ellipse((x-6,y-15,x+6,y-5),fill='#e7ecf0',outline='#647681')
    d.line((x-7,y+5,x+7,y+5),fill='#364b62',width=3)
def box_cart(x,y):return [x-33,y-18,x+33,y+18]
def box_person(x,y):return [x-11,y-15,x+11,y+15]
pillar=(296,67,376,286)
def intersect(a,b):return max(0,min(a[2],b[2])-max(a[0],b[0]))*max(0,min(a[3],b[3])-max(a[1],b[1]))
for i in range(N):
    t=i/(N-1)
    im=Image.new('RGB',(W,H),'#d4dce0');d=ImageDraw.Draw(im)
    for x in range(0,W,40): d.line((x,0,x,H),fill='#c4cfd4')
    for y in range(0,H,40): d.line((0,y,W,y),fill='#c4cfd4')
    # Walkway and lane markings.
    d.rectangle((0,82,W,252),fill='#dde3e5',outline='#aab7bd',width=1)
    for x in range(0,W,42):d.line((x,166,min(x+24,W),166),fill='#f4f6f5',width=3)
    d.line((0,84,W,84),fill='#e0b050',width=3);d.line((0,250,W,250),fill='#e0b050',width=3)
    for x in range(16,640,88):
        for y in (20,293):
            d.rounded_rectangle((x,y,x+64,y+35),3,fill='#8d9ca3',outline='#647981')
            d.rectangle((x+3,y+3,x+30,y+30),fill='#cab68f',outline='#82775b')
            d.rectangle((x+34,y+3,x+61,y+30),fill='#a0b6b4',outline='#718986')
    d.rectangle((0,0,640,15),fill='#293d48');d.text((7,1),'SYNTHETIC WAREHOUSE • OVERHEAD CAMERA 01',font=small,fill='white')
    d.text((550,1),f'F {i:02d}/63',font=small,fill='white')
    # bounded paths; both carts enter and exit frame. Same class and similar appearance.
    a=(round(-14+668*t),round(124+7*math.sin(2*math.pi*t)))
    b=(round(654-668*t),round(207-10*math.sin(2*math.pi*t)))
    p=(round(455-32*math.sin(math.pi*t)),round(365-378*t))
    draw_cart(d,*a);draw_cart(d,*b,flip=True);draw_person(d,*p)
    # Raised rack occluder drawn after movers.
    d.rounded_rectangle((pillar[0],pillar[1],pillar[2],pillar[3]),3,fill='#627681',outline='#344c58',width=2)
    for yy in range(pillar[1]+8,pillar[3]-10,35):
        d.rectangle((pillar[0]+8,yy,pillar[2]-8,yy+26),fill='#94a6ad',outline='#4f636f')
    d.text((pillar[0]+10,pillar[1]+4),'RACK',font=small,fill='#243842')
    im.save(frames/f'{i:03}.png')
    rows=[]
    for track,label,bb in [('A','cart',box_cart(*a)),('B','cart',box_cart(*b)),('C','person',box_person(*p))]:
        c=[max(0,bb[0]),max(0,bb[1]),min(W,bb[2]),min(H,bb[3])]
        area=max(0,c[2]-c[0])*max(0,c[3]-c[1])
        covered=intersect(c,pillar) if area else 0
        rows.append({'track':track,'label':label,'bbox':c if area else None,'outside':area==0 or covered>=area,'occluded':0<covered<area,'truncated':bb!=c})
    ref.append({'frame':i,'objects':rows})
(P/'reference_geometry.json').write_text(json.dumps({'width':W,'height':H,'frames':ref},indent=2)+'\n')
subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-framerate','8','-i',str(frames/'%03d.png'),'-c:v','libx264','-pix_fmt','yuv420p','-movflags','+faststart','-crf','18',str(P/'CVAT_warehouse_tracking_01.mp4')],check=True)
