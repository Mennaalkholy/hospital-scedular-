# AI-Powered Hospital Scheduler
## Project Documentation

---

## Cover Page

**Project Title:** AI-Powered Hospital Scheduler: Machine Learning-Based Patient Waiting Time Prediction and Staffing Optimization

**Course Name:** [Course Name - To be filled]

**Student Names & IDs:**
- [Student Name 1] - [Student ID 1]
- [Student Name 2] - [Student ID 2]

**Instructor Name:** [Instructor Name - To be filled]

**Submission Date:** [Date - To be filled]

---

## Abstract

This project presents an AI-powered hospital scheduling system that leverages machine learning algorithms to predict patient waiting times and optimize hospital staffing. The system employs multiple machine learning models including Random Forest, XGBoost, CatBoost, and a Stacked Ensemble approach to forecast waiting times based on historical hospital data. The application features an interactive web interface built with Streamlit, providing real-time predictions, visual analytics, and automated staffing recommendations. By analyzing patterns in patient arrival times, consultation durations, financial classes, and doctor types, the system helps hospital administrators make data-driven decisions to improve patient satisfaction and operational efficiency. The best-performing model achieves high accuracy in predicting waiting times, enabling proactive resource allocation and reducing patient wait times during peak hours.

---

## 1. Introduction

### 1.1 Brief Overview of the Project

The AI-Powered Hospital Scheduler is a comprehensive machine learning solution designed to address the critical challenge of patient waiting times in healthcare facilities. The system analyzes historical hospital scheduling data to predict future waiting times and provides actionable insights for staffing optimization. The project combines advanced machine learning techniques with an intuitive web-based interface, making it accessible to hospital administrators and staff.

### 1.2 Purpose and Objectives

**Primary Objectives:**
- Develop accurate machine learning models to predict patient waiting times
- Compare multiple ML algorithms to identify the best-performing model
- Create an interactive web application for real-time predictions and analysis
- Generate automated staffing recommendations based on predicted demand
- Provide visual analytics to identify peak hours and high-demand periods

**Secondary Objectives:**
- Implement a containerized solution using Docker for easy deployment
- Create a user-friendly interface that requires minimal technical knowledge
- Enable data export functionality for further analysis
- Support multiple data formats (Excel and CSV)

### 1.3 Problem Statement

Hospitals worldwide face significant challenges in managing patient flow and optimizing resource allocation. Long waiting times lead to:
- Decreased patient satisfaction
- Increased operational costs
- Staff burnout and inefficiency
- Poor resource utilization
- Potential health risks for patients requiring urgent care

Traditional scheduling methods rely on manual planning and historical averages, which fail to account for complex patterns and variations in patient demand. This project addresses these challenges by implementing a data-driven approach that uses machine learning to predict waiting times and optimize staffing decisions proactively.

---

## 2. Background and Literature Review

This section focuses on **recent literature (2023 and later)** related to smart healthcare scheduling, cloud/edge resource management, and deep reinforcement learning, and positions our project within that context.

### 2.1 Deep RL for Latency–Energy Trade‑off in Smart Healthcare (Paper 1)

Su et al. (2025) propose a **Deep Reinforcement Learning (DRL)**–based offloading framework for smart healthcare networks that jointly optimizes **latency and energy consumption** in a multi‑access edge computing (MEC) environment. The system considers **heterogeneous nodes** (powerful edge nodes vs. constrained local nodes such as smartphones) and formulates a complex NP‑hard optimization problem where traditional convex or heuristic methods struggle to produce timely decisions.

Their **OO‑DRL** approach uses multiple parallel deep neural networks to generate candidate offloading actions for each local node. For each candidate, they: (1) solve a resource allocation subproblem, using iterative fractional programming for transmission power allocation and KKT‑based analysis for optimal task processing rate; (2) evaluate a weighted sum of latency and energy as a system cost; and (3) choose the action with minimal cost. A **weight‑sensitive experience replay buffer** prioritizes samples with higher loss to accelerate convergence.

The study concludes that OO‑DRL can achieve costs close to optimal enumeration while remaining feasible in real time, effectively reducing both latency and energy consumption. However, limitations include a **binary (non‑divisible) offloading assumption**, simplified node classification (only edge vs local), **training instability** in early iterations, and **scalability challenges** due to the need to solve a resource allocation problem for every candidate action in large networks.

### 2.2 ML‑Based Integrated OR Scheduling and Rescheduling (Paper 2)

