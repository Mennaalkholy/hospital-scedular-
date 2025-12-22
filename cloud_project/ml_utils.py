"""
Shared Machine Learning Utilities
Used by both Streamlit app and FastAPI
"""

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor, StackingRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score
from xgboost import XGBRegressor
from catboost import CatBoostRegressor
import joblib
from pathlib import Path
from typing import Tuple, List, Dict, Optional

# Model directory
MODEL_DIR = Path("models")
MODEL_DIR.mkdir(exist_ok=True)
MODEL_PATH = MODEL_DIR / "best_model.pkl"
FEATURE_COLUMNS_PATH = MODEL_DIR / "feature_columns.pkl"


def convert_to_timedelta(series, col_name):
    """Convert a series to timedelta, handling various input formats"""
    try:
        # If already timedelta, return as is
        if pd.api.types.is_timedelta64_dtype(series):
            return series
        
        # If it's already datetime, extract time component
        if pd.api.types.is_datetime64_any_dtype(series):
            return pd.to_timedelta(series.dt.hour, unit='h') + \
                   pd.to_timedelta(series.dt.minute, unit='m') + \
                   pd.to_timedelta(series.dt.second, unit='s')
        
        # Try parsing as datetime first
        datetime_series = pd.to_datetime(series, errors='coerce')
        if datetime_series.notna().sum() > len(series) * 0.5:
            return pd.to_timedelta(datetime_series.dt.hour, unit='h') + \
                   pd.to_timedelta(datetime_series.dt.minute, unit='m') + \
                   pd.to_timedelta(datetime_series.dt.second, unit='s')
        
        # Try as time string
        series_str = series.astype(str)
        if series_str.str.contains(' ').any():
            time_parts = series_str.str.split().str[-1]
            if time_parts.str.match(r'\d{1,2}:\d{2}:\d{2}').any():
                result = pd.to_timedelta(time_parts, errors='coerce')
                if result.notna().sum() > 0:
                    return result
        
        result = pd.to_timedelta(series_str, errors='coerce')
        if result.notna().sum() > len(series) * 0.5:
            return result
        
        return pd.to_timedelta(series_str, errors='coerce')
        
    except Exception as e:
        print(f"Warning: Could not fully convert '{col_name}' column. Error: {str(e)}")
        return pd.to_timedelta(series.astype(str), errors='coerce')


def find_column(df, possible_names):
    """Find a column by trying multiple possible names"""
    for name in possible_names:
        if name in df.columns:
            return name
    return None


def load_and_preprocess_data(file_path: str, test_size: float = 0.2) -> Tuple[pd.DataFrame, pd.Series, List[str], Dict]:
    """
    Load and preprocess hospital data
    
    Args:
        file_path: Path to data file (Excel or CSV)
        test_size: Proportion of data for testing
    
    Returns:
        X_train, X_test, y_train, y_test, feature_cols, required_cols_dict
    """
    # Load data
    if file_path.endswith('.xlsx') or file_path.endswith('.xls'):
        df = pd.read_excel(file_path)
    else:
        df = pd.read_csv(file_path)
    
    # Find required columns
    required_cols = {
        'date': find_column(df, ['date', 'Date', 'DATE', 'appointment_date']),
        'entrytime': find_column(df, ['entrytime', 'Entry Time', 'entry_time', 'arrival_time']),
        'completiontime': find_column(df, ['completiontime', 'Completion Time', 'completion_time', 'end_time']),
        'postconsultationtime': find_column(df, ['postconsultationtime', 'Post Consultation Time', 'post_consultation_time']),
        'financialclass': find_column(df, ['financialclass', 'Financial Class', 'financial_class', 'insurance']),
        'doctortype': find_column(df, ['doctortype', 'Doctor Type', 'doctor_type', 'specialty'])
    }
    
    # Check for missing columns (postconsultationtime is optional)
    required_for_training = ['date', 'entrytime', 'completiontime', 'financialclass', 'doctortype']
    missing = [k for k in required_for_training if required_cols[k] is None]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")
    
    # Convert date column
    if df[required_cols['date']].dtype == 'object':
        df[required_cols['date']] = pd.to_datetime(df[required_cols['date']], errors='coerce')
    
    # Convert time columns
    df[required_cols['entrytime']] = convert_to_timedelta(df[required_cols['entrytime']], 'entrytime')
    df[required_cols['completiontime']] = convert_to_timedelta(df[required_cols['completiontime']], 'completiontime')
    # postconsultationtime is optional
    if required_cols['postconsultationtime']:
        df[required_cols['postconsultationtime']] = convert_to_timedelta(df[required_cols['postconsultationtime']], 'postconsultationtime')
    
    # Compute waiting time
    df['waiting_time'] = df[required_cols['completiontime']] - df[required_cols['entrytime']]
    df['waiting_minutes'] = df['waiting_time'].dt.total_seconds() / 60
    df['waiting_minutes'] = df['waiting_minutes'].round(0)
    
    # Remove invalid waiting times
    initial_count = len(df)
    df = df[df['waiting_minutes'].notna() & (df['waiting_minutes'] >= 0)]
    removed_count = initial_count - len(df)
    if removed_count > 0:
        print(f"Removed {removed_count} rows with invalid or negative waiting times.")
    
    # Extract features
    df['weekday'] = df[required_cols['date']].dt.weekday
    total_hours = df[required_cols['entrytime']].dt.total_seconds() / 3600
    df['entry_hour'] = (total_hours % 24).astype(int)
    
    # One-hot encode categorical features
    df_encoded = pd.get_dummies(df, columns=[required_cols['financialclass'], required_cols['doctortype']], drop_first=True)
    
    feature_cols = ['weekday', 'entry_hour'] + [col for col in df_encoded.columns if 'financialclass_' in col or 'doctortype_' in col]
    X = df_encoded[feature_cols]
    y = df_encoded['waiting_minutes']
    
    # Train-test split
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=test_size, random_state=42)
    
    return X_train, X_test, y_train, y_test, feature_cols, required_cols


