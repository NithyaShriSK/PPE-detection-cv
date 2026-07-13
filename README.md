# SafeVision AI

SafeVision AI is a computer-vision based PPE monitoring system for construction sites, factories, warehouses, mines, and other safety-critical workplaces. It detects workers in images or live camera streams, checks whether required protective equipment is present, and stores the results for dashboards and reports.

This project is designed around a custom-trained YOLOv8m model that was trained on a helmet/PPE dataset and then integrated into the application. The trained weights are what make the helmet detection and compliance scoring specific to your use case.

## What This Project Does

- Detects people and PPE items in uploaded images, uploaded videos, and webcam frames
- Identifies helmet presence as part of PPE compliance
- Groups PPE items by worker and calculates compliance per person
- Assigns safety status and risk level for each worker
- Stores detection history in MongoDB
- Displays analytics charts and compliance summaries in the frontend
- Generates reports for review and auditing

## Why It Is Used

This project is used to automate safety monitoring where manual inspection is slow, inconsistent, or expensive. It helps teams:

- reduce human error in PPE checks
- detect missing helmets faster
- keep a record of violations and compliance trends
- support safety audits and incident prevention
- monitor multiple workers at once through live video or uploaded media

## Where It Is Used

Typical use cases include:

- construction sites
- manufacturing plants
- warehouses and logistics hubs
- oil, gas, and mining operations
- industrial inspection and workplace safety dashboards

## How It Works

1. The user uploads an image, uploads a video, or sends webcam frames from the frontend.
2. The FastAPI backend saves the media in the uploads folder.
3. The detection service loads the trained YOLO model from the models directory.
4. The model detects workers and PPE classes.
5. The backend groups PPE boxes around each worker using overlap logic.
6. Compliance is calculated from the PPE items found around that worker.
7. Safety status, risk level, and recommendations are generated.
8. The results are saved in MongoDB and shown in the dashboard, history, analytics, and reports pages.

## Tech Stack

### Backend
- FastAPI: API server and websocket handling
- Ultralytics YOLOv8m: custom-trained object detection model
- OpenCV: image and video processing
- MongoDB: stores detections, workers, settings, and reports
- ReportLab: PDF report generation

### Frontend
- React 18: user interface
- Vite: development and build tooling
- Tailwind CSS: styling
- React Router: page routing
- Recharts: analytics charts
- Axios: API requests

## Trained Model

I trained YOLOv8m on my own helmet dataset and used that trained model in this project. The backend is designed to load your custom weights first, so the application can run with your own PPE detector instead of only the default pretrained model.

If you retrain the model later, replace the weights file in the models folder with the new trained version.

## Prerequisites

- Python 3.8 or later
- Node.js 18 or later
- MongoDB running locally or on a remote server

## Installation

### 1. Clone or open the project
```bash
cd cv
```

### 2. Create and activate the Python environment
```bash
python -m venv cv
```

On Windows:
```bash
cv\Scripts\activate
```

### 3. Install backend dependencies
```bash
cd backend
pip install -r requirements.txt
```

### 4. Install frontend dependencies
```bash
cd ..\frontend
npm install
```

### 5. Configure environment variables
Create or update [backend/.env](backend/.env) with:
```env
MONGODB_URI=mongodb://localhost:27017
DATABASE_NAME=safevision
SECRET_KEY=change-this-in-production
ALGORITHM=HS256
```

### 6. Add your trained YOLOv8m weights
Place the trained helmet detection weights in the models folder. For example:

- [models/yolo11m.pt](models/yolo11m.pt) if you want to keep the current expected filename
- or update the code to point to your exported weights file

If the custom file is not found, the backend falls back to the generic YOLOv8m model.

## Running the Application

### Start MongoDB
Make sure MongoDB is running before starting the backend.

### Start the backend
```bash
cd backend
python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### Start the frontend
```bash
cd frontend
npm run dev
```

### Open the app
- Frontend: http://localhost:5173
- Backend API: http://localhost:8000
- API docs: http://localhost:8000/docs

## API Endpoints

### Upload and detection
- `POST /api/upload-image` - upload an image and run detection
- `POST /api/upload-video` - upload a video file
- `WS /api/webcam` - send live webcam frames

### Dashboard and history
- `GET /api/dashboard` - dashboard statistics
- `GET /api/history` - detection history
- `GET /api/history/{id}` - detection details

### Settings and reports
- `GET /api/settings` - read current settings
- `POST /api/settings` - update settings
- `GET /api/reports` - report data and exports

## PPE Compliance Logic

Each PPE item contributes 20 points:

- Helmet: 20
- Vest: 20
- Mask: 20
- Gloves: 20
- Goggles: 20

Maximum score: 100

### Safety status
- Score above 90: Safe
- Score from 70 to 90: Warning
- Score below 70: Unsafe

### Risk levels
- Low: all PPE present
- Medium: one item missing
- High: two items missing
- Critical: three or more items missing

## Project Structure

```text
cv/
├── backend/
│   ├── main.py
│   ├── detection.py
│   ├── compliance.py
│   ├── risk_analysis.py
│   ├── database.py
│   ├── models.py
│   ├── repositories/
│   └── routers/
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── api/
│   │   ├── App.jsx
│   │   └── main.jsx
│   └── package.json
├── models/
├── uploads/
│   ├── images/
│   └── videos/
└── reports/
```

## Training Your Own Helmet Model

1. Label your helmet dataset in YOLO format.
2. Train YOLOv8m with Ultralytics.
3. Export the trained weights.
4. Save the weights inside the models folder.
5. Run the backend and verify the app loads your custom model.

Example training command:
```bash
yolo detect train data=data.yaml model=yolov8m.pt epochs=100 imgsz=640
```

## Notes

- The backend creates the uploads, reports, and models folders on startup if they do not already exist.
- The current detector is focused on PPE compliance, so helmet detection is the key class for this project.
- If you use a different weights filename, update the model path in [backend/detection.py](backend/detection.py).

## License

MIT License
