from ultralytics import YOLO
import cv2
import numpy as np
import torch
from pathlib import Path
from typing import List, Dict, Tuple
from backend.models import DetectionBox, PPECompliance, WorkerDetection, SafetyStatus, RiskLevel
import uuid

# Monkey-patch torch.load to disable weights_only for Ultralytics compatibility
_original_torch_load = torch.load
def _patched_torch_load(*args, **kwargs):
    kwargs.setdefault('weights_only', False)
    return _original_torch_load(*args, **kwargs)
torch.load = _patched_torch_load


class DetectionService:
    def __init__(self, model_path: str = "models/yolo11m.pt"):
        self.model = None
        self.model_path = model_path
        self.project_root = Path(__file__).resolve().parents[1]
        self.ppe_weights = {
            "helmet": 20,
            "vest": 20,
            "mask": 20,
            "gloves": 20,
            "goggles": 20
        }

    def _candidate_model_paths(self) -> List[Path]:
        raw_path = Path(self.model_path)
        candidates = [
            raw_path,
            Path.cwd() / raw_path,
            self.project_root / raw_path,
            self.project_root / "models" / "yolo11m.pt",
            self.project_root / "models" / "yolov11m.pt",
            self.project_root / "backend" / "models" / "yolo11m.pt",
            self.project_root / "backend" / "models" / "yolov11m.pt",
        ]

        unique_candidates = []
        seen = set()
        for candidate in candidates:
            resolved = candidate.resolve(strict=False)
            if resolved not in seen:
                seen.add(resolved)
                unique_candidates.append(candidate)
        return unique_candidates

    def load_model(self):
        if self.model is None:
            try:
                for candidate in self._candidate_model_paths():
                    if candidate.exists():
                        print(f"Loading PPE model from {candidate}")
                        self.model = YOLO(str(candidate))
                        break

                if self.model is None:
                    print(
                        f"PPE model not found. Tried: {', '.join(str(path) for path in self._candidate_model_paths())}. "
                        "Falling back to yolov8m.pt, which does not detect PPE classes."
                    )
                    self.model = YOLO("yolov8m.pt")
            except Exception as e:
                print(f"Error loading model: {e}")
                # Fallback to YOLOv8 if custom model not found
                try:
                    self.model = YOLO("yolov8m.pt")
                except Exception as e2:
                    print(f"Error loading fallback model: {e2}")
                    raise
        return self.model

    def detect_image(self, image_path: str, confidence_threshold: float = 0.5) -> Tuple[List[Dict], np.ndarray]:
        model = self.load_model()
        
        # Read image
        image = cv2.imread(image_path)
        if image is None:
            raise ValueError(f"Could not read image: {image_path}")
        
        # Run detection
        results = model(image, conf=confidence_threshold, iou=0.45)
        
        detections = []
        annotated_image = image.copy()
        
        for result in results:
            boxes = result.boxes
            for box in boxes:
                x1, y1, x2, y2 = box.xyxy[0].cpu().numpy()
                confidence = float(box.conf[0].cpu().numpy())
                class_id = int(box.cls[0].cpu().numpy())
                class_name = self._resolve_class_name(model, class_id)
                
                detection = {
                    "x1": float(x1),
                    "y1": float(y1),
                    "x2": float(x2),
                    "y2": float(y2),
                    "confidence": confidence,
                    "class_name": class_name
                }
                detections.append(detection)
                
                # Draw bounding box
                color = self._get_color_for_class(class_name)
                cv2.rectangle(annotated_image, (int(x1), int(y1)), (int(x2), int(y2)), color, 2)
                cv2.putText(annotated_image, f"{class_name} {confidence:.2f}", 
                           (int(x1), int(y1) - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 2)

        helmet_detections = self._infer_helmet_detections(image, detections)
        for detection in helmet_detections:
            detections.append(detection)
            cv2.rectangle(
                annotated_image,
                (int(detection["x1"]), int(detection["y1"])),
                (int(detection["x2"]), int(detection["y2"])),
                self._get_color_for_class("helmet"),
                2,
            )
            cv2.putText(
                annotated_image,
                f"helmet {detection['confidence']:.2f}",
                (int(detection["x1"]), int(detection["y1"]) - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.5,
                self._get_color_for_class("helmet"),
                2,
            )
        
        return detections, annotated_image

    def detect_frame(self, frame: np.ndarray, confidence_threshold: float = 0.5) -> Tuple[List[Dict], np.ndarray]:
        model = self.load_model()
        
        # Run detection
        results = model(frame, conf=confidence_threshold, iou=0.45)
        
        detections = []
        annotated_frame = frame.copy()
        
        for result in results:
            boxes = result.boxes
            for box in boxes:
                x1, y1, x2, y2 = box.xyxy[0].cpu().numpy()
                confidence = float(box.conf[0].cpu().numpy())
                class_id = int(box.cls[0].cpu().numpy())
                class_name = self._resolve_class_name(model, class_id)
                
                detection = {
                    "x1": float(x1),
                    "y1": float(y1),
                    "x2": float(x2),
                    "y2": float(y2),
                    "confidence": confidence,
                    "class_name": class_name
                }
                detections.append(detection)
                
                # Draw bounding box
                color = self._get_color_for_class(class_name)
                cv2.rectangle(annotated_frame, (int(x1), int(y1)), (int(x2), int(y2)), color, 2)
                cv2.putText(annotated_frame, f"{class_name} {confidence:.2f}", 
                           (int(x1), int(y1) - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 2)

        helmet_detections = self._infer_helmet_detections(frame, detections)
        for detection in helmet_detections:
            detections.append(detection)
            cv2.rectangle(
                annotated_frame,
                (int(detection["x1"]), int(detection["y1"])),
                (int(detection["x2"]), int(detection["y2"])),
                self._get_color_for_class("helmet"),
                2,
            )
            cv2.putText(
                annotated_frame,
                f"helmet {detection['confidence']:.2f}",
                (int(detection["x1"]), int(detection["y1"]) - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.5,
                self._get_color_for_class("helmet"),
                2,
            )
        
        return detections, annotated_frame

    def _infer_helmet_detections(self, image: np.ndarray, detections: List[Dict]) -> List[Dict]:
        helmet_detections = []
        existing_helmets = [d for d in detections if d["class_name"] == "helmet"]

        for person in [d for d in detections if d["class_name"] == "person"]:
            head_box = self._head_region_from_person(person, image.shape)
            if head_box is None:
                continue

            if any(self._calculate_iou(head_box, helmet) > 0.05 for helmet in existing_helmets):
                continue

            if self._looks_like_helmet(image, head_box):
                helmet_detections.append(
                    {
                        "x1": head_box["x1"],
                        "y1": head_box["y1"],
                        "x2": head_box["x2"],
                        "y2": head_box["y2"],
                        "confidence": 0.55,
                        "class_name": "helmet",
                    }
                )

        return helmet_detections

    def _head_region_from_person(self, person: Dict, image_shape: Tuple[int, int, int]) -> Dict | None:
        image_height, image_width = image_shape[:2]
        x1 = max(0, int(person["x1"] + (person["x2"] - person["x1"]) * 0.15))
        x2 = min(image_width, int(person["x2"] - (person["x2"] - person["x1"]) * 0.15))
        y1 = max(0, int(person["y1"]))
        y2 = min(image_height, int(person["y1"] + (person["y2"] - person["y1"]) * 0.35))

        if x2 <= x1 or y2 <= y1:
            return None

        return {"x1": x1, "y1": y1, "x2": x2, "y2": y2}

    def _looks_like_helmet(self, image: np.ndarray, box: Dict) -> bool:
        roi = image[int(box["y1"]):int(box["y2"]), int(box["x1"]):int(box["x2"])]
        if roi.size == 0:
            return False

        hsv = cv2.cvtColor(roi, cv2.COLOR_BGR2HSV)
        lower_yellow = np.array([10, 40, 80])
        upper_yellow = np.array([45, 255, 255])
        mask = cv2.inRange(hsv, lower_yellow, upper_yellow)

        yellow_ratio = float(np.count_nonzero(mask)) / float(mask.size)
        if yellow_ratio < 0.08:
            return False

        kernel = np.ones((3, 3), np.uint8)
        cleaned = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
        contours, _ = cv2.findContours(cleaned, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        if not contours:
            return False

        largest_area = max(cv2.contourArea(contour) for contour in contours)
        roi_area = float(roi.shape[0] * roi.shape[1])
        return (largest_area / roi_area) > 0.03

    def _resolve_class_name(self, model, class_id: int) -> str:
        names = getattr(model, "names", {})
        if isinstance(names, dict):
            label = names.get(class_id, "unknown")
        elif isinstance(names, list) and class_id < len(names):
            label = names[class_id]
        else:
            label = "unknown"

        if self._model_has_ppe_labels(model):
            return label

        return label if label == "person" else "unknown"

    def _model_has_ppe_labels(self, model) -> bool:
        names = getattr(model, "names", {})
        if isinstance(names, dict):
            labels = set(names.values())
        elif isinstance(names, list):
            labels = set(names)
        else:
            labels = set()

        return any(label in labels for label in {"helmet", "vest", "gloves", "goggles", "mask"})

    def group_detections_by_worker(self, detections: List[Dict]) -> List[WorkerDetection]:
        # Group PPE detections by person
        persons = [d for d in detections if d["class_name"] == "person"]
        ppe_items = [d for d in detections if d["class_name"] != "person"]
        
        workers = []
        
        for i, person in enumerate(persons):
            worker_id = f"worker_{uuid.uuid4().hex[:8]}"
            
            # Find PPE items associated with this person (based on overlap)
            person_box = {
                "x1": person["x1"],
                "y1": person["y1"],
                "x2": person["x2"],
                "y2": person["y2"]
            }
            
            worker_ppe = {
                "helmet": [],
                "vest": [],
                "mask": [],
                "gloves": [],
                "goggles": []
            }
            
            for ppe in ppe_items:
                if self._calculate_iou(person_box, ppe) > 0.1:
                    ppe_type = ppe["class_name"]
                    if ppe_type in worker_ppe:
                        worker_ppe[ppe_type].append(ppe)
            
            # Create detection boxes
            boxes = []
            for ppe_type, items in worker_ppe.items():
                for item in items:
                    boxes.append(DetectionBox(
                        x1=item["x1"],
                        y1=item["y1"],
                        x2=item["x2"],
                        y2=item["y2"],
                        confidence=item["confidence"],
                        class_name=item["class_name"]
                    ))
            
            # Calculate compliance
            compliance = PPECompliance(
                helmet=len(worker_ppe["helmet"]) > 0,
                vest=len(worker_ppe["vest"]) > 0,
                mask=len(worker_ppe["mask"]) > 0,
                gloves=len(worker_ppe["gloves"]) > 0,
                goggles=len(worker_ppe["goggles"]) > 0
            )
            
            # Calculate compliance score
            compliance_score = self._calculate_compliance_score(compliance)
            
            # Determine safety status
            safety_status = self._determine_safety_status(compliance_score)
            
            # Determine risk level
            risk_level = self._determine_risk_level(compliance)
            
            # Generate recommendations
            recommendations = self._generate_recommendations(compliance, risk_level)
            
            worker = WorkerDetection(
                worker_id=worker_id,
                boxes=boxes,
                compliance=compliance,
                compliance_score=compliance_score,
                safety_status=safety_status,
                risk_level=risk_level,
                recommendations=recommendations
            )
            
            workers.append(worker)
        
        return workers

    def _calculate_compliance_score(self, compliance: PPECompliance) -> int:
        score = 0
        if compliance.helmet:
            score += 20
        if compliance.vest:
            score += 20
        if compliance.mask:
            score += 20
        if compliance.gloves:
            score += 20
        if compliance.goggles:
            score += 20
        return score

    def _determine_safety_status(self, score: int) -> SafetyStatus:
        if score > 90:
            return SafetyStatus.SAFE
        elif score >= 70:
            return SafetyStatus.WARNING
        else:
            return SafetyStatus.UNSAFE

    def _determine_risk_level(self, compliance: PPECompliance) -> RiskLevel:
        missing_count = 0
        if not compliance.helmet:
            missing_count += 1
        if not compliance.vest:
            missing_count += 1
        if not compliance.mask:
            missing_count += 1
        if not compliance.gloves:
            missing_count += 1
        if not compliance.goggles:
            missing_count += 1
        
        if missing_count == 0:
            return RiskLevel.LOW
        elif missing_count == 1:
            return RiskLevel.MEDIUM
        elif missing_count == 2:
            return RiskLevel.HIGH
        else:
            return RiskLevel.CRITICAL

    def _generate_recommendations(self, compliance: PPECompliance, risk_level: RiskLevel) -> List[str]:
        recommendations = []
        
        if not compliance.helmet:
            recommendations.append("Provide safety helmet immediately")
        if not compliance.vest:
            recommendations.append("Issue high-visibility safety vest")
        if not compliance.mask:
            recommendations.append("Ensure face mask is worn")
        if not compliance.gloves:
            recommendations.append("Provide safety gloves")
        if not compliance.goggles:
            recommendations.append("Require safety goggles")
        
        if risk_level == RiskLevel.CRITICAL:
            recommendations.append("RESTRICT ACCESS - Supervisor inspection required")
        elif risk_level == RiskLevel.HIGH:
            recommendations.append("Supervisor attention required")
        elif risk_level == RiskLevel.MEDIUM:
            recommendations.append("Monitor worker compliance")
        
        return recommendations

    def _calculate_iou(self, box1: Dict, box2: Dict) -> float:
        x1 = max(box1["x1"], box2["x1"])
        y1 = max(box1["y1"], box2["y1"])
        x2 = min(box1["x2"], box2["x2"])
        y2 = min(box1["y2"], box2["y2"])
        
        if x2 < x1 or y2 < y1:
            return 0.0
        
        intersection = (x2 - x1) * (y2 - y1)
        area1 = (box1["x2"] - box1["x1"]) * (box1["y2"] - box1["y1"])
        area2 = (box2["x2"] - box2["x1"]) * (box2["y2"] - box2["y1"])
        union = area1 + area2 - intersection
        
        return intersection / union if union > 0 else 0.0

    def _get_color_for_class(self, class_name: str) -> Tuple[int, int, int]:
        colors = {
            "person": (0, 255, 0),
            "helmet": (255, 0, 0),
            "vest": (0, 0, 255),
            "gloves": (255, 255, 0),
            "goggles": (255, 0, 255),
            "mask": (0, 255, 255)
        }
        return colors.get(class_name, (128, 128, 128))


detection_service = DetectionService()