def train_models(X_train, y_train, X_test, y_test) -> Tuple[Dict, Dict, Dict]:
    """
    Train all ML models and return results
    
    Returns:
        models_dict, mae_scores, r2_scores
    """
    models = {}
    mae_scores = {}
    r2_scores = {}
    
    # Random Forest
    rf_model = RandomForestRegressor(n_estimators=100, random_state=42)
    rf_model.fit(X_train, y_train)
    rf_pred = rf_model.predict(X_test)
    mae_scores["Random Forest"] = mean_absolute_error(y_test, rf_pred)
    r2_scores["Random Forest"] = r2_score(y_test, rf_pred)
    models["Random Forest"] = rf_model
    
    # XGBoost
    xgb_model = XGBRegressor(n_estimators=500, learning_rate=0.05, max_depth=6, 
                             subsample=0.8, colsample_bytree=0.8, random_state=42)
    xgb_model.fit(X_train, y_train)
    xgb_pred = xgb_model.predict(X_test)
    mae_scores["XGBoost"] = mean_absolute_error(y_test, xgb_pred)
    r2_scores["XGBoost"] = r2_score(y_test, xgb_pred)
    models["XGBoost"] = xgb_model
    
    # CatBoost
    cat_model = CatBoostRegressor(iterations=500, learning_rate=0.05, depth=6, random_seed=42, verbose=0)
    cat_model.fit(X_train, y_train)
    cat_pred = cat_model.predict(X_test)
    mae_scores["CatBoost"] = mean_absolute_error(y_test, cat_pred)
    r2_scores["CatBoost"] = r2_score(y_test, cat_pred)
    models["CatBoost"] = cat_model
    
    # Stacked Ensemble
    stack_model = StackingRegressor(
        estimators=[('rf', rf_model), ('xgb', xgb_model), ('cat', cat_model)],
        final_estimator=LinearRegression()
    )
    stack_model.fit(X_train, y_train)
    stack_pred = stack_model.predict(X_test)
    mae_scores["Stacked Ensemble"] = mean_absolute_error(y_test, stack_pred)
    r2_scores["Stacked Ensemble"] = r2_score(y_test, stack_pred)
    models["Stacked Ensemble"] = stack_model
    
    return models, mae_scores, r2_scores


def get_best_model(models: Dict, mae_scores: Dict) -> Tuple:
    """Get the best model based on lowest MAE"""
    best_model_name = min(mae_scores.keys(), key=lambda x: mae_scores[x])
    best_model = models[best_model_name]
    return best_model, best_model_name


def save_model(model, feature_columns: List[str], model_path: Path = MODEL_PATH, 
               feature_path: Path = FEATURE_COLUMNS_PATH):
    """Save model and feature columns to disk"""
    joblib.dump(model, model_path)
    joblib.dump(feature_columns, feature_path)
    print(f"Model saved to {model_path}")
    print(f"Feature columns saved to {feature_path}")


def load_model(model_path: Path = MODEL_PATH, 
               feature_path: Path = FEATURE_COLUMNS_PATH):
    """Load model and feature columns from disk"""
    try:
        if model_path.exists() and feature_path.exists():
            model = joblib.load(model_path)
            feature_columns = joblib.load(feature_path)
            return model, feature_columns
        else:
            return None, None
    except Exception as e:
        print(f"Error loading model: {str(e)}")
        return None, None


def prepare_features_for_prediction(weekday: int, entry_hour: int, 
                                   financialclass: Optional[str] = None,
                                   doctortype: Optional[str] = None,
                                   feature_columns: List[str] = None) -> pd.DataFrame:
    """
    Prepare feature vector for prediction
    
    Args:
        weekday: 0-6 (Monday-Sunday)
        entry_hour: 0-23
        financialclass: Optional financial class category
        doctortype: Optional doctor type category
        feature_columns: List of feature column names from training
    
    Returns:
        DataFrame with features ready for prediction
    """
    if feature_columns is None:
        raise ValueError("feature_columns must be provided")
    
    # Start with base features
    features = {
        'weekday': weekday,
        'entry_hour': entry_hour
    }
    
    # Initialize all one-hot encoded columns to 0
    for col in feature_columns:
        if col not in ['weekday', 'entry_hour']:
            features[col] = 0
    
    # Set the appropriate one-hot encoded column to 1 if provided
    if financialclass:
        financial_col = f"financialclass_{financialclass}"
        if financial_col in feature_columns:
            features[financial_col] = 1
    
    if doctortype:
        doctor_col = f"doctortype_{doctortype}"
        if doctor_col in feature_columns:
            features[doctor_col] = 1
    
    # Create DataFrame with correct column order
    df = pd.DataFrame([features])
    
    # Ensure all feature columns are present
    for col in feature_columns:
        if col not in df.columns:
            df[col] = 0
    
    # Reorder columns to match training data
    df = df[feature_columns]
    
    return df