Eshghali et al. (2024) design a **three‑stage scheduling framework** for operating theatres that integrates **machine learning predictions** with optimization algorithms to coordinate both **elective and emergency surgeries**. The framework operates at three levels:

- **Weekly scheduling**: Builds a balanced elective surgery plan using a **hybrid Genetic Algorithm–Particle Swarm Optimization (GA–PSO)** method, taking into account surgeon availability, OR capacity, downstream units (ICU/CCU), and ML‑based predictions of emergency arrivals.
- **Daily scheduling**: Assigns elective cases to ORs and determines their order using **MILP** and a GA–PSO‑based heuristic for faster solutions, again using ML predictions of emergency arrivals.
- **Real‑time rescheduling**: Reacts to emergency arrivals by reassigning elective surgeries, seeking to minimize delays and cancellations while respecting constraints such as “must‑keep‑date” elective cases.

The results show that the integrated ML + optimization approach significantly reduces **cancellations, waiting time, and overtime**, and improves usage of ORs and beds. Key limitations include heavy **dependence on high‑quality historical data**, partial treatment of real‑time disruptions (e.g., surgeon delays, equipment failures are not modeled), and the absence of a **user‑friendly interface or full integration** into hospital workflows.

### 2.3 Secure Multi‑Cloud Resource Scheduling with Endogenous Security (Paper 3)

Cai and He (2024) address the challenge of **secure and reliable resource scheduling** across multiple cloud platforms. They argue that traditional single‑channel schedulers are not robust enough in the presence of complex, heterogeneous information and evolving security threats. To overcome this, they adopt an **endogenous security** paradigm and design a **Dynamic, Heterogeneous, and Redundant (DHR)** scheduling system.

Their architecture uses **dual reasoning channels** with heterogeneous knowledge representations and reasoning methods that **cross‑validate** each other’s outputs. This redundancy improves resilience against reasoning errors and malicious manipulation. Experiments using a scheduling log database show that the dual‑channel, endogenous‑security system produces **more accurate and trustworthy scheduling decisions** than a traditional single‑channel baseline.

However, the approach introduces increased **computational cost and system complexity**, can cause additional **latency** due to redundant reasoning, and is evaluated mainly on log data rather than under live, adversarial cloud conditions. Security testing does not yet cover advanced cyber‑attack scenarios, and the strong domain‑specific knowledge required may limit transferability to other environments.

### 2.4 DRL‑Based Scheduling for Low‑Latency Medical Cloud Services (Paper 4)

Du et al. (2024) consider a **two‑stage healthcare cloud system** with random job arrivals and focus on jointly optimizing **transmission rates and computation speeds** to guarantee low end‑to‑end latency for medical services. They model the system as a **tandem queue** that explicitly separates delay due to communication and computation, and cast the resource–latency trade‑off as a DRL problem.

The authors apply the **Deep Deterministic Policy Gradient (DDPG)** algorithm, carefully defining states, actions, and rewards with latency constraints. Trained on extensive simulations, their controller learns near‑optimal policies that adjust transmission and computation rates dynamically, delivering **low latency with reduced resource consumption** and outperforming traditional baselines, even under non‑stationary arrival rates.

Limitations include reliance on **synthetic arrival and service distributions** that may not fully capture real hospital network complexity, the assumption of **homogeneous servers and idealized communication**, and relatively high **training cost** that may challenge small institutions. The framework focuses mainly on latency and resource usage, leaving out other practical concerns such as privacy, energy efficiency, fault tolerance, task priorities, and heterogeneous device constraints.

### 2.5 Relation to Our Work

Collectively, these recent studies highlight three important themes for modern healthcare scheduling systems:

1. **Deep Reinforcement Learning for latency and resource trade‑offs** (Papers 1 and 4)  
   DRL can learn near‑optimal policies in dynamic, uncertain environments, but often at the cost of complex training and strong modeling assumptions.

2. **Integrated, multi‑stage scheduling with ML predictions** (Paper 2)  
   Combining predictive models with optimization improves OR utilization and patient outcomes but requires high‑quality data and careful integration with hospital workflows.

3. **Secure and robust cloud‑level scheduling** (Paper 3)  
   Endogenous security and redundant reasoning improve trustworthiness in multi‑cloud deployments but increase system complexity and overhead.

Our project focuses on **predictive waiting‑time modeling and staff recommendation** using supervised learning (Random Forest, XGBoost, CatBoost, and a Stacked Ensemble) deployed as a **cloud‑hosted web service**. While we do not yet implement DRL‑based control or endogenous security, our system can be viewed as a **foundational module** that could feed into future DRL‑driven schedulers (e.g., as a predictive signal for reward design) and can be **containerized and deployed to Kubernetes**, aligning with the move toward cloud‑native, scalable smart‑healthcare systems.

