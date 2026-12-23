"""Original procedural perspective surveillance simulation. No client imagery.
Renderer retains each actor's silhouette and composited visible instance mask."""
import math, json, random, subprocess, hashlib
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy.spatial import ConvexHull
import xml.etree.ElementTree as E
P=Path(__file__).parent; W,H,N=720,406,180
F=520; CX,CY=W/2,H/2-25
CAM=np.array([0.,-9.,8.]); forward=np.array([0.,18.,-8.]); forward/=np.linalg.norm(forward); up=np.array([0.,-forward[2],forward[1]])
def proj(orig):
 p=np.array(orig)-CAM; depth=p@forward
 return (CX+F*p[0]/depth,CY-F*(p@up)/depth,depth)
def shade(c,k):return tuple(max(0,min(255,round(v*k))) for v in c)
def cube(x,y,z,l,w,h,yaw,c):
 a=math.radians(yaw);cs,sn=math.cos(a),math.sin(a)
 pts=[(x+dx*cs-dy*sn,y+dx*sn+dy*cs,z+dz) for dz in (0,h) for dx,dy in ((-l/2,-w/2),(l/2,-w/2),(l/2,w/2),(-l/2,w/2))]
 pp=[proj(p) for p in pts]; faces=[((0,1,5,4),.69),((1,2,6,5),.80),((2,3,7,6),.73),((3,0,4,7),.9),((4,5,6,7),1.08)]
 return [(sum(pp[i][2] for i in ids)/len(ids),[(pp[i][0],pp[i][1]) for i in ids],shade(c,k)) for ids,k in faces]
def floor_poly(d,pts,c,outline=None): d.polygon([(proj(p)[0],proj(p)[1]) for p in pts],fill=c,outline=outline)
def render_faces(faces):
 layer=Image.new('RGBA',(W,H)); d=ImageDraw.Draw(layer)
 for _,poly,c in sorted(faces,reverse=True,key=lambda q:q[0]):d.polygon(poly,fill=(*c,255),outline=(*shade(c,.78),255))
 return layer
def person(x,y,yaw,t,c):
 f=[]; a=math.radians(yaw)
 def part(dx,dy,z,l,w,h,col):
  f.extend(cube(x+dx*math.cos(a)-dy*math.sin(a),y+dx*math.sin(a)+dy*math.cos(a),z,l,w,h,yaw,col))
 stride=.19*math.sin(t*1.4)
 part(-.13,stride,.0,.19,.22,.74,(44,53,58));part(.13,-stride,.0,.19,.22,.74,(44,53,58))
 part(0,0,.71,.47,.30,.62,c);part(-.31,-stride*.8,.78,.14,.16,.49,(176,139,104));part(.31,stride*.8,.78,.14,.16,.49,(176,139,104))
 part(0,0,1.33,.26,.25,.25,(175,142,112));part(0,0,1.54,.31,.28,.12,(227,205,69))
 return f
def cart(x,y,yaw,c,load):
 f=[];a=math.radians(yaw)
 def part(dx,dy,z,l,w,h,col):
  f.extend(cube(x+dx*math.cos(a)-dy*math.sin(a),y+dx*math.sin(a)+dy*math.cos(a),z,l,w,h,yaw,col))
 for dx in (-.62,.62):
  for dy in (-.37,.37):part(dx,dy,.0,.23,.19,.22,(38,42,45))
 part(0,0,.19,1.65,.96,.20,c);part(-.72,0,.38,.12,.94,.63,shade(c,.7))
 if load:
  part(.08,0,.39,1.18,.84,.48,(173,132,83));part(.08,0,.86,1.18,.05,.025,(91,75,54))
 return f
def forklift(x,y,yaw,c):
 f=[];a=math.radians(yaw)
 def part(dx,dy,z,l,w,h,col):
  f.extend(cube(x+dx*math.cos(a)-dy*math.sin(a),y+dx*math.sin(a)+dy*math.cos(a),z,l,w,h,yaw,col))
 for dx in (-.65,.65):
  for dy in (-.44,.44):part(dx,dy,0,.40,.25,.43,(30,33,35))
 part(-.2,0,.28,1.65,1.05,.78,c);part(-.24,0,1.05,.60,.52,.36,(44,48,51));part(-.26,0,1.41,.36,.35,.30,(210,164,125))
 for dx in (-.58,.36):
  for dy in (-.43,.43):part(dx,dy,1.0,.08,.08,1.05,(44,49,50))
 part(-.11,0,2.04,1.13,.97,.10,(52,57,58))
 part(.77,0,.22,.12,.93,1.67,(48,52,54))
 for dy in (-.25,.25):part(1.23,dy,.10,.86,.14,.11,(62,65,67))
 return f
