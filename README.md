# 💧 Rainwater Harvesting Analytics Dashboard

A comprehensive data analytics application for rainwater harvesting systems, built with **Streamlit** and enhanced with machine learning capabilities.

## 📊 Project Overview

This project analyzes rainwater harvesting systems using real-world data and provides insights through interactive visualizations and predictive modeling. The application combines data science techniques with environmental sustainability to optimize water collection and management.

## 🚀 Features

### 📈 Dashboard Overview
- **Key Performance Metrics**: Total systems, average water collected, efficiency scores, and investment analysis
- **Interactive Visualizations**: 
  - Water collection by location
  - System cost distribution
  - Catchment area vs water collected relationships
  - Efficiency scores by usage type

### 🔍 System Analysis
- **Advanced Filtering**: Filter by location, usage type, and cost range
- **Correlation Analysis**: Interactive correlation matrix showing relationships between variables
- **Data Exploration**: Detailed system information and statistical analysis

### 🧮 Water Collection Calculator
- **Intelligent Prediction Engine**: Calculate estimated water collection based on:
  - Catchment area and type
  - Storage capacity
  - Location factors
  - Rainfall patterns
  - Filter types
- **Real-time Results**: Instant calculations with efficiency recommendations

### 🤖 Predictive Models
- **Machine Learning Integration**: 
  - Linear Regression model
  - Random Forest Regressor
  - Model performance comparison (R² scores, MSE)
- **Feature Importance Analysis**: Understand which factors most influence water collection
- **Prediction Accuracy**: Visual comparison of actual vs predicted values

### 📊 Data Exploration
- **Statistical Analysis**: Comprehensive data summaries and distributions
- **Interactive Plots**: Customizable box plots and correlation visualizations
- **Raw Data Access**: Full dataset viewing and exploration

## 🗃️ Dataset Details

The application analyzes a comprehensive dataset of 10 rainwater harvesting systems with 15 key features:

### System Information
- **System ID**: Unique identifier for each system
- **Installation Date**: When the system was installed
- **Maintenance Date**: Last maintenance performed

### Physical Characteristics
- **Catchment Area**: Collection surface area (sqm)
- **Catchment Type**: Surface material (Concrete_Tiles, Metal_Sheets, Plastic_Sheeting, Asphalt, Concrete)
- **Storage Capacity**: Tank capacity in liters
- **Filter Type**: Water filtration system used

### Environmental Factors
- **Location**: Urban, Rural, or Suburban setting
- **Rainfall**: Monthly rainfall in millimeters
- **Water Quality pH**: pH level of collected water

### Performance Metrics
- **Water Collected**: Total water collected (liters)
- **Water Used**: Amount of water utilized (liters)
- **Efficiency Score**: System performance rating (0-1)
- **System Cost**: Total investment cost

## 🛠️ Technology Stack

- **Frontend**: Streamlit (Interactive web interface)
- **Data Analysis**: Pandas, NumPy
- **Visualizations**: 
  - Plotly (Interactive charts)
  - Matplotlib (Static plots)
  - Seaborn (Statistical visualizations)
- **Machine Learning**: Scikit-learn
- **Data Processing**: Label encoding for categorical variables

## 📦 Installation & Setup

### Prerequisites
- Python 3.7 or higher
- pip package manager

### Quick Start

1. **Clone or Download** the project files
2. **Install Dependencies**:
   ```bash
   pip install streamlit plotly pandas numpy scikit-learn seaborn matplotlib
   ```
3. **Run the Application**:
   ```bash
   streamlit run streamlit_app.py
   ```
4. **Access the Dashboard**: Open your browser and go to `http://localhost:8501`

## 🎯 Usage Guide

### Navigation
Use the sidebar to navigate between different sections:
1. **Dashboard Overview** - High-level metrics and visualizations
2. **System Analysis** - Detailed filtering and correlation analysis
3. **Water Collection Calculator** - Estimate water collection for new systems
4. **Predictive Models** - Machine learning insights and predictions
5. **Data Exploration** - Raw data analysis and statistics

### Calculator Usage
1. Enter your system parameters (catchment area, type, storage capacity, etc.)
2. Click "Calculate Water Collection"
3. View estimated collection amounts and efficiency recommendations
4. Use insights to optimize your rainwater harvesting system

## 📊 Key Insights

Based on the data analysis, the application reveals:

1. **Strong Correlations**:
   - Catchment area → Water collection (0.989 correlation)
   - Storage capacity → Water collection (0.998 correlation)
   - Rainfall → Water collection (0.850 correlation)

2. **Location Impact**: Rural systems tend to have higher efficiency scores
3. **Material Performance**: Metal sheets and concrete tiles show better collection rates
4. **Usage Optimization**: Crop irrigation systems tend to be more efficient
5. **Cost-Effectiveness**: Medium-sized systems (15,000-25,000L) offer good ROI

## 🔮 Machine Learning Performance

- **Random Forest Model**: R² score of 0.4766
- **Linear Regression Model**: Baseline comparison model
- **Feature Importance**: Catchment area, storage capacity, and water usage are top predictors

## 🌱 Environmental Impact

This application supports:
- **Sustainable Water Management**: Optimize rainwater collection efficiency
- **Resource Conservation**: Reduce dependency on municipal water supplies
- **Data-Driven Decisions**: Make informed choices about system design
- **Cost Optimization**: Balance investment with water collection potential

## 📈 Future Enhancements

Potential improvements include:
- Real-time weather data integration
- Geographic information system (GIS) mapping
- Mobile app development
- IoT sensor integration for live monitoring
- Advanced machine learning models
- Multi-language support

## 🤝 Contributing

Contributions are welcome! Areas for contribution:
- Additional data sources
- New visualization types
- Enhanced prediction models
- Performance optimizations
- Documentation improvements

## 📄 License

This project is created for educational and research purposes in environmental sustainability and data science.

## 🔗 Links

- **Application**: Run locally at `http://localhost:8501`
- **Data Source**: Synthetic dataset based on real-world rainwater harvesting systems
- **Framework**: Built with [Streamlit](https://streamlit.io/)

---

**Built with ❤️ for environmental sustainability and water conservation**