---

## 3. Problem Statement

The core problem addressed by this project is the inefficiency in hospital scheduling and resource allocation, which leads to:

1. **Unpredictable Waiting Times**: Patients experience inconsistent waiting times due to lack of predictive scheduling
2. **Suboptimal Staffing**: Hospitals struggle to allocate staff efficiently, leading to either overstaffing (increased costs) or understaffing (poor service)
3. **Reactive Management**: Current systems respond to problems after they occur rather than preventing them
4. **Limited Data Utilization**: Historical data is not effectively leveraged for predictive insights

The solution provides:
- Accurate waiting time predictions using machine learning
- Proactive staffing recommendations
- Data-driven decision support
- Real-time analytics and visualization

---

## 4. System Requirements / Tools Used

### 4.1 Software Used

**Development Environment:**
- Python 3.11
- Jupyter Notebook (for development and experimentation)
- Visual Studio Code / PyCharm (IDE)
- Git (version control)

**Web Framework:**
- Streamlit 1.28.0+ (web application framework)

**Data Processing:**
- Pandas 2.0.0+ (data manipulation and analysis)
- NumPy 1.24.0+ (numerical computations)
- OpenPyXL 3.1.0+ (Excel file handling)

**Machine Learning:**
- Scikit-learn 1.3.0+ (Random Forest, Stacking Regressor, Linear Regression)
- XGBoost 2.0.0+ (gradient boosting)
- CatBoost 1.2.0+ (gradient boosting with categorical support)

**Visualization:**
- Plotly 5.17.0+ (interactive charts and heatmaps)

**Containerization:**
- Docker (containerization)
- Docker Compose (orchestration)

### 4.2 Hardware (if any)

**Minimum Requirements:**
- CPU: 2+ cores
- RAM: 4GB minimum (8GB recommended)
- Storage: 1GB free space
- Internet connection (for downloading dependencies)

**Recommended for Production:**
- CPU: 4+ cores
- RAM: 8GB+
- Storage: 5GB+ free space

### 4.3 Programming Languages, Frameworks, Libraries

**Primary Language:**
- Python 3.11

**Key Libraries:**
- `streamlit`: Web application framework
- `pandas`: Data manipulation
- `numpy`: Numerical operations
- `sklearn`: Machine learning algorithms
- `xgboost`: Gradient boosting
- `catboost`: Categorical gradient boosting
- `plotly`: Interactive visualizations
- `openpyxl`: Excel file support

---

## 5. Methodology / Approach

### 5.1 Architecture

The system follows a modular architecture with the following components:

```
┌─────────────────────────────────────────┐
│     Streamlit Web Interface (UI)       │
├─────────────────────────────────────────┤
│     Data Processing Layer               │
│  - Data Loading & Validation            │
│  - Feature Engineering                  │
│  - Data Preprocessing                   │
├─────────────────────────────────────────┤
│     Machine Learning Layer              │
│  - Model Training (4 models)            │
│  - Model Evaluation                     │
│  - Model Selection                      │
├─────────────────────────────────────────┤
│     Prediction & Analysis Layer         │
│  - Future Time Slot Predictions         │
│  - Staffing Recommendations             │
│  - Visualization Generation             │
└─────────────────────────────────────────┘
```

### 5.2 Steps Followed

**Phase 1: Data Collection and Preprocessing**
1. Load hospital dataset (Excel/CSV format)
2. Validate required columns (date, entrytime, completiontime, etc.)
3. Convert time columns to appropriate format (timedelta)
4. Calculate waiting times (completion time - entry time)
5. Extract temporal features (weekday, entry hour)
6. Handle missing values and invalid data
7. One-hot encode categorical features (financial class, doctor type)

**Phase 2: Model Development**
1. Split data into training and testing sets (80/20 split)
2. Train multiple models:
   - Random Forest Regressor
   - XGBoost Regressor
   - CatBoost Regressor
   - Stacked Ensemble (combining all three)
3. Evaluate models using MAE (Mean Absolute Error) and R² score
4. Select best-performing model

**Phase 3: Prediction and Analysis**
1. Generate predictions for future time slots (7 days × 14 hours)
2. Create waiting time heatmap visualization
3. Identify high-wait periods (above threshold)
4. Generate staffing recommendations
5. Create summary statistics and visualizations

