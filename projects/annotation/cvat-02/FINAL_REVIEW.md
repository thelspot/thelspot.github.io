# CVAT-02 — Loading dock tracking and instance segmentation

**Disposition: ACCEPT corrected synthetic dataset.** Initial candidate: REWORK. Native CVAT import and export completed December 23, 2026.

## Scenario and role
Original synthetic loading-dock sequence: 180 frames, 9 persistent tracks, three classes (person, cart, forklift), and 8 selected segmentation images. Track identity through crossing trajectories, frame-edge clipping and rack occlusion; distinguish visible masks from amodal tracking boxes.

Ahuruezenma Tochukwu visually inspected the annotation lab and preferred the richer CVAT-02 scene to CVAT-01. The technical audit, seeded-defect identification, replacement XML generation and native export checks were performed programmatically with assistant support; this is not evidence of independently hand-drawing every annotation or personally discovering every fault.

## Candidate defect register
| Case | Location | Finding | Severity | Corrective action |
|---|---|---|---|---|
| D01 | Track A, frame 48 | Shifted bounding box | Major | Restore reference-aligned geometry |
| D02 | Tracks A and I, frame 68 | Geometry swapped between carts; identity continuity violated | Major | Restore both cart identities/coordinates |
| D03 | Track C, frame 90 | Visible person marked outside | Major | Restore visible state and geometry |
| D04 | Track F, frame 108 | Partial occlusion flag missing | Major | Restore occluded state |
| D05 | Segmentation image index 2, source frame 68 | Missing visible instance | Major | Restore omitted segmentation instance |
| D06 | Segmentation image index 5, source frame 130 | Wrong instance class | Major | Restore correct class |

Six deliberately seeded scenarios affecting seven records. These are controlled test defects, not natural errors in a client dataset.

## Final verification
- Both corrected annotation inputs replaced the review versions in actual CVAT Online jobs. Requests showed Finished, 100%.
- Native CVAT for video 1.1 and CVAT for images 1.1 exports were downloaded and re-audited. The masks-to-polygons conversion was disabled for segmentation.
- Tracking: 1,620 frame states, 1,363 eligible visible boxes, mean IoU 98.4268%, minimum 90.0114%, maximum coordinate deviation 1.5 px, no detected discrepancies.
- Segmentation: 59/59 expected instances across eight images; 47 masks and 12 polygons; pixel comparison IoU 100% against the synthetic reference; no detected class or occlusion discrepancies.
- Acceptance criteria: no visibility/identity/class mismatch, tracking IoU >= 0.90 and edge error <= 1.5 px, segmentation IoU >= 0.95 and complete instance coverage. All passed.

Metrics are fidelity to source-derived geometry, not independent human accuracy or model performance. No real surveillance, client work, or production outcomes. Raw account metadata was removed from native exports without altering annotation elements.

## Evidence and reproduction
- `tracking_review.xml` / `segmentation_review.xml`: seeded candidates
- `tracking_native_redacted.xml` / `segmentation_native_redacted.xml`: actual corrected CVAT exports
- `final_validation.json`: candidate and final results
- `validate.py`, reference JSON, generator/build scripts, original synthetic inputs
- Run `python validate.py` for local candidates; for native export checks run:
  `python -c "import validate as v; print(v.track_audit('tracking_native_redacted.xml')); print(v.seg_audit('segmentation_native_redacted.xml'))"`
- Python 3, numpy, scipy, matplotlib, Pillow and ffmpeg for full reproduction.
