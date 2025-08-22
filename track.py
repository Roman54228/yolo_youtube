import numpy as np
import supervision as sv
from ultralytics import YOLO

model = YOLO("best.pt")
box_annotator = sv.BoxAnnotator(thickness=7)

def callback(frame: np.ndarray, _: int) -> np.ndarray:
    results = model(frame)[0]
    detections = sv.Detections.from_ultralytics(results)
    return box_annotator.annotate(frame.copy(), detections=detections)

sv.process_video(
    source_path="vehicles.mp4",
    target_path="result_vehicles.mp4",
    callback=callback
)