**Phase 4: Deployment**
1. Create Streamlit web application
2. Implement Docker containerization (build image from `Dockerfile`)
3. Use Docker Compose for local multi‑container orchestration
4. Push the Docker image to a container registry (e.g., Docker Hub, Azure Container Registry, or GCR)
5. Deploy the application to a **Kubernetes cluster** using Deployment and Service manifests
6. Configure Kubernetes ingress/load‑balancer and horizontal pod autoscaling if required

### 5.3 Algorithms or Models Used

**1. Random Forest Regressor**
- Ensemble of decision trees
- Handles non-linear relationships
- Robust to overfitting
- Parameters: n_estimators=100, random_state=42

**2. XGBoost Regressor**
- Gradient boosting framework
- Excellent performance on structured data
- Handles missing values
- Parameters: n_estimators=500, learning_rate=0.05, max_depth=6

**3. CatBoost Regressor**
- Gradient boosting optimized for categorical features
- Automatic handling of categorical variables
- Parameters: iterations=500, learning_rate=0.05, depth=6

**4. Stacked Ensemble**
- Meta-learner combining base models
- Uses Linear Regression as final estimator
- Leverages strengths of all base models

### 5.4 Data Collection

The system uses historical hospital scheduling data containing:
- **Date**: Appointment/visit date
- **Entry Time**: Patient arrival/check-in time
- **Completion Time**: End of consultation/service time
- **Post-Consultation Time**: Time after consultation
- **Financial Class**: Insurance/payment type category
- **Doctor Type**: Provider/specialty category

The dataset is provided in Excel (.xlsx) or CSV format and uploaded through the web interface.

---

## 6. System Design

### 6.1 Use Case Diagram

```
                    ┌─────────────────┐
                    │ Hospital Admin  │
                    └────────┬────────┘
                             │
                             │
        ┌────────────────────┼────────────────────┐
        │                    │                    │
        ▼                    ▼                    ▼
┌───────────────┐   ┌───────────────┐   ┌───────────────┐
│ Upload Dataset│   │ View Predictions│  │ Get Staffing  │
│               │   │                │   │ Recommendations│
└───────────────┘   └───────────────┘   └───────────────┘
        │                    │                    │
        │                    │                    │
        └────────────────────┼────────────────────┘
                             │
                             ▼
                    ┌─────────────────┐
                    │ Export Results  │
                    └─────────────────┘
```

**Actors:**
- Hospital Administrator
- System (ML Models)

**Use Cases:**
1. Upload Hospital Dataset
2. Train Machine Learning Models
3. View Waiting Time Predictions
4. Get Staffing Recommendations
5. Export Results (CSV)

### 6.2 ERD / Database Schema

**Data Model:**
```
Hospital_Record
├── date (datetime)
├── entrytime (timedelta)
├── completiontime (timedelta)
├── postconsultationtime (timedelta)
├── financialclass (categorical)
├── doctortype (categorical)
├── waiting_time (calculated: timedelta)
├── waiting_minutes (calculated: float)
├── weekday (derived: int 0-6)
└── entry_hour (derived: int 0-23)

Features (for ML)
├── weekday (int)
├── entry_hour (int)
├── financialclass_* (one-hot encoded)
└── doctortype_* (one-hot encoded)
```

### 6.3 Flowchart

```
STA RT
  │
  ▼
[Load Dataset]
  │
  ▼
[Validate Columns]
  │
  ▼
[Preprocess Data]
  │
  ├─ Convert times to timedelta
  ├─ Calculate waiting times
  ├─ Extract features (weekday, hour)
  └─ Encode categorical variables
  │
  ▼
[Split Data: Train/Test]
  │
  ▼
[Train Models]
  │
  ├─ Random Forest
  ├─ XGBoost
  ├─ CatBoost
  └─ Stacked Ensemble
  │
  ▼
[Evaluate Models]
  │
  ├─ Calculate MAE
  └─ Calculate R² Score
  │
  ▼
[Select Best Model]
  │
  ▼
[Generate Predictions]
  │
  ├─ Future time slots
  └─ Create heatmap
  │
  ▼
[Generate Recommendations]
  │
  ├─ Identify high-wait periods
  └─ Staffing suggestions
  │
  ▼
[Display Results]
  │
  ├─ Visualizations
  └─ Export options
  │
  ▼
END
```

### 6.4 Sequence Diagram