def rack(x,y):
 f=cube(x,y,0,2.3,1.65,3.7,0,(76,89,95))
 for dz in (.15,1.40,2.65):
  f+=cube(x,y,dz,2.04,1.70,.9,0,(143,119,83))
 return f
# Floor and fixed perspective scene. Camera looks toward loading docks.
bg=Image.new('RGB',(W,H),(76,82,87)); d=ImageDraw.Draw(bg)
floor_poly(d,[(-24,0,0),(24,0,0),(24,44,0),(-24,44,0)],(116,120,120))
for x in range(-18,20,2):floor_poly(d,[(x,0,0),(x+.018,0,0),(x+.018,44,0),(x,44,0)],(96,100,102))
for y in range(0,45,2):floor_poly(d,[(-24,y,0),(24,y,0),(24,y+.025,0),(-24,y+.025,0)],(100,104,105))
for x in (-5.2,5.2):floor_poly(d,[(x,0,.005),(x+.08,0,.005),(x+.08,43,.005),(x,43,.005)],(209,174,58))
for y in range(1,42,4):floor_poly(d,[(-.055,y,0),(.055,y,0),(.055,y+1.6,0),(-.055,y+1.6,0)],(208,207,196))
floor_poly(d,[(-24,43,0),(24,43,0),(24,43,7),(-24,43,7)],(101,110,115))
for x in (-11,-4,3,10):floor_poly(d,[(x,42.85,0),(x+4,42.85,0),(x+4,42.85,5),(x,42.85,5)],(55,61,65))
# static side storage: low-risk occlusion using depth ordering
static=[(-8.2,10), (7.4,11.5),(-7.6,22),(8.2,24),(.3,15.2)]
fixed=[(y,render_faces(rack(x,y))) for x,y in static]
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf',11)
rng=np.random.default_rng(1729); base=np.asarray(bg,dtype=np.int16);noise=rng.integers(-3,4,(H,W,1));bg=Image.fromarray(np.uint8(np.clip(base+noise,0,255)))
# trajectories are piecewise, with crossing, stop/reversal, and perspective size changes.
def path(knots,t):
 for (a,x,y),(b,X,Y) in zip(knots,knots[1:]):
  if a<=t<=b:
   q=(t-a)/(b-a);return x+(X-x)*q,y+(Y-y)*q,math.degrees(math.atan2(Y-y,X-x))
 return knots[-1][1],knots[-1][2],0
