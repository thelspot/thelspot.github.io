"""Create native CVAT prelabels, two intentionally faulty audit datasets and ground-truth metrics."""
import json, math, copy, zipfile
from pathlib import Path
import xml.etree.ElementTree as E
import numpy as np
from scipy.spatial import ConvexHull
from matplotlib.figure import Figure
from matplotlib.path import Path as MplPath
from PIL import Image,ImageDraw
P=Path(__file__).parent;W,H,N=720,406,180
r=json.loads((P/'reference.json').read_text());s=json.loads((P/'seg_reference.json').read_text())
labels=dict(zip('ABCDEFGHI',['Cart','Cart','Person','Person','Forklift','Forklift','Cart','Person','Cart']))
def node(root,tag,val):E.SubElement(root,tag).text=str(val)
def root(mode,size):
 a=E.Element('annotations');node(a,'version','1.1');m=E.SubElement(a,'meta');t=E.SubElement(m,'task')
 for k,v in {'name':'Dock02 '+mode,'size':size,'mode':mode,'start_frame':0,'stop_frame':size-1,'frame_filter':''}.items():node(t,k,v)
 ls=E.SubElement(t,'labels')
 for label in ['Cart','Person','Forklift']:
  l=E.SubElement(ls,'label');node(l,'name',label);E.SubElement(l,'attributes')
 o=E.SubElement(t,'original_size');node(o,'width',W);node(o,'height',H)
 return a
def save(a,name):
 E.indent(a);E.ElementTree(a).write(P/name,encoding='utf-8',xml_declaration=True)
def iou(a,b):
 ix=max(0,min(a[2],b[2])-max(a[0],b[0]));iy=max(0,min(a[3],b[3])-max(a[1],b[1]));inter=ix*iy
 return inter/((a[2]-a[0])*(a[3]-a[1])+(b[2]-b[0])*(b[3]-b[1])-inter)
track=root('interpolation',N)
audit_frames=[25,48,68,90,108,130,151,170]
stats={}
# Use sparse keyframes only where interpolation is demonstrably within tolerance; keep state changes explicit.
for idx,(k,rr) in enumerate(r.items()):
 valid=[i for i,o in enumerate(rr) if not o['outside']]
 first,last=min(valid),max(valid);end=min(N-1,last+1)
 tr=E.SubElement(track,'track',id=str(idx),label=labels[k],source='auto')
 # For frames without a box use nearest in-frame box (outside marker only).
 for i,o in enumerate(rr):
  if o['bbox'] is None:
   near=min((j for j,a in enumerate(rr) if a['bbox'] is not None),key=lambda j:abs(j-i));o['bbox']=rr[near]['bbox'].copy()
 keys={first,end}
 for i in range(first+1,end+1):
  if any(rr[i][p]!=rr[i-1][p] for p in ('outside','occluded','truncated')):keys.update((i-1,i))
 for i in audit_frames:
  keys.update(j for j in (i-1,i,i+1) if first<=j<=end)
 def interpol(a,b,i):
  f=(i-a)/(b-a);return [v+(w-v)*f for v,w in zip(rr[a]['bbox'],rr[b]['bbox'])]
 def refine(a,b):
  if b-a<2:return
  vals=[(max(abs(x-y) for x,y in zip(interpol(a,b,i),rr[i]['bbox'])),i) for i in range(a+1,b) if not rr[i]['outside']]
  if not vals:return
  err,i=max(vals)
  bad=[i for i in range(a+1,b) if not rr[i]['outside'] and iou(interpol(a,b,i),rr[i]['bbox'])<.90]
  if err>1.5 or bad:
   if bad:i=bad[0]
   keys.add(i);refine(a,i);refine(i,b)
 for a,b in zip(sorted(keys),sorted(keys)[1:]):refine(a,b)
 keys=sorted(keys)
 for i in keys:
  o=rr[i];E.SubElement(tr,'box',dict(frame=str(i),keyframe='1',outside=str(int(o['outside'])),occluded=str(int(o['occluded'])),z_order='0',**dict(zip(('xtl','ytl','xbr','ybr'),map(str,o['bbox'])))))
 scores=[];errs=[]
 for i in valid:
  a=max(j for j in keys if j<=i);b=min(j for j in keys if j>=i);est=rr[i]['bbox'] if a==b else interpol(a,b,i)
  assert not rr[a]['outside'] and rr[a]['occluded']==rr[i]['occluded']
  scores.append(iou(est,rr[i]['bbox']));errs.append(max(abs(u-v) for u,v in zip(est,rr[i]['bbox'])))
 assert min(scores)>=.90 and max(errs)<=1.5
 stats[k]={'label':labels[k],'visible_frames':len(valid),'keyframes':len(keys),'partial_occlusion_frames':sum(o['occluded'] for o in rr),'outside_frames':sum(o['outside'] for o in rr),'mean_iou':float(np.mean(scores)),'min_iou':min(scores),'max_edge_error':max(errs)}