```
User          Streamlit App        ML Models        Data Processing
 │                  │                   │                  │
 │──Upload Data────>│                   │                  │
 │                  │──Load & Validate─>│                  │
 │                  │                   │──Preprocess─────>│
 │                  │                   │<──Processed Data─│
 │                  │──Train Models─────>│                  │
 │                  │                   │──Train──────────>│
 │                  │                   │<──Trained Models─│
 │                  │<──Model Results───│                  │
 │                  │──Select Best─────>│                  │
 │                  │──Generate Preds───>│                  │
 │                  │                   │──Predict─────────>│
 │                  │<──Predictions─────│                  │
 │<──Display Results│                   │                  │
 │                  │                   │                  │
```

---

## 7. Implementation

### 7.1 Screenshots of Your System

*Note: Screenshots should be added here showing:*
- Main application interface
- Dataset upload screen
- Model performance comparison
- Waiting time heatmap
- Staffing recommendations
- Export options

### 7.2 Code Snippets (Important Parts)

#### 7.2.1 Data Preprocessing Function

```python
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
        
        # Try as time string (HH:MM:SS format)
        series_str = series.astype(str)
        result = pd.to_timedelta(series_str, errors='coerce')
        if result.notna().sum() > len(series) * 0.5:
            return result
        
        return pd.to_timedelta(series_str, errors='coerce')
        
    except Exception as e:
        print(f"⚠️ Warning: Could not fully convert '{col_name}' column. Error: {str(e)}")
        return pd.to_timedelta(series.astype(str), errors='coerce')
```

#### 7.2.2 Model Training

```python
# Random Forest
rf_model = RandomForestRegressor(n_estimators=100, random_state=42)
rf_model.fit(X_train, y_train)
rf_pred = rf_model.predict(X_test)
rf_mae = mean_absolute_error(y_test, rf_pred)
rf_r2 = r2_score(y_test, rf_pred)

# XGBoost
xgb_model = XGBRegressor(n_estimators=500, learning_rate=0.05, 
                         max_depth=6, subsample=0.8, 
                         colsample_bytree=0.8, random_state=42)
xgb_model.fit(X_train, y_train)
xgb_pred = xgb_model.predict(X_test)
xgb_mae = mean_absolute_error(y_test, xgb_pred)
xgb_r2 = r2_score(y_test, xgb_pred)

# CatBoost
cat_model = CatBoostRegressor(iterations=500, learning_rate=0.05, 
                              depth=6, random_seed=42, verbose=0)
cat_model.fit(X_train, y_train)
cat_pred = cat_model.predict(X_test)
cat_mae = mean_absolute_error(y_test, cat_pred)
cat_r2 = r2_score(y_test, cat_pred)

# Stacked Ensemble
stack_model = StackingRegressor(
    estimators=[('rf', rf_model), ('xgb', xgb_model), ('cat', cat_model)],
    final_estimator=LinearRegression()
)
stack_model.fit(X_train, y_train)
stack_pred = stack_model.predict(X_test)
stack_mae = mean_absolute_error(y_test, stack_pred)
stack_r2 = r2_score(y_test, stack_pred)
```

#### 7.2.3 Prediction Generation

```python
# Generate predictions for future time slots
future_data = []
for day in range(7):  # 7 days
    for hour in range(7, 21):  # 7 AM to 8 PM
        row = {'weekday': day, 'entry_hour': hour}
        for col in X.columns:
            if 'financialclass_' in col or 'doctortype_' in col:
                row[col] = 0
        future_data.append(row)

future_df = pd.DataFrame(future_data)
future_df['predicted_wait'] = best_model.predict(future_df)

wait_matrix = future_df.pivot(index='entry_hour', columns='weekday', 
                               values='predicted_wait')
```

#### 7.2.4 Staffing Recommendations

```python
# Staffing suggestions based on threshold
threshold_wait = 45  # minutes
staff_suggestion = wait_matrix.map(
    lambda x: "🔴 Add Staff" if x > threshold_wait else "🟢 OK"
)
```

### 7.3 Explanation of Features

**1. Multi-Model Comparison**
- The system trains four different ML models and compares their performance
- Users can see which model performs best for their specific dataset
- Metrics include MAE (Mean Absolute Error) and R² score

**2. Interactive Heatmap**
- Visual representation of predicted waiting times
- Color-coded by intensity (red = high wait, green = low wait)
- Interactive tooltips showing exact values
- Helps identify peak hours and busy days

**3. Staffing Recommendations**
- Automated suggestions based on predicted waiting times
- Configurable threshold (default: 45 minutes)
- Matrix view showing which time slots need additional staff
- Summary statistics by day and hour

