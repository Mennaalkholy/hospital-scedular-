"""
FastAPI REST API for Hospital Scheduler ML Model
Provides /predict and /healthz endpoints
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
import logging
from ml_utils import load_model, prepare_features_for_prediction, MODEL_PATH, FEATURE_COLUMNS_PATH

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI(
    title="Hospital Scheduler ML API",
    description="REST API for predicting patient waiting times",
    version="1.0.0"
)

# Global variables for model and feature columns
model = None
feature_columns = None
model_loaded = False

# Pydantic models for request/response
class PredictionRequest(BaseModel):
    weekday: int = 0  # 0-6 (Monday-Sunday)
    entry_hour: int = 9  # 0-23
    financialclass: Optional[str] = None
    doctortype: Optional[str] = None

class PredictionResponse(BaseModel):
    predicted_waiting_time_minutes: float
    model_used: str

class HealthResponse(BaseModel):
    status: str
    model_loaded: bool

def load_model_from_disk():
    """Load the trained model and feature columns"""
    global model, feature_columns, model_loaded
    
    try:
        logger.info("Loading model from disk...")
        model, feature_columns = load_model(MODEL_PATH, FEATURE_COLUMNS_PATH)
        if model is not None and feature_columns is not None:
            model_loaded = True
            logger.info("Model loaded successfully")
            return True
        else:
            logger.warning("Model files not found. Model needs to be trained first.")
            model_loaded = False
            return False
    except Exception as e:
        logger.error(f"Error loading model: {str(e)}")
        model_loaded = False
        return False


@app.on_event("startup")
async def startup_event():
    """Load model on startup"""
    load_model_from_disk()

@app.get("/healthz", response_model=HealthResponse)
async def health_check():
    """
    Health check endpoint
    Returns the health status of the API and whether the model is loaded
    """
    return HealthResponse(
        status="healthy" if model_loaded else "model_not_loaded",
        model_loaded=model_loaded
    )

@app.post("/predict", response_model=PredictionResponse)
async def predict(request: PredictionRequest):
    """
    Predict patient waiting time
    
    Args:
        request: PredictionRequest with:
            - weekday: 0-6 (Monday=0, Sunday=6)
            - entry_hour: 0-23
            - financialclass: Optional financial class category
            - doctortype: Optional doctor type category
    
    Returns:
        PredictionResponse with predicted waiting time in minutes
    """
    if not model_loaded:
        raise HTTPException(
            status_code=503,
            detail="Model not loaded. Please train the model first using the training script."
        )
    
    # Validate inputs
    if request.weekday < 0 or request.weekday > 6:
        raise HTTPException(
            status_code=400,
            detail="weekday must be between 0 (Monday) and 6 (Sunday)"
        )
    
    if request.entry_hour < 0 or request.entry_hour > 23:
        raise HTTPException(
            status_code=400,
            detail="entry_hour must be between 0 and 23"
        )
    
    try:
        # Prepare features using shared utility
        features_df = prepare_features_for_prediction(
            weekday=request.weekday,
            entry_hour=request.entry_hour,
            financialclass=request.financialclass,
            doctortype=request.doctortype,
            feature_columns=feature_columns
        )
        
        # Make prediction
        prediction = model.predict(features_df)[0]
        
        # Get model name
        model_name = "CatBoost"  # Default, or extract from model object
        if hasattr(model, 'estimators_'):
            model_name = "Stacked Ensemble"
        elif hasattr(model, 'n_estimators'):
            model_name = "Random Forest"
        elif hasattr(model, 'get_params') and 'iterations' in model.get_params():
            model_name = "CatBoost"
        elif hasattr(model, 'get_params') and 'n_estimators' in model.get_params():
            model_name = "XGBoost"
        
        return PredictionResponse(
            predicted_waiting_time_minutes=float(prediction),
            model_used=model_name
        )
    
    except Exception as e:
        logger.error(f"Prediction error: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"Error making prediction: {str(e)}"
        )

@app.get("/")
async def root():
    """Root endpoint with API information"""
    return {
        "message": "Hospital Scheduler ML API",
        "version": "1.0.0",
        "endpoints": {
            "health": "/healthz",
            "predict": "/predict",
            "docs": "/docs"
        },
        "model_loaded": model_loaded
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

