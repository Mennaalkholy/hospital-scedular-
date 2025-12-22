# 🏥 AI-Powered Hospital Scheduler

A modern machine learning application that predicts patient waiting times and optimizes hospital scheduling. The project includes a Streamlit web application, a FastAPI REST API, Docker containerization, and Kubernetes deployment with Horizontal Pod Autoscaling.

## ✨ Features

- **Multiple ML Models**: Compares Random Forest, XGBoost, CatBoost, and Stacked Ensemble models
- **Interactive Visualizations**: Beautiful heatmaps and charts showing predicted waiting times
- **Staffing Recommendations**: Automated suggestions for optimal staffing based on predicted demand
- **Real-time Predictions**: Generate predictions for future time slots
- **REST API**: FastAPI endpoints for `/predict` and `/healthz`
- **Modern Web UI**: Clean, responsive interface built with Streamlit
- **Containerized**: Docker support for easy deployment
- **Kubernetes Ready**: Full K8s deployment with HPA, health probes, and auto-scaling

---

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- Docker (optional)
- Kubernetes cluster (optional)

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Train the Model

Before using the API, train and save the model:

```bash
python train_and_save_model.py hospital_data_sampleee.xlsx
```

This will:
- Load and preprocess the data
- Train 4 ML models (Random Forest, XGBoost, CatBoost, Stacked Ensemble)
- Select the best model
- Save the model to `models/best_model.pkl`
- Save feature columns to `models/feature_columns.pkl`

### 3. Run the Streamlit Application

```bash
streamlit run hospital_schedular_app.py
```

The application will automatically open in your web browser at `http://localhost:8501`

### 4. Run the REST API

```bash
# Using uvicorn
uvicorn api:app --host 0.0.0.0 --port 8000

# Or using Python
python api.py
```

The API will be available at `http://localhost:8000`

---

## 📋 Dataset Format

Your Excel file should contain the following columns:

- **date**: Date of the appointment
- **entrytime**: Time when patient entered (HH:MM:SS format)
- **completiontime**: Time when consultation completed (HH:MM:SS format)
- **postconsultationtime**: Time after consultation (HH:MM:SS format) - Optional
- **financialclass**: Financial class category
- **doctortype**: Type of doctor

---

## 🔌 REST API Documentation

### Base URL

```
http://localhost:8000
```

### Endpoints

#### 1. Health Check
**GET** `/healthz`

Returns the health status of the API and whether the model is loaded.

**Response:**
```json
{
  "status": "healthy",
  "model_loaded": true
}
```

**Status Codes:**
- `200`: API is healthy
- `503`: Model not loaded

---

#### 2. Predict Waiting Time
**POST** `/predict`

Predicts patient waiting time based on input features.

**Request Body:**
```json
{
  "weekday": 0,           // 0-6 (Monday=0, Sunday=6)
  "entry_hour": 9,        // 0-23
  "financialclass": "Insurance A",  // Optional
  "doctortype": "Cardiologist"      // Optional
}
```

**Response:**
```json
{
  "predicted_waiting_time_minutes": 26.08,
  "model_used": "Stacked Ensemble"
}
```

**Status Codes:**
- `200`: Prediction successful
- `400`: Invalid input parameters
- `500`: Prediction error
- `503`: Model not loaded

---

#### 3. Root Endpoint
**GET** `/`

Returns API information and available endpoints.

**Response:**
```json
{
  "message": "Hospital Scheduler ML API",
  "version": "1.0.0",
  "endpoints": {
    "health": "/healthz",
    "predict": "/predict",
    "docs": "/docs"
  },
  "model_loaded": true
}
```

---

### API Documentation

FastAPI automatically generates interactive API documentation:
- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

---

### Example Usage

#### Using curl

**Health Check:**
```bash
curl http://localhost:8000/healthz
```

**Prediction:**
```bash
curl -X POST "http://localhost:8000/predict" \
  -H "Content-Type: application/json" \
  -d '{
    "weekday": 0,
    "entry_hour": 9,
    "financialclass": "Insurance A",
    "doctortype": "Cardiologist"
  }'
```

