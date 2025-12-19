import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor, StackingRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score
from xgboost import XGBRegressor
from catboost import CatBoostRegressor
import time
from io import BytesIO

# Page configuration
st.set_page_config(
    page_title="AI Hospital Scheduler",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for modern UI
st.markdown("""
    <style>
    .main-header {
        font-size: 3rem;
        font-weight: 700;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1.5rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }
    .stProgress > div > div > div {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
    }
    .info-box {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 8px;
        border-left: 4px solid #667eea;
        margin: 1rem 0;
    }
    </style>
""", unsafe_allow_html=True)

# Header
st.markdown('<h1 class="main-header">🏥 AI-Powered Hospital Scheduler</h1>', unsafe_allow_html=True)
st.markdown("---")

# Sidebar for settings
with st.sidebar:
    st.header("⚙️ Settings")
    threshold_wait = st.slider("Waiting Time Threshold (minutes)", min_value=30, max_value=120, value=45, step=5)
    test_size = st.slider("Test Size", min_value=0.1, max_value=0.3, value=0.2, step=0.05)
    st.markdown("---")
    st.markdown("### 📊 About")
    st.info("""
    This application uses machine learning to predict patient waiting times and optimize hospital scheduling.
    
    **Features:**
    - Multiple ML models comparison
    - Interactive heatmaps
    - Staffing recommendations
    - Real-time predictions
    """)

# -------------------------
# 1️⃣ Upload dataset
# -------------------------
st.markdown("### 📁 Step 1: Upload Dataset")
uploaded_file = st.file_uploader(
    "Upload hospital dataset (Excel or CSV format)", 
    type=["xlsx", "xls", "csv"],
    help="Upload an Excel (.xlsx, .xls) or CSV (.csv) file containing hospital scheduling data with columns: date, entrytime, completiontime, financialclass, doctortype"
)

if uploaded_file:
    with st.spinner("Loading dataset..."):
        # Check file type and read accordingly
        file_extension = uploaded_file.name.split('.')[-1].lower()
        
        if file_extension == 'csv':
            # Read CSV file
            df = pd.read_csv(uploaded_file)
            st.success(f"✅ CSV dataset loaded successfully! ({len(df)} records)")
            
            # Option to convert to Excel
            with st.expander("💾 Convert to Excel Format", expanded=False):
                st.info("Your CSV file has been loaded. You can download it as Excel format below.")
                # Create Excel file in memory
                excel_buffer = BytesIO()
                df.to_excel(excel_buffer, index=False, engine='openpyxl')
                excel_buffer.seek(0)
                
                st.download_button(
                    label="📥 Download as Excel (.xlsx)",
                    data=excel_buffer,
                    file_name=uploaded_file.name.replace('.csv', '.xlsx'),
                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                )
        else:
            # Read Excel file
            df = pd.read_excel(uploaded_file)
            st.success(f"✅ Excel dataset loaded successfully! ({len(df)} records)")
    
    # Clean column names first (before accessing them)
    original_columns = df.columns.tolist()
    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "").str.replace("-", "")
    
    # Helper function to find column (case-insensitive)
    def find_column(df, possible_names):
        for name in possible_names:
            if name in df.columns:
                return name
        return None
    
    # Display dataset info
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Total Records", len(df))
    with col2:
        st.metric("Columns", len(df.columns))
    with col3:
        date_col = find_column(df, ['date', 'datetime', 'appointmentdate', 'visitdate', 'visit_date', 'arrivaldatetime', 'arrivaldate'])
        if date_col:
            try:
                if df[date_col].dtype == 'object':
                    df[date_col] = pd.to_datetime(df[date_col])
                date_range = f"{df[date_col].min().date()} to {df[date_col].max().date()}"
                st.metric("Date Range", date_range)
            except:
                st.metric("Date Range", "N/A")
        else:
            st.metric("Date Range", "Column not found")
    with col4:
        st.metric("Missing Values", df.isnull().sum().sum())
    
    # Show column names for debugging
    with st.expander("📋 Column Names (for debugging)", expanded=False):
        st.write("**Original columns:**", original_columns)
        st.write("**Cleaned columns:**", df.columns.tolist())
    
    # Data preview
    with st.expander("📋 Preview Dataset", expanded=False):
        st.dataframe(df.head(10), use_container_width=True)
    
    st.markdown("---")

    # Check for required columns with expanded matching
    required_cols = {
        'date': find_column(df, ['date', 'datetime', 'appointmentdate', 'visitdate', 'visit_date', 'arrivaldatetime', 'arrivaldate']),
        'entrytime': find_column(df, ['entrytime', 'entry_time', 'entry', 'arrivaltime', 'actualarrivaltime', 'checkintime', 
                                      'arrival_time', 'check_in_time', 'registrationtime', 'firstseenbynursetime']),
        'completiontime': find_column(df, ['completiontime', 'completion_time', 'completion', 'endtime', 'dischargetime', 
                                           'providerendtime', 'discharge_time', 'end_time', 'totaltimeinhospital']),
        'postconsultationtime': find_column(df, ['postconsultationtime', 'post_consultation_time', 'postconsultation', 
                                                  'testscompletetime', 'teststodischargetime', 'consultationdurationtime',
                                                  'providerendtotestscompletetime']),
        'financialclass': find_column(df, ['financialclass', 'financial_class', 'finclass', 'insurance', 'insurancetype', 
                                          'insurance_type', 'paymenttype', 'payment_type']),
        'doctortype': find_column(df, ['doctortype', 'doctor_type', 'doctor', 'physiciantype', 'providerid', 'provider_id',
                                      'physician', 'specialty', 'department'])
    }
    
    # Column descriptions for user guidance
    column_descriptions = {
        'date': 'Date of the appointment/visit',
        'entrytime': 'Time when patient entered/arrived (HH:MM:SS format)',
        'completiontime': 'Time when consultation/service was completed (HH:MM:SS format)',
        'postconsultationtime': 'Time after consultation (HH:MM:SS format)',
        'financialclass': 'Financial class or insurance type category',
        'doctortype': 'Type of doctor or provider category'
    }
    
    missing_cols = [key for key, value in required_cols.items() if value is None]
    if missing_cols:
        st.error("❌ **Missing Required Columns**")
        st.markdown("---")
        
        # Show what's missing and what to add
        st.markdown("### 📝 Required Columns to Add:")
        for col in missing_cols:
            st.markdown(f"**`{col}`** - {column_descriptions[col]}")
        
        st.markdown("---")
        
        # Show suggestions based on available columns
        st.markdown("### 💡 Suggestions Based on Your Data:")
        suggestions = []
        
        if 'date' in missing_cols:
            similar = [c for c in df.columns if any(word in c.lower() for word in ['date', 'time', 'visit', 'appointment'])]
            if similar:
                suggestions.append(f"**For 'date'**: Found similar columns: {', '.join(similar[:5])}. Consider renaming one to 'date'.")
        
        if 'entrytime' in missing_cols:
            similar = [c for c in df.columns if any(word in c.lower() for word in ['arrival', 'entry', 'checkin', 'registration', 'start'])]
            if similar:
                suggestions.append(f"**For 'entrytime'**: Found similar columns: {', '.join(similar[:5])}. Consider renaming one to 'entrytime'.")
        
        if 'completiontime' in missing_cols:
            similar = [c for c in df.columns if any(word in c.lower() for word in ['discharge', 'end', 'completion', 'finish', 'total'])]
            if similar:
                suggestions.append(f"**For 'completiontime'**: Found similar columns: {', '.join(similar[:5])}. Consider renaming one to 'completiontime'.")
        
        if 'postconsultationtime' in missing_cols:
            similar = [c for c in df.columns if any(word in c.lower() for word in ['post', 'test', 'consultation', 'after'])]
            if similar:
                suggestions.append(f"**For 'postconsultationtime'**: Found similar columns: {', '.join(similar[:5])}. Consider renaming one to 'postconsultationtime'.")
        
        if 'financialclass' in missing_cols:
            similar = [c for c in df.columns if any(word in c.lower() for word in ['insurance', 'financial', 'payment', 'class'])]
            if similar:
                suggestions.append(f"**For 'financialclass'**: Found similar columns: {', '.join(similar[:5])}. Consider renaming one to 'financialclass'.")
        
        if 'doctortype' in missing_cols:
            similar = [c for c in df.columns if any(word in c.lower() for word in ['doctor', 'provider', 'physician', 'specialty', 'department'])]
            if similar:
                suggestions.append(f"**For 'doctortype'**: Found similar columns: {', '.join(similar[:5])}. Consider renaming one to 'doctortype'.")
        
        if suggestions:
            for suggestion in suggestions:
                st.info(suggestion)
        else:
            st.warning("No similar columns found. You may need to add these columns manually.")
        
        st.markdown("---")
        st.markdown("### 📋 All Available Columns in Your Dataset:")
        st.code(', '.join(df.columns.tolist()), language='text')
        
        st.markdown("---")
        st.markdown("### ✅ **How to Fix:**")
        st.markdown("""
        1. **Option 1**: Rename your existing columns in Excel/CSV to match the required names:
           - Rename one of your date columns to `date`
           - Rename arrival/entry time column to `entrytime`
           - Rename completion/discharge time column to `completiontime`
           - Rename post-consultation time column to `postconsultationtime`
           - Rename insurance/financial column to `financialclass`
           - Rename doctor/provider type column to `doctortype`
        
        2. **Option 2**: Add new columns with the exact names listed above
        
        3. **Option 3**: Re-upload your dataset after making these changes
        """)
        
        st.stop()
    
    # Helper function to convert time columns intelligently
    def convert_to_timedelta(series, col_name):
        """Convert a series to timedelta, handling various input formats"""
        try:
            # If already timedelta, return as is
            if pd.api.types.is_timedelta64_dtype(series):
                return series
            
            # If it's already datetime, extract time component
            if pd.api.types.is_datetime64_any_dtype(series):
                # Convert datetime to time of day as timedelta (hours since midnight)
                return pd.to_timedelta(series.dt.hour, unit='h') + \
                       pd.to_timedelta(series.dt.minute, unit='m') + \
                       pd.to_timedelta(series.dt.second, unit='s')
            
            # Try parsing as datetime first
            datetime_series = pd.to_datetime(series, errors='coerce')
            if datetime_series.notna().sum() > len(series) * 0.5:  # If more than 50% parse successfully
                # It's likely datetime, extract time component
                return pd.to_timedelta(datetime_series.dt.hour, unit='h') + \
                       pd.to_timedelta(datetime_series.dt.minute, unit='m') + \
                       pd.to_timedelta(datetime_series.dt.second, unit='s')
            
            # Try as time string (HH:MM:SS format) - handle cases like "10:30:00" or "2024-01-01 10:30:00"
            series_str = series.astype(str)
            # If contains space, might be datetime string - try to extract time part
            if series_str.str.contains(' ').any():
                # Try to extract time portion (last part after space)
                time_parts = series_str.str.split().str[-1]
                # Check if it's in HH:MM:SS format
                if time_parts.str.match(r'\d{1,2}:\d{2}:\d{2}').any():
                    result = pd.to_timedelta(time_parts, errors='coerce')
                    if result.notna().sum() > 0:
                        return result
            
            # Try converting to timedelta directly (for pure time strings like "10:30:00")
            result = pd.to_timedelta(series_str, errors='coerce')
            if result.notna().sum() > len(series) * 0.5:  # If more than 50% convert successfully
                return result
            
            # Last resort: try numeric values as seconds or minutes
            try:
                numeric_series = pd.to_numeric(series, errors='coerce')
                if numeric_series.notna().sum() > len(series) * 0.5:
                    # Assume it's in seconds
                    return pd.to_timedelta(numeric_series, unit='s')
            except:
                pass
            
            # Final fallback
            return pd.to_timedelta(series_str, errors='coerce')
            
        except Exception as e:
            st.warning(f"⚠️ Warning: Could not fully convert '{col_name}' column. Error: {str(e)}")
            return pd.to_timedelta(series.astype(str), errors='coerce')
    
    # Convert times to timedelta
    with st.spinner("Processing time data..."):
        # Convert date column to datetime if not already
        if df[required_cols['date']].dtype == 'object':
            df[required_cols['date']] = pd.to_datetime(df[required_cols['date']], errors='coerce')
        
        # Convert time columns with intelligent handling
        try:
            df[required_cols['entrytime']] = convert_to_timedelta(df[required_cols['entrytime']], 'entrytime')
            df[required_cols['postconsultationtime']] = convert_to_timedelta(df[required_cols['postconsultationtime']], 'postconsultationtime')
            df[required_cols['completiontime']] = convert_to_timedelta(df[required_cols['completiontime']], 'completiontime')
        except Exception as e:
            st.error(f"❌ Error converting time columns: {str(e)}")
            st.info("💡 **Tip**: Make sure your time columns are in one of these formats:")
            st.markdown("""
            - **Time only**: `HH:MM:SS` (e.g., "10:30:00")
            - **Timedelta**: `HH:MM:SS` or `days HH:MM:SS`
            - **Datetime**: `YYYY-MM-DD HH:MM:SS` (time component will be extracted)
            """)
            st.stop()

        # Check for missing values after conversion
        missing_after_conversion = {
            'entrytime': df[required_cols['entrytime']].isna().sum(),
            'completiontime': df[required_cols['completiontime']].isna().sum(),
            'postconsultationtime': df[required_cols['postconsultationtime']].isna().sum()
        }
        
        if any(missing_after_conversion.values()):
            st.warning("⚠️ **Warning**: Some time values could not be converted and were set to missing.")
            for col, count in missing_after_conversion.items():
                if count > 0:
                    st.write(f"- {col}: {count} missing values")

        # Compute waiting time
        df['waiting_time'] = df[required_cols['completiontime']] - df[required_cols['entrytime']]
        df['waiting_minutes'] = df['waiting_time'].dt.total_seconds() / 60  # Use total_seconds instead of seconds
        df['waiting_minutes'] = df['waiting_minutes'].round(0)
        
        # Remove rows with invalid waiting times
        initial_count = len(df)
        df = df[df['waiting_minutes'].notna() & (df['waiting_minutes'] >= 0)]
        removed_count = initial_count - len(df)
        if removed_count > 0:
            st.info(f"ℹ️ Removed {removed_count} rows with invalid or negative waiting times.")

        # Extract weekday and entry hour
        df['weekday'] = df[required_cols['date']].dt.weekday
        # Extract hour from timedelta
        # Since timedelta represents time since midnight, we extract total hours and take modulo 24
        total_hours = df[required_cols['entrytime']].dt.total_seconds() / 3600
        df['entry_hour'] = (total_hours % 24).astype(int)

        # One-hot encode categorical features
        df_encoded = pd.get_dummies(df, columns=[required_cols['financialclass'], required_cols['doctortype']], drop_first=True)

        feature_cols = ['weekday', 'entry_hour'] + [col for col in df_encoded.columns if 'financialclass_' in col or 'doctortype_' in col]
        X = df_encoded[feature_cols]
        y = df_encoded['waiting_minutes']

        # Train-test split
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=test_size, random_state=42)

    st.markdown("### 🤖 Step 2: Training Machine Learning Models")
    
    # Progress bar
    progress_bar = st.progress(0)
    status_text = st.empty()
    
    models = {}
    predictions = {}
    mae_scores = {}
    r2_scores = {}

    # -------------------------
    # Random Forest
    status_text.text("Training Random Forest...")
    progress_bar.progress(25)
    rf_model = RandomForestRegressor(n_estimators=100, random_state=42)
    rf_model.fit(X_train, y_train)
    rf_pred = rf_model.predict(X_test)
    rf_mae = mean_absolute_error(y_test, rf_pred)
    rf_r2 = r2_score(y_test, rf_pred)
    models["Random Forest"] = rf_model
    predictions["Random Forest"] = rf_pred
    mae_scores["Random Forest"] = rf_mae
    r2_scores["Random Forest"] = rf_r2

    # XGBoost
    status_text.text("Training XGBoost...")
    progress_bar.progress(50)
    xgb_model = XGBRegressor(n_estimators=500, learning_rate=0.05, max_depth=6, subsample=0.8, colsample_bytree=0.8, random_state=42)
    xgb_model.fit(X_train, y_train)
    xgb_pred = xgb_model.predict(X_test)
    xgb_mae = mean_absolute_error(y_test, xgb_pred)
    xgb_r2 = r2_score(y_test, xgb_pred)
    models["XGBoost"] = xgb_model
    predictions["XGBoost"] = xgb_pred
    mae_scores["XGBoost"] = xgb_mae
    r2_scores["XGBoost"] = xgb_r2

    # CatBoost
    status_text.text("Training CatBoost...")
    progress_bar.progress(75)
    cat_model = CatBoostRegressor(iterations=500, learning_rate=0.05, depth=6, random_seed=42, verbose=0)
    cat_model.fit(X_train, y_train)
    cat_pred = cat_model.predict(X_test)
    cat_mae = mean_absolute_error(y_test, cat_pred)
    cat_r2 = r2_score(y_test, cat_pred)
    models["CatBoost"] = cat_model
    predictions["CatBoost"] = cat_pred
    mae_scores["CatBoost"] = cat_mae
    r2_scores["CatBoost"] = cat_r2

    # Stacked Ensemble
    status_text.text("Training Stacked Ensemble...")
    progress_bar.progress(90)
    stack_model = StackingRegressor(
        estimators=[('rf', rf_model), ('xgb', xgb_model), ('cat', cat_model)],
        final_estimator=LinearRegression()
    )
    stack_model.fit(X_train, y_train)
    stack_pred = stack_model.predict(X_test)
    stack_mae = mean_absolute_error(y_test, stack_pred)
    stack_r2 = r2_score(y_test, stack_pred)
    models["Stacked Ensemble"] = stack_model
    predictions["Stacked Ensemble"] = stack_pred
    mae_scores["Stacked Ensemble"] = stack_mae
    r2_scores["Stacked Ensemble"] = stack_r2

    progress_bar.progress(100)
    status_text.text("✅ Training complete!")
    time.sleep(0.5)
    progress_bar.empty()
    status_text.empty()

    # Model comparison
    st.markdown("### 📊 Model Performance Comparison")
    
    # Display metrics in columns
    col1, col2, col3, col4 = st.columns(4)
    
    model_names = list(mae_scores.keys())
    for idx, (col, model_name) in enumerate(zip([col1, col2, col3, col4], model_names)):
        with col:
            st.metric(
                label=model_name,
                value=f"{mae_scores[model_name]:.2f} min",
                delta=f"R²: {r2_scores[model_name]:.3f}"
            )
    
    # Visual comparison
    comparison_df = pd.DataFrame({
        'Model': list(mae_scores.keys()),
        'MAE (minutes)': list(mae_scores.values()),
        'R² Score': list(r2_scores.values())
    })
    
    col1, col2 = st.columns(2)
    
    with col1:
        fig_mae = px.bar(
            comparison_df, 
            x='Model', 
            y='MAE (minutes)',
            title='Mean Absolute Error Comparison',
            color='MAE (minutes)',
            color_continuous_scale='Blues'
        )
        fig_mae.update_layout(showlegend=False)
        st.plotly_chart(fig_mae, use_container_width=True)
    
    with col2:
        fig_r2 = px.bar(
            comparison_df, 
            x='Model', 
            y='R² Score',
            title='R² Score Comparison',
            color='R² Score',
            color_continuous_scale='Greens'
        )
        fig_r2.update_layout(showlegend=False)
        st.plotly_chart(fig_r2, use_container_width=True)
    
    # Best model
    best_model_name = min(mae_scores, key=mae_scores.get)
    best_model = models[best_model_name]
    
    st.success(f"🏆 **Best Model: {best_model_name}** | MAE: {mae_scores[best_model_name]:.2f} minutes | R²: {r2_scores[best_model_name]:.3f}")
    
    st.markdown("---")

    # -------------------------
    # Predict future waiting times
    st.markdown("### 🔮 Step 3: Predict Future Waiting Times")
    
    with st.spinner("Generating predictions..."):
        future_data = []
        for day in range(7):
            for hour in range(7, 21):
                row = {'weekday': day, 'entry_hour': hour}
                for col in X.columns:
                    if 'financialclass_' in col or 'doctortype_' in col:
                        row[col] = 0
                future_data.append(row)

        future_df = pd.DataFrame(future_data)
        future_df['predicted_wait'] = best_model.predict(future_df)

        wait_matrix = future_df.pivot(index='entry_hour', columns='weekday', values='predicted_wait')
        wait_matrix = wait_matrix[[0,1,2,3,4,5,6]]
        
        # Rename columns for better readability
        weekday_names = {0: 'Monday', 1: 'Tuesday', 2: 'Wednesday', 3: 'Thursday', 4: 'Friday', 5: 'Saturday', 6: 'Sunday'}
        wait_matrix.columns = [weekday_names[i] for i in wait_matrix.columns]

    # Heatmap
    st.markdown("#### 📈 Interactive Waiting Time Heatmap")
    st.markdown("""
    <div class="info-box">
    <strong>💡 Insight:</strong> This heatmap shows predicted waiting times (in minutes) for different hours and weekdays. 
    Darker colors indicate longer waiting times.
    </div>
    """, unsafe_allow_html=True)
    
    fig = px.imshow(
        wait_matrix,
        labels=dict(x="Day of Week", y="Hour of Day", color="Predicted Wait (minutes)"),
        text_auto=".1f",
        color_continuous_scale='RdYlGn_r',
        aspect="auto",
        title="Predicted Patient Waiting Times by Hour and Day"
    )
    fig.update_xaxes(side="top")
    fig.update_layout(
        height=600,
        xaxis_title="Day of Week",
        yaxis_title="Hour of Day (24-hour format)"
    )
    st.plotly_chart(fig, use_container_width=True)
    
    # Summary statistics
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Average Wait Time", f"{wait_matrix.values.mean():.1f} min")
    with col2:
        st.metric("Peak Wait Time", f"{wait_matrix.values.max():.1f} min")
    with col3:
        st.metric("Minimum Wait Time", f"{wait_matrix.values.min():.1f} min")
    with col4:
        high_wait_count = (wait_matrix > threshold_wait).sum().sum()
        st.metric("High Wait Periods", f"{high_wait_count} slots")
    
    st.markdown("---")
    
    # Staffing suggestions
    st.markdown("### 👥 Step 4: Staffing Recommendations")
    st.markdown(f"""
    <div class="info-box">
    <strong>⚙️ Configuration:</strong> Threshold set to <strong>{threshold_wait} minutes</strong>. 
    Time slots exceeding this threshold are flagged for additional staffing.
    </div>
    """, unsafe_allow_html=True)
    
    staff_suggestion = wait_matrix.map(lambda x: "🔴 Add Staff" if x > threshold_wait else "🟢 OK")
    
    # Create a styled dataframe
    st.markdown("#### Staffing Recommendations Matrix")
    
    # Color the dataframe
    def color_cells(val):
        if "Add Staff" in str(val):
            return 'background-color: #ffcccc'
        else:
            return 'background-color: #ccffcc'
    
    styled_df = staff_suggestion.style.map(color_cells)
    st.dataframe(styled_df, use_container_width=True, height=400)
    
    # Summary by day
    st.markdown("#### 📅 Summary by Day")
    day_summary = pd.DataFrame({
        'Day': wait_matrix.columns,
        'Avg Wait (min)': [wait_matrix[day].mean() for day in wait_matrix.columns],
        'Max Wait (min)': [wait_matrix[day].max() for day in wait_matrix.columns],
        'High Wait Slots': [(wait_matrix[day] > threshold_wait).sum() for day in wait_matrix.columns]
    })
    
    fig_day = px.bar(
        day_summary, 
        x='Day', 
        y='Avg Wait (min)',
        title='Average Waiting Time by Day of Week',
        color='Avg Wait (min)',
        color_continuous_scale='Reds'
    )
    fig_day.update_layout(showlegend=False, xaxis_tickangle=-45)
    st.plotly_chart(fig_day, use_container_width=True)
    
    # Summary by hour
    st.markdown("#### ⏰ Summary by Hour")
    hour_summary = pd.DataFrame({
        'Hour': wait_matrix.index,
        'Avg Wait (min)': [wait_matrix.loc[hour].mean() for hour in wait_matrix.index],
        'Max Wait (min)': [wait_matrix.loc[hour].max() for hour in wait_matrix.index],
        'High Wait Slots': [(wait_matrix.loc[hour] > threshold_wait).sum() for hour in wait_matrix.index]
    })
    
    fig_hour = px.line(
        hour_summary, 
        x='Hour', 
        y='Avg Wait (min)',
        title='Average Waiting Time by Hour of Day',
        markers=True
    )
    fig_hour.update_traces(line_color='#667eea', line_width=3)
    st.plotly_chart(fig_hour, use_container_width=True)
    
    # Download options
    st.markdown("---")
    st.markdown("### 💾 Export Results")
    col1, col2 = st.columns(2)
    
    with col1:
        csv_wait = wait_matrix.to_csv()
        st.download_button(
            label="📥 Download Waiting Time Predictions (CSV)",
            data=csv_wait,
            file_name="waiting_time_predictions.csv",
            mime="text/csv"
        )
    
    with col2:
        csv_staff = staff_suggestion.to_csv()
        st.download_button(
            label="📥 Download Staffing Recommendations (CSV)",
            data=csv_staff,
            file_name="staffing_recommendations.csv",
            mime="text/csv"
        )

else:
    st.info("👆 Please upload a hospital dataset to get started!")
    st.markdown("""
    ### 📋 Expected Dataset Format
    
    Your Excel file should contain the following columns:
    - **date**: Date of the appointment
    - **entrytime**: Time when patient entered (HH:MM:SS format)
    - **completiontime**: Time when consultation completed (HH:MM:SS format)
    - **postconsultationtime**: Time after consultation (HH:MM:SS format)
    - **financialclass**: Financial class category
    - **doctortype**: Type of doctor
    
    ### 🚀 How It Works
    
    1. **Upload** your hospital scheduling dataset
    2. **Train** multiple machine learning models
    3. **Compare** model performance
    4. **Predict** future waiting times
    5. **Get** staffing recommendations
    """)