save(track,'tracking_clean.xml')
candidate=copy.deepcopy(track)
def box(root,k,i):return root.findall('track')['ABCDEFGHI'.index(k)].find(f"box[@frame='{i}']")
# Localized, deliberate defects to be reviewed by user; no claim these are natural model errors.
b=box(candidate,'A',48);b.set('xtl',str(int(b.get('xtl'))-14));b.set('xbr',str(int(b.get('xbr'))-14))
box(candidate,'C',90).set('outside','1')
box(candidate,'F',108).set('occluded','0')
# swap two cart boxes at one keyframe, retaining IDs
a,b=box(candidate,'A',68),box(candidate,'I',68)
for attr in ('xtl','ytl','xbr','ybr'):
 v=a.get(attr);a.set(attr,b.get(attr));b.set(attr,v)
save(candidate,'tracking_review.xml')
# segmentation: mask RLE for irregular or occluded instances; convex polygon only if raster overlap meets 0.95.
seg=root('annotation',len(s)); kinds={'mask':0,'polygon':0}
def decode(o):
 v=np.repeat(np.arange(len(o['rle']))%2,o['rle']).reshape(o['height'],o['width']);return v.astype(bool)
for idx,(f,objects) in enumerate(sorted(s.items(),key=lambda a:int(a[0]))):
 image=E.SubElement(seg,'image',id=str(idx),name=f'frame_{int(f):03d}.png',width=str(W),height=str(H))
 for o in objects:
  attrs=dict(label=o['label'],source='auto',occluded=str(int(o['occluded'])),z_order='0')
  # polygon for nearly convex silhouettes only; masks retain holes and disconnected visible components.
  m=decode(o);ys,xs=np.where(m);poly=None
  if o['label']=='Cart' and not o['occluded'] and len(xs)>3:
   # A connected visible silhouette can use a contour polygon. Disjoint/holey shapes stay masks.
   fig=Figure();ax=fig.subplots();cs=ax.contour(np.pad(m.astype(float),1),levels=[.5]);paths=cs.allsegs[0]
   if len(paths)==1 and len(paths[0])>=4:
    pts=paths[0]-1
    yy,xx=np.indices(m.shape);p=MplPath(pts).contains_points(np.c_[xx.ravel(),yy.ravel()]).reshape(m.shape)
    score=(p&m).sum()/(p|m).sum()
    if score>=.95:
     # Half-pixel boundaries may be slightly outside the tight crop but remain in image bounds.
     xy=pts+np.array([o['left'],o['top']]);xy[:,0]=np.clip(xy[:,0],0,W);xy[:,1]=np.clip(xy[:,1],0,H)
     poly=';'.join(f"{x:.1f},{y:.1f}" for x,y in xy[:-1])
  if poly:
   E.SubElement(image,'polygon',**attrs,points=poly);kinds['polygon']+=1
  else:
   E.SubElement(image,'mask',**attrs,rle=', '.join(map(str,o['rle'])),**{k:str(o[k]) for k in ('left','top','width','height')});kinds['mask']+=1
save(seg,'segmentation_clean.xml')
candseg=copy.deepcopy(seg)
# deliberately remove one visible instance, and misclassify another; selected image names are provided, not answer key.
im=candseg.findall('image')[2]; im.remove(list(im)[0])
im=candseg.findall('image')[5]; item=list(im)[-1];item.set('label','Person' if item.get('label')!='Person' else 'Cart')
save(candseg,'segmentation_review.xml')
with zipfile.ZipFile(P/'Dock02_seg_images.zip','w',zipfile.ZIP_DEFLATED) as z:
 for f in sorted((P/'seg_images').glob('*.png')):z.write(f,f.name)
report={'frames':N,'tracks':len(r),'track_frame_states':N*len(r),'visible_boxes':sum(x['visible_frames'] for x in stats.values()),'partial_occlusion_states':sum(x['partial_occlusion_frames'] for x in stats.values()),'outside_states':sum(x['outside_frames'] for x in stats.values()),'keyframes':sum(x['keyframes'] for x in stats.values()),'min_iou':min(x['min_iou'] for x in stats.values()),'max_edge_error_px':max(x['max_edge_error'] for x in stats.values()),'segmentation_images':len(s),'segmentation_instances':sum(kinds.values()),'segmentation_shapes':kinds,'tracks_detail':stats,'scope':'Source-derived synthetic geometry; prelabel validation only, not independent human review.'}
(P/'build_metrics.json').write_text(json.dumps(report,indent=2));print(json.dumps({k:v for k,v in report.items() if k!='tracks_detail'},indent=2))
