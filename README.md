# SafeVision AI

An AI-Powered Personal Protective Equipment (PPE) Compliance Monitoring System using Computer Vision.

## Features

- **Real-time PPE Detection**: Detects helmets, vests, masks, gloves, and goggles
- **Multiple Input Sources**: Image upload, video upload, and live webcam
- **Compliance Scoring**: Calculates PPE compliance percentage for each worker
- **Risk Analysis**: Generates risk levels (Low/Medium/High/Critical) with recommendations
- **Analytics Dashboard**: Visual charts for compliance trends and violation types
- **Report Generation**: PDF and CSV export capabilities
- **Dark Mode**: Modern UI with light/dark theme support

## Tech Stack

### Backend
- **FastAPI**: Python web framework
- **Ultralytics YOLO11m**: Object detection model
- **MongoDB**: Database for detections, workers, reports, and settings
- **OpenCV**: Image processing
- **ReportLab**: PDF generation

### Frontend
- **React 18**: UI framework
- **Vite**: Build tool
- **TailwindCSS**: Styling
- **Framer Motion**: Animations
- **Recharts**: Data visualization
- **React Router**: Navigation
- **Axios**: HTTP client

## Prerequisites

- Python 3.8+
- Node.js 18+
- MongoDB (running on localhost:27017)

## Installation

### 1. Clone the repository
```bash
cd cv
```

### 2. Set up Python virtual environment
```bash
python -m venv cv
# Windows
cv\Scripts\activate
# Linux/Mac
source cv/bin/activate
```

### 3. Install backend dependencies
```bash
cd backend
pip install -r requirements.txt
```

### 4. Install frontend dependencies
```bash
cd frontend
npm install
```

### 5. Configure environment variables
Edit `backend/.env`:
```env
MONGODB_URI=mongodb://localhost:27017
DATABASE_NAME=safevision
SECRET_KEY=your-secret-key-change-this-in-production
ALGORITHM=HS256
```

### 6. Download YOLO model (optional)
The system will automatically download YOLOv8m if no custom model is found. To use a custom model:
- Place your trained YOLO11m model at `models/yolo11m.pt` (or `models/yolov11m.pt`)

## Running the Application

### Start MongoDB
```bash
# Windows
mongod

# Linux/Mac
sudo systemctl start mongodb
```

### Start Backend
```bash
cd backend
python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### Start Frontend
```bash
cd frontend
npm run dev
```

### Access the Application
- Frontend: http://localhost:5173
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/docs

## API Endpoints

### Upload
- `POST /api/upload-image` - Upload image for detection
- `POST /api/upload-video` - Upload video for detection
- `WS /api/webcam` - Live webcam streaming

### Dashboard
- `GET /api/dashboard` - Get dashboard statistics

### History
- `GET /api/history` - Get detection history
- `GET /api/history/{id}` - Get specific detection

### Settings
- `GET /api/settings` - Get application settings
- `POST /api/settings` - Update settings

## PPE Compliance Logic

Each PPE item contributes 20 points to the compliance score:
- Helmet: 20 points
- Vest: 20 points
- Mask: 20 points
- Gloves: 20 points
- Goggles: 20 points

**Maximum Score**: 100 points

### Safety Status
- **Score > 90**: SAFE (Green)
- **Score 70-90**: WARNING (Orange)
- **Score < 70**: UNSAFE (Red)

### Risk Levels
- **LOW**: All PPE present
- **MEDIUM**: 1 PPE missing
- **HIGH**: 2 PPE missing
- **CRITICAL**: 3+ PPE missing

## Project Structure

```
cv/
├── backend/
│   ├── main.py                 # FastAPI entry point
│   ├── models.py               # Pydantic models
│   ├── database.py             # MongoDB connection
│   ├── detection.py            # YOLO detection service
│   ├── compliance.py           # Compliance calculator
│   ├── risk_analysis.py        # Risk analyzer
│   ├── repositories/           # Database repositories
│   ├── routers/                # API endpoints
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── components/          # React components
│   │   ├── api/                 # API configuration
│   │   ├── App.jsx              # Main app
│   │   └── main.jsx             # Entry point
│   ├── package.json
│   └── vite.config.js
├── models/                     # YOLO models
├── uploads/                     # Uploaded files
│   ├── images/
│   └── videos/
└── reports/                     # Generated reports
```

## Development

### Adding New Features
1. Add backend endpoint in `backend/routers/`
2. Add frontend component in `frontend/src/components/`
3. Update routing in `frontend/src/App.jsx`

### Training Custom YOLO Model
1. Prepare dataset with YOLO format
2. Train using Ultralytics:
```bash
yolo detect train data=data.yaml model=yolov11m.pt epochs=100
```
3. Place trained model in `models/` directory

## License

MIT License

## Support

For issues and questions, please open an issue on the repository.
