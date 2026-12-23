"""Independent parser of a CVAT export. Validates synthetic source-derived reference.
Negative tests exercise the validator, not a production model."""
import xml.etree.ElementTree as E
from pathlib import Path
from copy import deepcopy
import json, sys
P=Path(__file__).resolve().parent
ref=json.loads((P/'tracking_reference_v2.json').read_text())
def iou(a,b):
    inter=max(0,min(a[2],b[2])-max(a[0],b[0]))*max(0,min(a[3],b[3])-max(a[1],b[1]))
    union=(a[2]-a[0])*(a[3]-a[1])+(b[2]-b[0])*(b[3]-b[1])-inter
    return inter/union if union else 0
def validate(root):
    errors=[]; scores=[]; edge=[]; seen=set(); keyframes=0; observed=0
    tracks=root.findall('track')
    if len(tracks)!=3: errors.append('track count')
    for t in tracks:
        id=t.get('id')
        if id in seen or id not in ('0','1','2'):errors.append('track identity');continue
        seen.add(id); key='ABC'[int(id)]; expected=ref[key]
        if t.get('label')!=('Person' if key=='C' else 'Cart'):errors.append('label')
        frames=set()
        for b in t.findall('box'):
            frame=int(b.get('frame'))
            if frame in frames or not 0<=frame<64:errors.append('frame uniqueness/range');continue
            frames.add(frame);observed+=1
            keyframes+=b.get('keyframe')=='1'
            r=expected[frame];box=[float(b.get(a)) for a in ('xtl','ytl','xbr','ybr')]
            if not (0<=box[0]<box[2]<=640 and 0<=box[1]<box[3]<=360):errors.append('box bounds')
            if b.get('outside')!=str(int(r['outside'])) or b.get('occluded')!=str(int(r['occluded'])):errors.append('visibility state')
            if not r['outside']:
                score=iou(box,r['box']);err=max(abs(a-b) for a,b in zip(box,r['box']))
                scores.append(score);edge.append(err)
                if score<.95 or err>1: errors.append('geometry tolerance')
        if frames!=set(range(64)): errors.append('missing frame')
    return {'pass':not errors,'errors':sorted(set(errors)),'track_count':len(tracks),'frame_states':observed,'visible_boxes':len(scores),'keyframes':keyframes,'min_iou':round(min(scores),6),'mean_iou':round(sum(scores)/len(scores),6),'max_edge_error_px':round(max(edge),4)}
def run(root):
    baseline=validate(root); assert baseline['pass'],baseline
    cases=[]
    def check(name,fn,expected):
        c=deepcopy(root);fn(c);result=validate(c)
        assert not result['pass'] and expected in result['errors'],(name,result)
        cases.append({'test':name,'expected_error':expected,'observed_errors':result['errors'],'pass':True})
    check('Duplicate track ID',lambda r:r.findall('track')[1].set('id','0'),'track identity')
    check('Wrong class',lambda r:r.findall('track')[2].set('label','Cart'),'label')
    check('Missing frame',lambda r:r.findall('track')[0].remove(r.findall('track')[0].findall('box')[7]),'missing frame')
    check('Duplicate frame',lambda r:r.findall('track')[0].append(deepcopy(r.findall('track')[0].findall('box')[8])),'frame uniqueness/range')
    check('Incorrect full occlusion',lambda r:r.findall('track')[0].findall('box')[32].set('outside','0'),'visibility state')
    check('Missed pedestrian overlap',lambda r:r.findall('track')[0].findall('box')[41].set('occluded','0'),'visibility state')
    check('Out of bounds',lambda r:r.findall('track')[0].findall('box')[0].set('xtl','-5'),'box bounds')
    check('Geometry drift',lambda r:r.findall('track')[0].findall('box')[10].set('xbr','160'),'geometry tolerance')
    return {'native_export':baseline,'negative_tests':cases,'scope':'Export vs source-derived geometry; not independent human QA, detector performance, or production certification.'}
if __name__=='__main__':
    root=E.parse(sys.argv[1]).getroot()
    report=run(root); print(json.dumps(report,indent=2))
    (P/'roundtrip_validation.json').write_text(json.dumps(report,indent=2)+'\n')
