# 🏥 AI-Powered Hospital Scheduler

A modern web application that uses machine learning to predict patient waiting times and optimize hospital scheduling.

## ✨ Features

- **Multiple ML Models**: Compares Random Forest, XGBoost, CatBoost, and Stacked Ensemble models
- **Interactive Visualizations**: Beautiful heatmaps and charts showing predicted waiting times
- **Staffing Recommendations**: Automated suggestions for optimal staffing based on predicted demand
- **Real-time Predictions**: Generate predictions for future time slots
- **Modern Web UI**: Clean, responsive interface built with Streamlit

## 🚀 Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Run the Application

```bash
streamlit run hospital_schedular_app.py
```

The application will automatically open in your web browser at `http://localhost:8501`

## 📋 Dataset Format

Your Excel file should contain the following columns:

- **date**: Date of the appointment
- **entrytime**: Time when patient entered (HH:MM:SS format)
- **completiontime**: Time when consultation completed (HH:MM:SS format)
- **postconsultationtime**: Time after consultation (HH:MM:SS format)
- **financialclass**: Financial class category
- **doctortype**: Type of doctor

## 🎯 How to Use

1. **Upload Dataset**: Click "Browse files" and select your hospital scheduling Excel file
2. **View Data**: Preview your dataset and check data statistics
3. **Train Models**: The app automatically trains 4 different ML models and compares their performance
4. **View Predictions**: Explore the interactive heatmap showing predicted waiting times
5. **Get Recommendations**: Review staffing suggestions based on predicted high-demand periods
6. **Export Results**: Download predictions and recommendations as CSV files

## ⚙️ Configuration

Use the sidebar to adjust:
- **Waiting Time Threshold**: Set the threshold for flagging high-wait periods (default: 45 minutes)
- **Test Size**: Adjust the train-test split ratio (default: 0.2)

## 📊 Model Performance

The application automatically:
- Trains multiple machine learning models
- Compares performance using MAE (Mean Absolute Error) and R² scores
- Selects the best-performing model for predictions
- Displays visual comparisons of all models

## 🛠️ Technologies Used

- **Streamlit**: Web framework
- **Scikit-learn**: Machine learning models
- **XGBoost**: Gradient boosting
- **CatBoost**: Gradient boosting
- **Plotly**: Interactive visualizations
- **Pandas**: Data processing

## 📝 License

This project is open source and available for use.




