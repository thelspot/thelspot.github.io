"""Audit XML files independently of generator. Checks reference geometry and visible mask IoU."""
from pathlib import Path
import xml.etree.ElementTree as E
import json, numpy as np
from scipy.optimize import linear_sum_assignment
from matplotlib.path import Path as MPath
P=Path(__file__).parent;W,H,N=720,406,180
ref=json.loads((P/'reference.json').read_text());sref=json.loads((P/'seg_reference.json').read_text())
labels=dict(zip('ABCDEFGHI',['Cart','Cart','Person','Person','Forklift','Forklift','Cart','Person','Cart']))
def iou(a,b):
 inter=max(0,min(a[2],b[2])-max(a[0],b[0]))*max(0,min(a[3],b[3])-max(a[1],b[1]))
 return inter/((a[2]-a[0])*(a[3]-a[1])+(b[2]-b[0])*(b[3]-b[1])-inter)
def unpack(b):return [float(b.get(x)) for x in ('xtl','ytl','xbr','ybr')]
def track_audit(file):
 root=E.parse(P/file).getroot();tracks=root.findall('track');issues=[];ious=[];errors=[];states=0
 if len(tracks)!=len(ref):issues.append('wrong track count')
 for k,t in zip(ref,tracks):
  if t.get('label')!=labels[k]:issues.append(f'{k} class')
  boxes={int(b.get('frame')):b for b in t.findall('box')}
  if len(boxes)!=len(t.findall('box')):issues.append(f'{k} duplicate frame')
  keys=sorted(boxes)
  for i,o in enumerate(ref[k]):
   a=max((j for j in keys if j<=i),default=None);b=min((j for j in keys if j>=i),default=None)
   if a is None:outside=True;occ=False
   else:outside=boxes[a].get('outside')=='1';occ=boxes[a].get('occluded')=='1'
   states+=1
   if outside!=o['outside'] or (not outside and occ!=o['occluded']):issues.append(f'{k}:{i} visibility')
   if not outside and not o['outside']:
    va=unpack(boxes[a]);vb=unpack(boxes[b]) if b is not None else va
    f=(i-a)/(b-a) if b is not None and b!=a else 0; est=[x+(y-x)*f for x,y in zip(va,vb)]
    score=iou(est,o['bbox']);e=max(abs(x-y) for x,y in zip(est,o['bbox']))
    ious.append(score);errors.append(e)
    if score<.90-1e-8 or e>1.5+1e-8:issues.append(f'{k}:{i} geometry')
 return {'pass':not issues,'states':states,'matched_visible_frames':len(ious),'mean_iou':round(float(np.mean(ious)),6),'min_iou':round(min(ious),6),'max_edge_deviation_px':round(max(errors),6),'issues':issues}
def mask(o):
 canvas=np.zeros((H,W),bool);x,y,w,h=(int(o[k]) for k in ('left','top','width','height'));counts=o['rle']
 assert sum(counts)==w*h
 canvas[y:y+h,x:x+w]=np.repeat(np.arange(len(counts))%2,counts).reshape(h,w)
 return canvas
def shape(e):
 if e.tag=='mask':return mask({**e.attrib,'rle':[int(x) for x in e.get('rle').split(',')]})
 pts=np.array([[float(y) for y in x.split(',')] for x in e.get('points').split(';')]);yy,xx=np.indices((H,W))
 return MPath(np.vstack([pts,pts[0]])).contains_points(np.c_[xx.ravel(),yy.ravel()]).reshape(H,W)
def seg_audit(file):
 root=E.parse(P/file).getroot();issues=[];scores=[];n=0;expected=0
 for im in root.findall('image'):
  f=str(int(im.get('name').split('_')[-1].split('.')[0]));truth=sref[f];actual=list(im);expected+=len(truth);n+=len(actual)
  tm=[mask(o) for o in truth];am=[shape(e) for e in actual]
  matrix=np.array([[(a&b).sum()/max(1,(a|b).sum()) for b in am] for a in tm])
  ii,jj=linear_sum_assignment(-matrix)
  if len(truth)!=len(actual):issues.append(f'frame {f}: instance count {len(actual)} vs {len(truth)}')
  for i,j in zip(ii,jj):
   score=matrix[i,j];scores.append(score)
   if score<.95:issues.append(f'frame {f}: mask IoU {score:.3f}')
   if truth[i]['label']!=actual[j].get('label'):issues.append(f'frame {f}: class mismatch')
   if str(int(truth[i]['occluded']))!=actual[j].get('occluded'):issues.append(f'frame {f}: occlusion mismatch')
 return {'pass':not issues,'expected_instances':expected,'observed_instances':n,'matched_instances':len(scores),'mean_iou':round(float(np.mean(scores)),6),'min_iou':round(min(scores),6),'issues':issues}
if __name__=='__main__':
 out={'tracking_reference':track_audit('tracking_clean.xml'),'tracking_candidate':track_audit('tracking_review.xml'),'segmentation_reference':seg_audit('segmentation_clean.xml'),'segmentation_candidate':seg_audit('segmentation_review.xml')}
 assert out['tracking_reference']['pass'] and out['segmentation_reference']['pass'],out
 assert not out['tracking_candidate']['pass'] and not out['segmentation_candidate']['pass']
 (P/'validation.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
