import pandas as pd
import numpy as np

# Test data loading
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

df = pd.DataFrame(data)
print("Data loaded successfully!")
print(f"Dataset shape: {df.shape}")
print(f"Columns: {list(df.columns)}")
print("\nFirst few rows:")
print(df.head())