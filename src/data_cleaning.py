import pandas as pd
import numpy as np
import os

def clean_data(input_path, output_path):
    print(f"Loading data from {input_path}...")
    df = pd.read_csv(input_path)
    
    # 1. Handle Missing Values
    print("Handling missing values...")
    # Fill missing BMI with median
    df['Donor_BMI'] = df['Donor_BMI'].fillna(df['Donor_BMI'].median())
    
    # 2. Data Validation
    print("Validating data...")
    # Ensure non-negative values for physiological parameters
    numeric_cols = ['Donor_Age', 'Donor_BMI', 'PaO2_Initial', 'PaO2_Final', 'Compliance_Initial', 'Compliance_Final']
    for col in numeric_cols:
        df[col] = df[col].apply(lambda x: x if x > 0 else np.nan)
        
    # 3. Feature Engineering
    print("Creating derived features...")
    # Calculate Delta PaO2
    df['Delta_PaO2'] = df['PaO2_Final'] - df['PaO2_Initial']
    
    # Calculate Delta Compliance
    df['Delta_Compliance'] = df['Compliance_Final'] - df['Compliance_Initial']
    
    # Categorize BMI
    df['BMI_Category'] = pd.cut(df['Donor_BMI'], 
                                bins=[0, 18.5, 25, 30, 100], 
                                labels=['Underweight', 'Normal', 'Overweight', 'Obese'])
    
    # 4. Save Processed Data
    print(f"Saving processed data to {output_path}...")
    df.to_csv(output_path, index=False)
    print("Data cleaning complete.")

if __name__ == "__main__":
    base_dir = os.path.dirname(os.path.dirname(__file__))
    raw_data_path = os.path.join(base_dir, 'data', 'raw', 'evlp_clinical_data.csv')
    processed_data_path = os.path.join(base_dir, 'data', 'processed', 'evlp_cleaned_data.csv')
    
    if os.path.exists(raw_data_path):
        clean_data(raw_data_path, processed_data_path)
    else:
        print(f"Error: Raw data not found at {raw_data_path}. Please run generate_sample_data.py first.")
