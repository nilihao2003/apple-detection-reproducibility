# Reproducibility Package

## Project
Lightweight Apple Detection for Smart Orchard Yield Estimation Using an Occlusion-Aware Multi-Scale Feature Enhancement Network

## Final adopted model
YOLOv8s + OA-MFE v2

## Included contents
- configs/: model configuration files
- ultralytics_patch/: modified source files
- processed_split_lists/: train/val/test filename lists and data.yaml
- figure_scripts/: scripts used to generate Figure 2
- figures/: final Figure 2 image
- weights/: best checkpoint of the final adopted model

## Main experimental settings
- Input size: 640
- Batch size: 16
- Device: single GPU
- Final main model: YOLOv8s + OA-MFE v2
- Count Loss branch: exploratory only, not adopted as final model

## Suggested inference command
yolo detect predict \
  model=best_yolov8s_oa_mfe_v2.pt \
  source=images/test \
  imgsz=640 \
  conf=0.25 \
  iou=0.7 \
  save=True

## Notes
This package is prepared for manuscript submission and reproducibility support.