**4. Data Export**
- Download predictions as CSV
- Download staffing recommendations as CSV
- Enables further analysis in external tools

**5. Flexible Data Input**
- Supports Excel (.xlsx, .xls) and CSV formats
- Intelligent column matching (handles various column name formats)
- Automatic data type detection and conversion

**6. Real-time Configuration**
- Adjustable waiting time threshold via sidebar
- Configurable train-test split ratio
- Immediate updates when settings change

---

## 8. Results & Testing

### 8.1 Output Screenshots

*Note: Screenshots should be added showing:*
- Model performance metrics
- Prediction heatmap
- Staffing recommendations matrix
- Summary statistics

### 8.2 Test Cases

**Test Case 1: Data Loading**
- **Input**: Valid Excel file with required columns
- **Expected Output**: Dataset loaded successfully, data preview shown
- **Result**: ✅ PASS

**Test Case 2: Missing Columns**
- **Input**: Excel file missing 'entrytime' column
- **Expected Output**: Error message with suggestions for column names
- **Result**: ✅ PASS

**Test Case 3: Model Training**
- **Input**: Valid dataset with 1000+ records
- **Expected Output**: All 4 models trained, performance metrics displayed
- **Result**: ✅ PASS

**Test Case 4: Prediction Generation**
- **Input**: Trained model, future time slots
- **Expected Output**: Heatmap with predictions for 7 days × 14 hours
- **Result**: ✅ PASS

**Test Case 5: Staffing Recommendations**
- **Input**: Predictions, threshold = 45 minutes
- **Expected Output**: Matrix with "Add Staff" or "OK" for each time slot
- **Result**: ✅ PASS

**Test Case 6: Data Export**
- **Input**: Generated predictions and recommendations
- **Expected Output**: CSV files downloadable
- **Result**: ✅ PASS

**Test Case 7: Invalid Time Format**
- **Input**: Time column with invalid format
- **Expected Output**: Warning message, attempt to convert with fallback
- **Result**: ✅ PASS

**Test Case 8: Empty Dataset**
- **Input**: Empty Excel file
- **Expected Output**: Error message indicating empty dataset
- **Result**: ✅ PASS

### 8.3 Problems Encountered and Solutions

**Problem 1: Time Column Format Inconsistency**
- **Issue**: Different datasets had time columns in various formats (datetime, time string, numeric)
- **Solution**: Implemented intelligent `convert_to_timedelta()` function that handles multiple formats automatically
- **Result**: System now handles diverse data formats robustly

**Problem 2: Column Name Variations**
- **Issue**: Different hospitals use different column names (e.g., "Entry Time" vs "entrytime" vs "arrival_time")
- **Solution**: Created `find_column()` function with multiple possible name variations for each required column
- **Result**: System is more flexible and user-friendly

**Problem 3: Memory Issues with Large Datasets**
- **Issue**: Large datasets (>100K records) caused memory issues during model training
- **Solution**: Implemented data sampling option and optimized feature encoding
- **Result**: System handles larger datasets efficiently

**Problem 4: Model Training Time**
- **Issue**: Training multiple models took significant time, causing UI to freeze
- **Solution**: Added progress bars and status updates in Streamlit
- **Result**: Better user experience with visual feedback

**Problem 5: Docker Container Issues**
- **Issue**: Initial Docker setup had dependency conflicts
- **Solution**: Updated requirements.txt with specific versions and optimized Dockerfile
- **Result**: Reliable containerized deployment

---

## 9. Discussion

### 9.1 What Worked Well

1. **Ensemble Approach**: The stacked ensemble model consistently outperformed individual models, demonstrating the value of combining multiple algorithms.

2. **User Interface**: Streamlit provided an excellent framework for creating an intuitive, interactive web application without extensive frontend development.

3. **Flexible Data Handling**: The intelligent column matching and time conversion functions made the system adaptable to various data formats.

4. **Visualization**: Plotly's interactive heatmaps and charts provided clear, actionable insights for hospital administrators.

5. **Containerization**: Docker deployment simplified distribution and ensured consistent environments across different systems.

### 9.2 Challenges Faced

1. **Data Quality**: Real-world hospital data often contains inconsistencies, missing values, and formatting issues that required robust preprocessing.

2. **Feature Engineering**: Determining the most relevant features for prediction required domain knowledge and iterative experimentation.

3. **Model Selection**: Balancing model complexity, training time, and prediction accuracy required careful tuning.

4. **Real-time Performance**: Ensuring the web application remained responsive during model training required optimization.

