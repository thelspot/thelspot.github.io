# Computer Vision Annotation & Quality Assurance — CVAT
Two original synthetic case studies showcasing real CVAT Online imports, annotation inspection, native exports, quality gates, and reproducible checks. No client data.

- **[CVAT-02 — Advanced loading dock](cvat-02/FINAL_REVIEW.md):** flagship challenge, 180 frames, 9 tracks, 8 segmentation images, 59 instances. Six seeded scenarios identified and corrected through technical auditing; actual native exports passed validation. Mixed masks and polygons, occlusion, same-class identity and boundary handling.
- **[CVAT-01 — Warehouse](cvat-01/README.md):** supporting tracking exercise, 64 frames, 3 tracks, 8/8 seeded validator tests, native export confirmed. User visually reviewed and approved.

The candidate inspected both synthetic labs; detailed dataset generation, defect analysis and corrections were programmatic and assistant-supported. Source-derived IoU is not independent human accuracy. See each case for actual actions and limitations.

The original 12-frame COCO dataset remains a calibration sample, not the main evidence.
