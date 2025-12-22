"""
Script to train the ML model and save it for the API
This should be run once to train and save the model
Uses shared ml_utils module
"""

import sys
from ml_utils import (
    load_and_preprocess_data,
    train_models,
    get_best_model,
    save_model,
    MODEL_PATH,
    FEATURE_COLUMNS_PATH
)

def main():
    """Main training function"""
    if len(sys.argv) < 2:
        print("Usage: python train_and_save_model.py <data_file_path>")
        print("Example: python train_and_save_model.py hospital_data.xlsx")
        sys.exit(1)
    
    data_file = sys.argv[1]
    
    try:
        # Load and preprocess data (returns train/test splits)
        X_train, X_test, y_train, y_test, feature_cols, required_cols = load_and_preprocess_data(data_file)
        
        # Train models
        models, mae_scores, r2_scores = train_models(X_train, y_train, X_test, y_test)
        
        # Get best model
        best_model, best_model_name = get_best_model(models, mae_scores)
        
        # Save model and feature columns
        print(f"\nSaving model to {MODEL_PATH}...")
        save_model(best_model, feature_cols, MODEL_PATH, FEATURE_COLUMNS_PATH)
        
        print("Model saved successfully!")
        print(f"   Model: {best_model_name}")
        print(f"   MAE: {mae_scores[best_model_name]:.2f} min")
        print(f"   R²: {r2_scores[best_model_name]:.3f}")
        print(f"   Features: {len(feature_cols)}")
        print(f"   Model file: {MODEL_PATH}")
        print(f"   Feature columns file: {FEATURE_COLUMNS_PATH}")
        
    except Exception as e:
        print(f"Error: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()

