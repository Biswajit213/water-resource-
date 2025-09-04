import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, r2_score
import seaborn as sns
import matplotlib.pyplot as plt

# Set page configuration
st.set_page_config(
    page_title="Rainwater Harvesting Dashboard",
    page_icon="💧",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Create the sample rainwater harvesting data
@st.cache_data
def load_data():
    data = {
        'System_ID': ['RWH-001', 'RWH-002', 'RWH-003', 'RWH-004', 'RWH-005', 
                      'RWH-006', 'RWH-007', 'RWH-008', 'RWH-009', 'RWH-010'],
        'Installation_Date': ['2024-03-15', '2024-02-28', '2024-04-10', '2024-01-20', '2024-05-05',
                              '2024-03-22', '2024-02-10', '2024-04-18', '2024-01-05', '2024-05-20'],
        'Location': ['Urban', 'Urban', 'Rural', 'Suburban', 'Urban', 
                     'Rural', 'Suburban', 'Urban', 'Rural', 'Suburban'],
        'Catchment_Area_sqm': [120, 450, 800, 60, 300, 200, 150, 400, 700, 90],
        'Catchment_Type': ['Concrete_Tiles', 'Metal_Sheets', 'Plastic_Sheeting', 'Asphalt', 'Concrete',
                          'Metal_Sheets', 'Concrete_Tiles', 'Plastic_Sheeting', 'Concrete', 'Asphalt'],
        'Storage_Capacity_L': [5000, 20000, 50000, 3000, 15000, 10000, 8000, 25000, 45000, 4000],
        'Usage_Type': ['Gardening', 'Toilet_Flushing', 'Crop_Irrigation', 'Car_Washing', 'Landscaping',
                      'Toilet_Flushing', 'Gardening', 'Crop_Irrigation', 'Crop_Irrigation', 'Car_Washing'],
        'Rainfall_mm': [45, 38, 52, 30, 42, 35, 40, 48, 55, 32],
        'Water_Collected_L': [5400, 17100, 41600, 1800, 12600, 7000, 6000, 19200, 38500, 2880],
        'Water_Used_L': [3800, 12500, 35000, 1200, 9500, 5500, 4500, 16000, 32000, 2000],
        'Maintenance_Date': ['2024-06-10', '2024-05-15', '2024-06-20', '2024-04-05', '2024-07-01',
                            '2024-05-20', '2024-05-10', '2024-06-15', '2024-07-05', '2024-05-01'],
        'Water_Quality_pH': [7.2, 6.8, 7.0, 7.5, 7.1, 6.9, 7.3, 7.0, 6.8, 7.4],
        'Filter_Type': ['Sand_Filter', 'Charcoal_Filter', 'Mesh_Filter', 'Basic_Screen', 'Multi_Stage_Filter',
                       'Charcoal_Filter', 'Sand_Filter', 'Mesh_Filter', 'Charcoal_Filter', 'Basic_Screen'],
        'System_Cost': [8500, 25000, 18000, 4000, 22000, 15000, 10000, 21000, 17000, 5000],
        'Efficiency_Score': [0.70, 0.73, 0.84, 0.67, 0.75, 0.79, 0.75, 0.83, 0.83, 0.69]
    }
    return pd.DataFrame(data)

# Load data
df = load_data()

# Convert date columns
df['Installation_Date'] = pd.to_datetime(df['Installation_Date'])
df['Maintenance_Date'] = pd.to_datetime(df['Maintenance_Date'])

# Title and introduction
st.title("💧 Rainwater Harvesting Analytics Dashboard")
st.markdown("""
This dashboard provides comprehensive analytics for rainwater harvesting systems, 
including system performance, cost analysis, and predictive modeling.
""")

# Sidebar
st.sidebar.title("Navigation")
page = st.sidebar.selectbox("Choose a page", 
                           ["Dashboard Overview", "System Analysis", "Water Collection Calculator", 
                            "Predictive Models", "Data Exploration"])

if page == "Dashboard Overview":
    st.header("📊 Dashboard Overview")
    
    # Key metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Systems", len(df))
    
    with col2:
        st.metric("Avg Water Collected", f"{df['Water_Collected_L'].mean():.0f}L")
    
    with col3:
        st.metric("Avg Efficiency", f"{df['Efficiency_Score'].mean():.2f}")
    
    with col4:
        st.metric("Total Investment", f"${df['System_Cost'].sum():,}")
    
    # Charts row 1
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Water Collection by Location")
        location_data = df.groupby('Location')['Water_Collected_L'].mean().reset_index()
        fig = px.bar(location_data, x='Location', y='Water_Collected_L',
                    title="Average Water Collected by Location")
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.subheader("System Cost Distribution")
        fig = px.histogram(df, x='System_Cost', nbins=8, 
                          title="Distribution of System Costs")
        st.plotly_chart(fig, use_container_width=True)
    
    # Charts row 2
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Catchment Area vs Water Collected")
        fig = px.scatter(df, x='Catchment_Area_sqm', y='Water_Collected_L',
                        title="Relationship between Catchment Area and Water Collection")
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.subheader("Efficiency Score by Usage Type")
        usage_eff = df.groupby('Usage_Type')['Efficiency_Score'].mean().reset_index()
        fig = px.bar(usage_eff, x='Usage_Type', y='Efficiency_Score',
                    title="Average Efficiency by Usage Type")
        fig.update_xaxes(tickangle=45)
        st.plotly_chart(fig, use_container_width=True)

elif page == "System Analysis":
    st.header("🔍 System Analysis")
    
    # Filter options
    st.subheader("Filter Options")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        location_filter = st.multiselect("Select Locations", 
                                       options=df['Location'].unique(),
                                       default=df['Location'].unique())
    
    with col2:
        usage_filter = st.multiselect("Select Usage Types", 
                                    options=df['Usage_Type'].unique(),
                                    default=df['Usage_Type'].unique())
    
    with col3:
        cost_range = st.slider("System Cost Range", 
                             min_value=int(df['System_Cost'].min()),
                             max_value=int(df['System_Cost'].max()),
                             value=(int(df['System_Cost'].min()), int(df['System_Cost'].max())))
    
    # Filter data
    filtered_df = df[
        (df['Location'].isin(location_filter)) &
        (df['Usage_Type'].isin(usage_filter)) &
        (df['System_Cost'] >= cost_range[0]) &
        (df['System_Cost'] <= cost_range[1])
    ]
    
    # Display filtered data
    st.subheader("Filtered Data")
    st.dataframe(filtered_df)
    
    # Correlation analysis
    st.subheader("Correlation Analysis")
    numeric_cols = ['Catchment_Area_sqm', 'Storage_Capacity_L', 'Rainfall_mm', 
                   'Water_Collected_L', 'Water_Used_L', 'Water_Quality_pH', 
                   'System_Cost', 'Efficiency_Score']
    
    corr_matrix = filtered_df[numeric_cols].corr()
    
    fig = px.imshow(corr_matrix, 
                   title="Correlation Matrix of System Variables",
                   color_continuous_scale='RdBu_r',
                   aspect='auto')
    st.plotly_chart(fig, use_container_width=True)

elif page == "Water Collection Calculator":
    st.header("💧 Water Collection Calculator")
    
    st.markdown("""
    This calculator estimates water collection based on your system parameters.
    """)
    
    # Input parameters
    col1, col2 = st.columns(2)
    
    with col1:
        catchment_area = st.number_input("Catchment Area (sqm)", 
                                       min_value=1, max_value=2000, value=300)
        catchment_type = st.selectbox("Catchment Type", 
                                    options=['Concrete_Tiles', 'Metal_Sheets', 'Plastic_Sheeting', 
                                           'Asphalt', 'Concrete'])
        storage_capacity = st.number_input("Storage Capacity (L)", 
                                         min_value=100, max_value=100000, value=15000)
        location = st.selectbox("Location", options=['Urban', 'Rural', 'Suburban'])
    
    with col2:
        rainfall = st.number_input("Monthly Rainfall (mm)", 
                                 min_value=0, max_value=200, value=45)
        usage_type = st.selectbox("Usage Type", 
                                options=['Gardening', 'Toilet_Flushing', 'Crop_Irrigation', 
                                       'Car_Washing', 'Landscaping'])
        filter_type = st.selectbox("Filter Type", 
                                 options=['Sand_Filter', 'Charcoal_Filter', 'Mesh_Filter', 
                                        'Basic_Screen', 'Multi_Stage_Filter'])
    
    # Calculation function
    def calculate_water_collection(catchment_area, catchment_type, storage_capacity, 
                                 location, rainfall, usage_type, filter_type):
        # Runoff coefficients based on catchment type
        runoff_coefficients = {
            'Concrete_Tiles': 0.9,
            'Metal_Sheets': 0.95,
            'Plastic_Sheeting': 0.85,
            'Asphalt': 0.8,
            'Concrete': 0.9
        }
        
        # Location factors
        location_factors = {
            'Urban': 0.85,
            'Rural': 0.95,
            'Suburban': 0.9
        }
        
        # Filter efficiency factors
        filter_efficiency = {
            'Sand_Filter': 0.92,
            'Charcoal_Filter': 0.88,
            'Mesh_Filter': 0.85,
            'Basic_Screen': 0.80,
            'Multi_Stage_Filter': 0.95
        }
        
        # Calculate water collected (simplified formula)
        runoff_coeff = runoff_coefficients.get(catchment_type, 0.8)
        location_factor = location_factors.get(location, 0.9)
        filter_eff = filter_efficiency.get(filter_type, 0.85)
        
        water_collected = catchment_area * rainfall * runoff_coeff * location_factor * filter_eff
        
        # Consider storage capacity limitation
        effective_collection = min(water_collected, storage_capacity)
        
        return effective_collection, water_collected
    
    if st.button("Calculate Water Collection"):
        effective_collection, potential_collection = calculate_water_collection(
            catchment_area, catchment_type, storage_capacity, location, 
            rainfall, usage_type, filter_type
        )
        
        st.success(f"**Estimated Water Collection: {effective_collection:.0f} liters**")
        
        if potential_collection > storage_capacity:
            st.warning(f"Note: Potential collection ({potential_collection:.0f}L) exceeds storage capacity. "
                      f"Consider increasing storage by {potential_collection - storage_capacity:.0f}L.")
        
        # Show breakdown
        st.subheader("Calculation Breakdown")
        col1, col2 = st.columns(2)
        
        with col1:
            st.metric("Catchment Area", f"{catchment_area} sqm")
            st.metric("Monthly Rainfall", f"{rainfall} mm")
            st.metric("Storage Capacity", f"{storage_capacity:,} L")
        
        with col2:
            st.metric("Potential Collection", f"{potential_collection:.0f} L")
            st.metric("Effective Collection", f"{effective_collection:.0f} L")
            efficiency = (effective_collection / potential_collection) * 100 if potential_collection > 0 else 0
            st.metric("Collection Efficiency", f"{efficiency:.1f}%")

elif page == "Predictive Models":
    st.header("🤖 Predictive Models")
    
    # Prepare data for modeling
    numeric_features = ['Catchment_Area_sqm', 'Storage_Capacity_L', 'Rainfall_mm', 'Water_Quality_pH', 'System_Cost']
    
    # Encode categorical variables
    from sklearn.preprocessing import LabelEncoder
    
    df_model = df.copy()
    le_location = LabelEncoder()
    le_catchment = LabelEncoder()
    le_usage = LabelEncoder()
    le_filter = LabelEncoder()
    
    df_model['Location_encoded'] = le_location.fit_transform(df_model['Location'])
    df_model['Catchment_Type_encoded'] = le_catchment.fit_transform(df_model['Catchment_Type'])
    df_model['Usage_Type_encoded'] = le_usage.fit_transform(df_model['Usage_Type'])
    df_model['Filter_Type_encoded'] = le_filter.fit_transform(df_model['Filter_Type'])
    
    features = numeric_features + ['Location_encoded', 'Catchment_Type_encoded', 
                                  'Usage_Type_encoded', 'Filter_Type_encoded']
    
    X = df_model[features]
    
    # Model selection
    target = st.selectbox("Select Target Variable", 
                         options=['Water_Collected_L', 'Efficiency_Score', 'Water_Used_L'])
    
    y = df_model[target]
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)
    
    # Train models
    st.subheader("Model Performance")
    
    # Linear Regression
    lr = LinearRegression()
    lr.fit(X_train, y_train)
    lr_pred = lr.predict(X_test)
    lr_mse = mean_squared_error(y_test, lr_pred)
    lr_r2 = r2_score(y_test, lr_pred)
    
    # Random Forest
    rf = RandomForestRegressor(n_estimators=100, random_state=42)
    rf.fit(X_train, y_train)
    rf_pred = rf.predict(X_test)
    rf_mse = mean_squared_error(y_test, rf_pred)
    rf_r2 = r2_score(y_test, rf_pred)
    
    # Display results
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Linear Regression")
        st.metric("R² Score", f"{lr_r2:.3f}")
        st.metric("MSE", f"{lr_mse:.2f}")
    
    with col2:
        st.subheader("Random Forest")
        st.metric("R² Score", f"{rf_r2:.3f}")
        st.metric("MSE", f"{rf_mse:.2f}")
    
    # Feature importance (Random Forest)
    st.subheader("Feature Importance (Random Forest)")
    importance_df = pd.DataFrame({
        'Feature': features,
        'Importance': rf.feature_importances_
    }).sort_values('Importance', ascending=False)
    
    fig = px.bar(importance_df, x='Importance', y='Feature', orientation='h',
                title="Feature Importance for Predicting " + target)
    st.plotly_chart(fig, use_container_width=True)
    
    # Predictions vs Actual
    st.subheader("Predictions vs Actual")
    
    col1, col2 = st.columns(2)
    
    with col1:
        fig = px.scatter(x=y_test, y=lr_pred, 
                        title="Linear Regression: Predictions vs Actual",
                        labels={'x': 'Actual', 'y': 'Predicted'})
        fig.add_shape(type="line", x0=y_test.min(), y0=y_test.min(), 
                     x1=y_test.max(), y1=y_test.max(), line=dict(dash="dash"))
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        fig = px.scatter(x=y_test, y=rf_pred, 
                        title="Random Forest: Predictions vs Actual",
                        labels={'x': 'Actual', 'y': 'Predicted'})
        fig.add_shape(type="line", x0=y_test.min(), y0=y_test.min(), 
                     x1=y_test.max(), y1=y_test.max(), line=dict(dash="dash"))
        st.plotly_chart(fig, use_container_width=True)