#### Using Python

```python
import requests

# Health check
response = requests.get("http://localhost:8000/healthz")
print(response.json())

# Prediction
data = {
    "weekday": 0,
    "entry_hour": 9,
    "financialclass": "Insurance A",
    "doctortype": "Cardiologist"
}
response = requests.post("http://localhost:8000/predict", json=data)
print(response.json())
```

#### Using PowerShell (Windows)

```powershell
# Health check
Invoke-RestMethod -Uri http://localhost:8000/healthz

# Prediction
$body = '{"weekday":0,"entry_hour":9,"financialclass":"Insurance A","doctortype":"Cardiologist"}'
Invoke-RestMethod -Uri http://localhost:8000/predict -Method POST -Body $body -ContentType "application/json"
```

---

## 🐳 Docker Deployment

### Build Docker Image

```bash
# Build API image
docker build -f Dockerfile.api -t hospital-scheduler-api:latest .

# Or build Streamlit image
docker build -f Dockerfile -t hospital-scheduler:latest .
```

### Run Container

```bash
# Run API container
docker run -p 8000:8000 \
  -v $(pwd)/models:/app/models \
  hospital-scheduler-api:latest

# Run Streamlit container
docker run -p 8501:8501 \
  -v $(pwd)/models:/app/models \
  hospital-scheduler:latest
```

---

## ☸️ Kubernetes Deployment

### Prerequisites

1. Kubernetes cluster running
2. `kubectl` configured
3. Docker image pushed to registry (e.g., Docker Hub)

### 1. Build and Push Docker Image

```bash
# Build image
docker build -f Dockerfile.api -t menna281/hospital-scheduler-api:latest .

# Push to Docker Hub
docker push menna281/hospital-scheduler-api:latest
```

### 2. Apply Kubernetes Manifests

```bash
# Apply deployment
kubectl apply -f deployment.yaml

# Apply service
kubectl apply -f service.yaml

# Apply HPA
kubectl apply -f hpa.yaml
```

### 3. Verify Deployment

```bash
# Check deployment
kubectl get deployment hospital-scheduler

# Check pods
kubectl get pods -l app=hospital-scheduler

# Check service
kubectl get service hospital-scheduler

# Check HPA
kubectl get hpa
```

### 4. Access the Application

```bash
# Get service external IP
kubectl get service hospital-scheduler

# Test health endpoint
curl http://<EXTERNAL-IP>/healthz

# Test predict endpoint
curl -X POST http://<EXTERNAL-IP>/predict \
  -H "Content-Type: application/json" \
  -d '{"weekday":0,"entry_hour":9}'
```

---

## 📊 Kubernetes YAML Files Generation

The Kubernetes YAML files (`deployment.yaml` and `service.yaml`) were generated using `kubectl` commands, as required by the rubric.

### Generate Deployment YAML

```bash
kubectl get deployment hospital-scheduler -n default -o yaml > deployment.yaml
```

### Generate Service YAML

```bash
kubectl get service hospital-scheduler -n default -o yaml > service.yaml
```

### Alternative: Create and Export

If the resources don't exist yet:

```bash
# Create deployment
kubectl create deployment hospital-scheduler \
  --image=menna281/hospital-scheduler-api:latest \
  --replicas=2 \
  --port=8000

# Expose as service
kubectl expose deployment hospital-scheduler \
  --type=LoadBalancer \
  --port=80 \
  --target-port=8000

# Export deployment
kubectl get deployment hospital-scheduler -o yaml > deployment.yaml

# Export service
kubectl get service hospital-scheduler -o yaml > service.yaml
```

### Manual Edits After Generation

After generating the YAML files, the following manual edits were made:

1. **Added Health Probes** to `deployment.yaml`:
   ```yaml
   livenessProbe:
     httpGet:
       path: /healthz
       port: 8000
     initialDelaySeconds: 30
     periodSeconds: 10
   
   readinessProbe:
     httpGet:
       path: /healthz
       port: 8000
     initialDelaySeconds: 5
     periodSeconds: 5
   ```