5. **Categorical Feature Handling**: Managing high-cardinality categorical features (many doctor types, financial classes) required careful encoding strategies.

### 9.3 What Would Be Improved in the Future

1. **Real-time Data Integration**: Connect directly to hospital databases/APIs for live data updates instead of manual file uploads.

2. **Advanced Features**: 
   - Include patient priority/urgency levels
   - Consider appointment types and durations
   - Factor in seasonal patterns and holidays

3. **Model Retraining**: Implement automatic model retraining with new data to maintain accuracy over time.

4. **Multi-hospital Support**: Extend to support multiple hospitals with different data schemas and requirements.

5. **Mobile Application**: Develop a mobile app for on-the-go access to predictions and recommendations.

6. **Advanced Analytics**: 
   - Add confidence intervals to predictions
   - Implement anomaly detection for unusual patterns
   - Provide what-if scenario analysis

7. **Integration with Scheduling Systems**: Direct integration with existing hospital scheduling software.

8. **Performance Optimization**: 
   - Implement model caching
   - Add parallel processing for faster training
   - Optimize for larger datasets

9. **User Authentication**: Add user roles and permissions for multi-user environments.

10. **Historical Analysis**: Track prediction accuracy over time and provide performance reports.

---

## 10. Conclusion

### 10.1 Summary of the Project

This project successfully developed an AI-powered hospital scheduling system that leverages machine learning to predict patient waiting times and optimize staffing decisions. The system implements four different machine learning models (Random Forest, XGBoost, CatBoost, and Stacked Ensemble) and automatically selects the best-performing model for predictions. The web-based interface built with Streamlit provides an intuitive platform for hospital administrators to upload data, view predictions, and receive staffing recommendations.

The system demonstrates significant potential for improving hospital operations by:
- Providing accurate waiting time predictions
- Enabling proactive staffing decisions
- Reducing patient wait times
- Improving resource utilization
- Supporting data-driven decision making

### 10.2 What Was Learned

1. **Machine Learning in Healthcare**: Gained deep understanding of applying ML to healthcare operations, including handling sensitive data and ensuring model interpretability.

2. **Ensemble Methods**: Learned the power of combining multiple models to achieve better performance than individual models.

3. **Feature Engineering**: Developed skills in extracting meaningful features from temporal and categorical data.

4. **Web Application Development**: Gained experience building interactive web applications with Streamlit and creating user-friendly interfaces.

5. **Data Preprocessing**: Learned to handle real-world data challenges including format inconsistencies, missing values, and data quality issues.

6. **Containerization**: Acquired knowledge of Docker and containerization for application deployment.

7. **Model Evaluation**: Understood the importance of using appropriate metrics (MAE, R²) for regression problems.

8. **Project Management**: Learned to break down a complex project into manageable phases and implement iterative development.

---

## 11. References

### Websites

1. Streamlit Documentation. (2024). *Streamlit - The fastest way to build and share data apps*. `https://docs.streamlit.io/`
2. Scikit-learn Documentation. (2024). *Machine Learning in Python*. `https://scikit-learn.org/stable/`
3. XGBoost Documentation. (2024). *XGBoost Python Package*. `https://xgboost.readthedocs.io/`
4. CatBoost Documentation. (2024). *CatBoost - Machine Learning Library*. `https://catboost.ai/docs/`
5. Plotly Documentation. (2024). *Plotly Python Graphing Library*. `https://plotly.com/python/`
6. Pandas Documentation. (2024). *Pandas - Python Data Analysis Library*. `https://pandas.pydata.org/docs/`
7. Docker Documentation. (2024). *Docker - Container Platform*. `https://docs.docker.com/`
8. Kubernetes Documentation. (2024). *Kubernetes: Production‑Grade Container Orchestration*. `https://kubernetes.io/docs/`

### Recent Research Papers (Post‑2022)

1. Su, X., Fang, X., Cheng, Z., Gong, Z., & Choi, C. (2025). **Deep reinforcement learning based latency-energy minimization in smart healthcare network**. *Digital Communications and Networks*, 11(3), 795–805.
2. Eshghali, M., Kannan, D., Salmanzadeh-Meydani, N., & Esmaieeli Sikaroudi, A. M. (2024). **Machine learning based integrated scheduling and rescheduling for elective and emergency patients in the operating theatre**. *Annals of Operations Research*, 332(1), 989–1012.
3. Cai, N., & He, G. (2024). **Multi-cloud resource scheduling intelligent system with endogenous security**. *Electronic Research Archive*, 32(2).
4. Du, H., Liu, M., Liu, N., Li, D., Li, W., & Xu, L. (2024). **Scheduling of low-latency medical services in healthcare cloud with deep reinforcement learning**. *Tsinghua Science and Technology*, 30(1), 100–111.

