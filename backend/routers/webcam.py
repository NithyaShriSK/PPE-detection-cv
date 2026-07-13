from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from typing import List
import json
import base64
import cv2
import numpy as np
from backend.detection import detection_service

router = APIRouter()


class ConnectionManager:
    def __init__(self):
        self.active_connections: List[WebSocket] = []

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)

    def disconnect(self, websocket: WebSocket):
        self.active_connections.remove(websocket)

    async def send_personal_message(self, message: str, websocket: WebSocket):
        await websocket.send_text(message)

    async def broadcast(self, message: str):
        for connection in self.active_connections:
            await connection.send_text(message)


manager = ConnectionManager()


@router.websocket("/webcam")
async def webcam_endpoint(websocket: WebSocket):
    await manager.connect(websocket)
    try:
        while True:
            data = await websocket.receive_text()
            
            try:
                # Parse base64 encoded frame
                frame_data = json.loads(data)
                image_data = base64.b64decode(frame_data["image"])
                nparr = np.frombuffer(image_data, np.uint8)
                frame = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
                
                # Run detection
                detections, annotated_frame = detection_service.detect_frame(frame)
                workers = detection_service.group_detections_by_worker(detections)
                
                # Encode annotated frame
                _, buffer = cv2.imencode('.jpg', annotated_frame)
                annotated_base64 = base64.b64encode(buffer).decode('utf-8')
                
                # Calculate stats
                total_workers = len(workers)
                safe_workers = sum(1 for w in workers if w.safety_status.value == "safe")
                unsafe_workers = total_workers - safe_workers
                compliance_percentage = (safe_workers / total_workers * 100) if total_workers > 0 else 0
                
                # Send results
                response = {
                    "annotated_image": annotated_base64,
                    "total_workers": total_workers,
                    "safe_workers": safe_workers,
                    "unsafe_workers": unsafe_workers,
                    "compliance_percentage": compliance_percentage,
                    "workers": [w.model_dump() for w in workers]
                }
                
                await manager.send_personal_message(json.dumps(response), websocket)
            except Exception as e:
                await manager.send_personal_message(json.dumps({"error": str(e)}), websocket)
    except WebSocketDisconnect:
        manager.disconnect(websocket)