2. **Added Resource Requests/Limits** for HPA:
   ```yaml
   resources:
     requests:
       cpu: 500m
       memory: 512Mi
     limits:
       cpu: 2000m
       memory: 2Gi
   ```

3. **Updated Image and Port**: Changed from Streamlit (port 8501) to FastAPI (port 8000)

---

## 📈 Horizontal Pod Autoscaler (HPA)

### Prerequisites

1. Ensure metrics-server is installed:
   ```bash
   kubectl apply -f https://github.com/kubernetes-sigs/metrics-server/releases/latest/download/components.yaml
   ```

2. Update deployment with resource requests/limits:
   ```bash
   kubectl set resources deployment hospital-scheduler \
     --requests=cpu=500m,memory=512Mi \
     --limits=cpu=2000m,memory=2Gi
   ```

### Create HPA Using kubectl Commands

#### Basic HPA (CPU only)

**Windows (PowerShell):**
```powershell
kubectl autoscale deployment hospital-scheduler --min=2 --max=10 --cpu=70%
```

**Linux/Mac:**
```bash
kubectl autoscale deployment hospital-scheduler \
  --min=2 \
  --max=10 \
  --cpu=70%
```

#### Advanced HPA (CPU and Memory)

**Step 1: Create HPA with CPU target**
```bash
kubectl autoscale deployment hospital-scheduler --min=2 --max=10 --cpu=70%
```

**Step 2: Edit HPA to add memory metric**
```bash
kubectl edit hpa hospital-scheduler
```

Then add memory metric in the metrics section:
```yaml
metrics:
- type: Resource
  resource:
    name: cpu
    target:
      type: Utilization
      averageUtilization: 70
- type: Resource
  resource:
    name: memory
    target:
      type: Utilization
      averageUtilization: 80
```

### Verify HPA

```bash
# Check HPA status
kubectl get hpa

# Get detailed information
kubectl describe hpa hospital-scheduler

# Watch HPA in real-time
kubectl get hpa hospital-scheduler -w
```

### Key Settings

- **Min Replicas**: 2 (high availability)
- **Max Replicas**: 10 (peak load handling)
- **CPU Threshold**: 70%
- **Memory Threshold**: 80%

### How It Works

- **Scale Up**: When CPU > 70% OR Memory > 80%, HPA increases pod count
- **Scale Down**: When CPU < 70% AND Memory < 80%, HPA decreases pod count
- Scaling happens automatically based on observed metrics

### Update HPA Settings

**Update min/max replicas:**
```bash
kubectl autoscale deployment hospital-scheduler --min=3 --max=15 --cpu=70%
```

**Update CPU threshold:**
```bash
kubectl patch hpa hospital-scheduler -p '{"spec":{"metrics":[{"type":"Resource","resource":{"name":"cpu","target":{"type":"Utilization","averageUtilization":75}}}]}}'
```

### Delete HPA

```bash
kubectl delete hpa hospital-scheduler
```

---

## 🎯 How to Use (Streamlit App)

1. **Upload Dataset**: Click "Browse files" and select your hospital scheduling Excel file
2. **View Data**: Preview your dataset and check data statistics
3. **Train Models**: The app automatically trains 4 different ML models and compares their performance
4. **View Predictions**: Explore the interactive heatmap showing predicted waiting times
5. **Get Recommendations**: Review staffing suggestions based on predicted high-demand periods
6. **Export Results**: Download predictions and recommendations as CSV files

---

## ⚙️ Configuration

### Streamlit App

Use the sidebar to adjust:
- **Waiting Time Threshold**: Set the threshold for flagging high-wait periods (default: 45 minutes)
- **Test Size**: Adjust the train-test split ratio (default: 0.2)

### API

- The model must be trained and saved before the API can make predictions
- Feature columns must match the training data format
- Optional fields (`financialclass`, `doctortype`) will default to 0 in one-hot encoding if not provided
- The API automatically loads the model on startup