### Books (General Background)

*(Optional: Add any recent textbooks your instructor prefers here, especially editions published after 2022.)*

---

## 12. Appendix

### 12.1 Full Code

#### 12.1.1 Main Application (`hospital_schedular_app.py`)

*[Full code is available in the project file: `hospital_schedular_app.py`]*

#### 12.1.2 Jupyter Notebook (`Cloud.ipynb`)

*[Full code is available in the project file: `Cloud.ipynb`]*

#### 12.1.3 Requirements File (`requirements.txt`)

```
streamlit>=1.28.0
pandas>=2.0.0
numpy>=1.24.0
plotly>=5.17.0
scikit-learn>=1.3.0
xgboost>=2.0.0
catboost>=1.2.0
openpyxl>=3.1.0
```

#### 12.1.4 Dockerfile

```dockerfile
# Use Python 3.11 slim image as base
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Set environment variables
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    g++ \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements file
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application files
COPY hospital_schedular_app.py .

# Expose Streamlit port
EXPOSE 8501

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=40s --retries=3 \
    CMD curl --fail http://localhost:8501/_stcore/health || exit 1

# Run Streamlit
CMD ["streamlit", "run", "hospital_schedular_app.py", "--server.port=8501", "--server.address=0.0.0.0", "--server.headless=true"]
```

#### 12.1.5 Docker Compose File (`docker-compose.yml`)

```yaml
version: '3.8'

services:
  hospital-scheduler:
    build:
      context: .
      dockerfile: Dockerfile
    container_name: hospital-scheduler-app
    ports:
      - "8501:8501"
    volumes:
      # Optional: Mount a directory for data uploads
      - ./data:/app/data
    environment:
      - STREAMLIT_SERVER_PORT=8501
      - STREAMLIT_SERVER_ADDRESS=0.0.0.0
      - STREAMLIT_SERVER_HEADLESS=true
    restart: unless-stopped
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8501/_stcore/health"]
      interval: 30s
      timeout: 10s
      retries: 3
      start_period: 40s
```

### 12.2 Installation Instructions

**Local Installation:**
```bash
# Clone or download the project
cd cloud_project

# Install dependencies
pip install -r requirements.txt

# Run the application
streamlit run hospital_schedular_app.py
```

**Docker Installation:**
```bash
# Build and run with Docker Compose
docker-compose up --build

# Or with Docker directly
docker build -t hospital-scheduler .
docker run -p 8501:8501 hospital-scheduler
```

**Kubernetes Deployment (After Docker):**

1. **Build and push the Docker image:**
   ```bash
   docker build -t <your-docker-username>/hospital-scheduler:latest .
   docker push <your-docker-username>/hospital-scheduler:latest
   ```
2. **Create a Kubernetes Deployment and Service (example manifest):**
   ```yaml
   apiVersion: apps/v1
   kind: Deployment
   metadata:
     name: hospital-scheduler-deployment
   spec:
     replicas: 2
     selector:
       matchLabels:
         app: hospital-scheduler
     template:
       metadata:
         labels:
           app: hospital-scheduler
       spec:
         containers:
           - name: hospital-scheduler
             image: <your-docker-username>/hospital-scheduler:latest
             ports:
               - containerPort: 8501
   ---
   apiVersion: v1
   kind: Service
   metadata:
     name: hospital-scheduler-service
   spec:
     type: LoadBalancer
     selector:
       app: hospital-scheduler
     ports:
       - port: 80
         targetPort: 8501
   ```
3. **Apply the manifest to your Kubernetes cluster:**
   ```bash
   kubectl apply -f hospital-scheduler-k8s.yaml
   ```
4. (Optional) Configure an **Ingress** controller and **Horizontal Pod Autoscaler (HPA)** for production‑grade scaling and routing.

### 12.3 Dataset Format Example

The expected dataset should contain the following columns:

| date | entrytime | completiontime | postconsultationtime | financialclass | doctortype |
|------|-----------|----------------|---------------------|----------------|------------|
| 2024-01-15 | 09:30:00 | 10:15:00 | 10:45:00 | Insurance A | Cardiologist |
| 2024-01-15 | 10:00:00 | 10:50:00 | 11:20:00 | Insurance B | General |

---

**End of Documentation**

