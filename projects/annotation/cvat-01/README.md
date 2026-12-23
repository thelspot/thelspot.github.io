# CVAT-01: Advanced Warehouse Multi-Object Tracking & Annotation QA

**Status:** Native CVAT import/export and automated validation passed; portfolio reviewer visual review complete.

## Problem
A fixed overhead warehouse camera must maintain identity across same-class moving carts, partial and full occlusion behind a rack, a pedestrian crossing a cart's path, and objects clipped by frame boundaries. The data are an original synthetic 8-second 640 × 360, 8 fps clip (64 frames). This is a personal portfolio lab, not client work or production data.

## Policy
- Two Cart tracks (A left-to-right, B right-to-left) and one Person track (C lower-to-upper). Retain identity through occlusion; do not split or switch IDs.
- Use amodal rectangular boxes for partially visible objects (extent of object clipped at the image edge); set occluded when another rendered object hides part of the in-frame silhouette. Frame-edge clipping alone does not set occluded. Fully hidden objects: outside=1, occluded=0, preserve the track for reappearance.
- Use sparse keyframes around changes in visibility and border contact; refine interpolation until each visible frame has IoU >= 0.95 and each coordinate error <= 1 px relative to the synthetic reference.
- Reference is rendered silhouette geometry, including draw order (rack and pedestrian). It is not independently hand-labelled; no detector was evaluated.

## Actual workflow
1. User created CVAT Online task and uploaded original synthetic clip.
2. Source-derived prelabels were generated automatically using render primitives, with explicit track identity and occlusion states. 53 sparse keyframes.
3. Imported via CVAT Online's native CVAT 1.1 annotation import. The Requests screen confirmed 100% finished; editor displayed three rectangle tracks.
4. Exported via native CVAT for video 1.1, downloaded and parsed the actual export.
5. Checked exported frame coverage, label, track ID, box bounds, occlusion/outside state and geometry. All 8 injected fault tests were detected. The raw downloaded file included account metadata; the included copy removes owner, assignee, internal segment URLs, job ID and bug tracker metadata; annotation elements are unchanged.
6. User visually inspected the three-object scene and approved it. Detailed automated validation and annotation generation were assistant-supported; no claim of manually annotating all frames.

## Round-trip results
64 frames, 3 tracks, 192 track-frame states, 188 visible boxes, 4 full-occlusion states, 53 keyframes. Mean IoU 0.985011, minimum IoU 0.951633, max edge deviation 0.8 px, no visibility-state mismatches. 8/8 validator mutation tests passed. These metrics measure fidelity to source-derived geometry and format preservation, not independent annotation accuracy or model quality.

## Reproduce
Python 3 with Pillow; ffmpeg for rendering. Run:
```sh
python generate_clip.py
python build_tracks.py
python validate_export.py CVAT-01_export_redacted.xml
```
Native CVAT document format: https://docs.cvat.ai/docs/dataset_management/formats/format-cvat/

## Reviewer disposition
User visually reviewed the clip and confirmed approval, describing two road-crossing objects and another moving through the lane. The automated audit passed; ACCEPT for this synthetic exercise. No independently recorded frame-by-frame human audit is claimed.