actors=[
('A','Cart',[(0,-13,11),(70,3,11),(110,3,14),(179,13,14)],(42,104,133),True),
('B','Cart',[(0,13,18),(85,-1,18),(179,-13,18)],(47,112,145),True),
('C','Person',[(0,-9,7),(64,1,14),(120,5,23),(179,12,27)],(230,133,44),False),
('D','Person',[(0,9,25),(65,3,19),(130,-2,12),(179,-10,5)],(211,181,56),False),
('E','Forklift',[(0,-4,32),(55,-4,15),(105,-4,8),(135,-4,8),(179,6,7)],(213,169,47),False),
('F','Forklift',[(0,4,5),(55,4,14),(115,4,24),(179,-4,32)],(213,169,47),False),
('G','Cart',[(0,1,34),(65,1,23),(115,-6,20),(179,-10,12)],(47,112,145),False),
('H','Person',[(0,-1,36),(90,-1,23),(130,2,13),(179,0,2)],(230,133,44),False),
('I','Cart',[(0,9,8),(65,3,8),(110,-1,10),(179,-12,10)],(112,83,51),True)]
frames=P/'frames'; frames.mkdir(exist_ok=True); stills=P/'seg_images';stills.mkdir(exist_ok=True)
sample=[25,48,68,90,108,130,151,170]
records={k:[] for k,*_ in actors}; seg={}
for i in range(N):
 scene=bg.convert('RGBA'); d=ImageDraw.Draw(scene)
 movable=[]
 for k,lab,knots,color,load in actors:
  x,y,yaw=path(knots,i)
  # stationary yaw otherwise remains stable
  if lab=='Person':faces=person(x,y,yaw,i,color)
  elif lab=='Cart':faces=cart(x,y,yaw,color,load)
  else:faces=forklift(x,y,yaw,color)
  layer=render_faces(faces);movable.append((y,k,layer,lab))
  u,v,_=proj((x,y,.0));sc=F/proj((x,y,0))[2]
  d.ellipse((u-sc*.7,v-sc*.15,u+sc*.7,v+sc*.15),fill=(75,79,80,255))
 layers=sorted([(y,None,l,None) for y,l in fixed]+movable,reverse=True,key=lambda q:q[0])
 visible=np.zeros((H,W),np.uint8); silhouettes={}; ids={k:j+1 for j,(k,*_) in enumerate(actors)}
 for y,k,layer,lab in layers:
  ma=np.asarray(layer.getchannel('A'))>0
  if k:silhouettes[k]=ma
  visible[ma]=ids[k] if k else 0
  scene.alpha_composite(layer)
 image=scene.convert('RGB')
 # low-light / compression / mild optical blur on a defined interval; annotations follow physical geometry.
 if 94<=i<=104:image=image.filter(ImageFilter.GaussianBlur(.65))
 draw=ImageDraw.Draw(image);draw.rectangle((0,0,W,20),fill=(24,29,33));draw.rectangle((0,H-16,W,H),fill=(24,29,33));draw.text((7,4),f'SYNTHETIC DOCK 02   CAM-03   F{i:03d}/179',font=font,fill=(231,235,235));draw.text((7,H-14),'PERSPECTIVE SIMULATION | NO CLIENT FOOTAGE',font=font,fill=(190,199,199))
 # crop masks to exclude overlay areas
 for k,lab,*_ in actors:
  m=silhouettes[k].copy();m[:21]=False;m[H-16:]=False;vis=(visible==ids[k])&m;ys,xs=np.where(m);vy,vx=np.where(vis);a=int(m.sum());v=int(vis.sum())
  b=[int(xs.min()),int(ys.min()),int(xs.max()+1),int(ys.max()+1)] if a else None
  # minimum visible size: at least 24 px and >=5% of in-frame silhouette; full disappearance otherwise.
  outside=v<24 or (a and v/a<.05)
  occluded=bool(not outside and v<a)
  rec=dict(frame=i,bbox=b,outside=bool(outside),occluded=occluded,visible_px=v,amodal_px=a,truncated=bool(b and (b[0]==0 or b[2]==W or b[1]==21 or b[3]==H-16)))
  records[k].append(rec)
  if i in sample and not outside:
   # exact visible cropped bitmap; row-major RLE begins with zero run
   x0,x1,y0,y1=int(vx.min()),int(vx.max()+1),int(vy.min()),int(vy.max()+1)
   flat=vis[y0:y1,x0:x1].ravel().astype(np.uint8)
   transitions=np.flatnonzero(np.diff(flat))+1;counts=np.diff(np.r_[0,transitions,len(flat)]).tolist()
   if flat[0]:counts=[0]+counts
   seg.setdefault(i,[]).append(dict(track=k,label=lab,left=x0,top=y0,width=x1-x0,height=y1-y0,rle=counts,occluded=occluded,area=v))
 image.save(frames/f'{i:03d}.jpg',quality=91)
 if i in sample:image.save(stills/f'frame_{i:03d}.png')
(P/'reference.json').write_text(json.dumps(records,indent=2));(P/'seg_reference.json').write_text(json.dumps(seg,indent=2))
subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-framerate','10','-i',str(frames/'%03d.jpg'),'-c:v','libx264','-crf','24','-pix_fmt','yuv420p','-movflags','+faststart',str(P/'Dock02_tracking.mp4')],check=True)
print('rendered',N,'frames',len(actors),'tracks',len(sample),'still images')