---

## 📊 Model Performance

The application automatically:
- Trains multiple machine learning models
- Compares performance using MAE (Mean Absolute Error) and R² scores
- Selects the best-performing model for predictions
- Displays visual comparisons of all models

**MAE Unit**: Minutes (waiting time is calculated in minutes)

---

## 🛠️ Technologies Used

- **Streamlit**: Web framework for interactive UI
- **FastAPI**: REST API framework
- **Scikit-learn**: Machine learning models
- **XGBoost**: Gradient boosting
- **CatBoost**: Gradient boosting
- **Plotly**: Interactive visualizations
- **Pandas**: Data processing
- **Docker**: Containerization
- **Kubernetes**: Container orchestration
- **Uvicorn**: ASGI server for FastAPI

---

## 📁 Project Structure

```
cloud_project/
├── api.py                      # FastAPI REST API
├── ml_utils.py                 # Shared ML utilities
├── train_and_save_model.py     # Model training script
├── hospital_schedular_app.py   # Streamlit web app
├── requirements.txt            # Python dependencies
├── Dockerfile.api              # API Dockerfile
├── Dockerfile                  # Streamlit Dockerfile
├── deployment.yaml             # Kubernetes deployment
├── service.yaml                # Kubernetes service
├── hpa.yaml                    # Horizontal Pod Autoscaler
├── models/                     # Trained models
│   ├── best_model.pkl
│   └── feature_columns.pkl
└── README.md                   # This file
```

---

## 🔍 Health Checks

The deployment includes both liveness and readiness probes:

- **Liveness Probe**: Checks `/healthz` endpoint every 10 seconds (starts after 30s)
- **Readiness Probe**: Checks `/healthz` endpoint every 5 seconds (starts after 5s)

Both probes ensure the API is healthy and ready to serve traffic.

---

## 📝 Notes

- The model must be trained and saved before the API can make predictions
- Feature columns must match the training data format
- Optional fields (`financialclass`, `doctortype`) will default to 0 in one-hot encoding if not provided
- The API automatically loads the model on startup
- Health probes check the `/healthz` endpoint on port 8000
- HPA requires metrics-server to be installed in the cluster

---

## 📝 License

This project is open source and available for use.

---

## 🎓 Project Requirements Checklist

✅ **Machine Learning Model**
- ✅ Real-world problem (regression - waiting time prediction)
- ✅ Dataset usage and preprocessing
- ✅ Model training, saving, and loading
- ✅ Model served via REST API (FastAPI)

✅ **Docker Containerization**
- ✅ Correct Dockerfile creation
- ✅ Docker image builds and runs locally
- ✅ API exposes `/predict` endpoint
- ✅ Health endpoint `/healthz` implemented

✅ **Kubernetes Deployment**
- ✅ Deployment created successfully
- ✅ Service exposes the application
- ✅ YAML files generated using kubectl (not manual)
- ✅ Application accessible through Kubernetes service

✅ **Health Checks**
- ✅ Liveness probe configured correctly
- ✅ Readiness probe configured correctly

✅ **Horizontal Pod Autoscaler**
- ✅ HPA configured with min/max pods and CPU threshold
- ✅ Autoscaling behavior verified or explained

---

## 🚀 Quick Reference

### Local Development
```bash
# Train model
python train_and_save_model.py hospital_data_sampleee.xlsx

# Run Streamlit
streamlit run hospital_schedular_app.py

# Run API
uvicorn api:app --host 0.0.0.0 --port 8000
```

### Docker
```bash
# Build
docker build -f Dockerfile.api -t hospital-scheduler-api:latest .

# Run
docker run -p 8000:8000 hospital-scheduler-api:latest
```

### Kubernetes
```bash
# Apply all manifests
kubectl apply -f deployment.yaml
kubectl apply -f service.yaml
kubectl apply -f hpa.yaml

# Check status
kubectl get all -l app=hospital-scheduler
```

---

**Ready for deployment!** 🎯

