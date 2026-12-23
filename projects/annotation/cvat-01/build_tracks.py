"""Create source-derived prelabels and validate sparse CVAT interpolation.
Original synthetic clip only. Not a manual annotation or external benchmark.
"""
import ast, math, json, hashlib
from pathlib import Path
from PIL import Image, ImageDraw, ImageChops
import xml.etree.ElementTree as ET
P=Path(__file__).resolve().parent
W,H,N=640,360,64
# Reuse the original render primitives without rerunning the video generator.
tree=ast.parse((P/'generate_clip.py').read_text())
ns={}
exec(compile(ast.Module(body=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name in ('draw_cart','draw_person')],type_ignores=[]),'render_primitives','exec'),ns)
rack=Image.new('L',(W,H)); ImageDraw.Draw(rack).rounded_rectangle((296,67,376,286),3,fill=255)
rows={k:[] for k in 'ABC'}
def mask(k,x,y):
    m=Image.new('RGB',(W,H));d=ImageDraw.Draw(m)
    if k=='C': ns['draw_person'](d,x,y)
    else: ns['draw_cart'](d,x,y,flip=k=='B')
    return m.convert('L').point(lambda v:255 if v else 0)
for i in range(N):
    t=i/(N-1)
    centers={'A':(round(-14+668*t),round(124+7*math.sin(2*math.pi*t))),
             'B':(round(654-668*t),round(207-10*math.sin(2*math.pi*t))),
             'C':(round(455-32*math.sin(math.pi*t)),round(365-378*t))}
    masks={k:mask(k,*v) for k,v in centers.items()}
    for j,k in enumerate('ABC'):
        m=masks[k]; b=m.getbbox(); later=rack.copy()
        for later_key in 'ABC'[j+1:]: later=ImageChops.lighter(later,masks[later_key])
        hidden=ImageChops.multiply(m,later)
        visible=ImageChops.subtract(m,hidden)
        area=m.histogram()[255]; hidden_count=hidden.histogram()[255]
        rows[k].append(dict(frame=i,box=list(b) if b else None,outside=not bool(visible.getbbox()),occluded=0<hidden_count<area,
                            hidden_pixels=hidden_count,object_pixels=area,truncated=bool(b and (b[0]==0 or b[1]==0 or b[2]==W or b[3]==H))))
def iou(a,b):
    inter=max(0,min(a[2],b[2])-max(a[0],b[0]))*max(0,min(a[3],b[3])-max(a[1],b[1]))
    return inter/((a[2]-a[0])*(a[3]-a[1])+(b[2]-b[0])*(b[3]-b[1])-inter)
def state(r):return r['outside'],r['occluded']
def interp(a,b,i):
    f=(i-a['frame'])/(b['frame']-a['frame'])
    return [x+(y-x)*f for x,y in zip(a['box'],b['box'])]
def keyframes(r):
    ks={0,N-1}
    for i in range(1,N):
        if state(r[i-1])!=state(r[i]) or r[i-1]['truncated']!=r[i]['truncated']:ks.update((i-1,i))
    def refine(a,b):
        if b-a<2:return
        scores=[(max(abs(u-v) for u,v in zip(interp(r[a],r[b],i),r[i]['box'])),i) for i in range(a+1,b)]
        err,i=max(scores)
        if err>1 or any(iou(interp(r[a],r[b],x),r[x]['box'])<.95 for x in range(a+1,b)):
            ks.add(i);refine(a,i);refine(i,b)
    for a,b in zip(sorted(ks),sorted(ks)[1:]):refine(a,b)
    return sorted(ks)
root=ET.Element('annotations');ET.SubElement(root,'version').text='1.1'
meta=ET.SubElement(root,'meta');task=ET.SubElement(meta,'task')
for k,v in {'name':'Advanced Warehouse Object Tracking — CVAT-01','size':64,'mode':'interpolation','overlap':0,'start_frame':0,'stop_frame':63,'frame_filter':''}.items():ET.SubElement(task,k).text=str(v)
orig=ET.SubElement(task,'original_size');ET.SubElement(orig,'width').text=str(W);ET.SubElement(orig,'height').text=str(H)
labels=ET.SubElement(task,'labels')
for label in ('Cart','Person'):
    lab=ET.SubElement(labels,'label');ET.SubElement(lab,'name').text=label;ET.SubElement(lab,'attributes')
metrics={};all_iou=[];all_errors=[]
for idx,(k,r) in enumerate(rows.items()):
    keys=keyframes(r)
    track=ET.SubElement(root,'track',id=str(idx),label='Person' if k=='C' else 'Cart',source='auto')
    for i in keys:
        o=r[i]
        ET.SubElement(track,'box',dict(frame=str(i),outside=str(int(o['outside'])),occluded=str(int(o['occluded'])),keyframe='1',z_order='0',**dict(zip(('xtl','ytl','xbr','ybr'),map(str,o['box'])))))
    for i in range(N):
        a=max(x for x in keys if x<=i); b=min(x for x in keys if x>=i)
        estimate=r[a]['box'] if a==b else interp(r[a],r[b],i)
        assert state(r[a])==state(r[i]),(k,i,'state drift')
        assert 0<=estimate[0]<estimate[2]<=W and 0<=estimate[1]<estimate[3]<=H
        if not r[i]['outside']:
            all_iou.append(iou(estimate,r[i]['box']))
            all_errors.append(max(abs(u-v) for u,v in zip(estimate,r[i]['box'])))
    metrics[k]={'label':'Person' if k=='C' else 'Cart','keyframes':keys,'visible_frames':sum(not o['outside'] for o in r),'outside_frames':[o['frame'] for o in r if o['outside']],'partial_occlusion_frames':[o['frame'] for o in r if o['occluded']],'border_contact_frames':[o['frame'] for o in r if o['truncated']]}
ET.indent(root);ET.ElementTree(root).write(P/'warehouse_prelabels.xml',encoding='utf-8',xml_declaration=True)
assert min(all_iou)>=.95 and max(all_errors)<=1
report={'frames':N,'tracks':metrics,'track_frame_states':N*3,'visible_boxes':len(all_iou),'keyframes':sum(len(m['keyframes']) for m in metrics.values()),'min_iou':round(min(all_iou),6),'mean_iou':round(sum(all_iou)/len(all_iou),6),'max_edge_error_px':max(all_errors),'state_agreement':1.0,'source_sha256':hashlib.sha256((P/'CVAT_warehouse_tracking_01.mp4').read_bytes()).hexdigest(),'limitation':'Source-derived geometric validation, not an independent human QA review or model performance benchmark.'}
(P/'tracking_reference_v2.json').write_text(json.dumps(rows,indent=2)+'\n')
(P/'prelabel_metrics.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