elif page == "Data Exploration":
    st.header("📈 Data Exploration")
    
    # Raw data
    st.subheader("Raw Data")
    st.dataframe(df)
    
    # Statistical summary
    st.subheader("Statistical Summary")
    st.dataframe(df.describe())
    
    # Data distribution
    st.subheader("Data Distribution")
    
    numeric_columns = df.select_dtypes(include=[np.number]).columns
    selected_column = st.selectbox("Select column for distribution plot", numeric_columns)
    
    fig = px.histogram(df, x=selected_column, title=f"Distribution of {selected_column}")
    st.plotly_chart(fig, use_container_width=True)
    
    # Box plots
    st.subheader("Box Plots")
    categorical_columns = ['Location', 'Catchment_Type', 'Usage_Type', 'Filter_Type']
    
    col1, col2 = st.columns(2)
    
    with col1:
        cat_col = st.selectbox("Select categorical variable", categorical_columns)
    
    with col2:
        num_col = st.selectbox("Select numeric variable", numeric_columns)
    
    fig = px.box(df, x=cat_col, y=num_col, title=f"{num_col} by {cat_col}")
    fig.update_xaxes(tickangle=45)
    st.plotly_chart(fig, use_container_width=True)
    
    # System recommendations
    st.subheader("System Recommendations")
    st.markdown("""
    Based on the data analysis, here are some key insights:
    
    1. **Location Impact**: Rural systems tend to have higher efficiency scores
    2. **Catchment Type**: Metal sheets and concrete tiles show better collection rates
    3. **Usage Optimization**: Crop irrigation systems tend to be more efficient
    4. **Cost-Effectiveness**: Medium-sized systems (15,000-25,000L) offer good ROI
    5. **Maintenance**: Regular maintenance correlates with higher efficiency
    """)

# Footer
st.markdown("---")
st.markdown("**Rainwater Harvesting Dashboard** | Built with Streamlit")