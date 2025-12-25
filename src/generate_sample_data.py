import pandas as pd
import numpy as np
import os
from datetime import datetime, timedelta

def generate_data(n_cases=1200):
    np.random.seed(42)
    
    # Generate dates
    start_date = datetime(2020, 1, 1)
    dates = [start_date + timedelta(days=np.random.randint(0, 1800)) for _ in range(n_cases)]
    
    # Donor Demographics
    donor_age = np.random.randint(18, 75, n_cases)
    donor_gender = np.random.choice(['Male', 'Female'], n_cases)
    donor_bmi = np.random.normal(25, 4, n_cases).round(1)
    cause_of_death = np.random.choice(['Trauma', 'Stroke', 'Anoxia', 'Other'], n_cases, p=[0.3, 0.4, 0.2, 0.1])
    
    # EVLP Parameters (simulated)
    evlp_duration_hours = np.random.normal(4, 1, n_cases).round(1)
    pao2_initial = np.random.normal(400, 50, n_cases).round(0)
    pao2_final = pao2_initial + np.random.normal(0, 30, n_cases).round(0)
    compliance_initial = np.random.normal(60, 10, n_cases).round(1)
    compliance_final = compliance_initial + np.random.normal(5, 5, n_cases).round(1)
    
    # Outcomes
    transplant_suitability = np.where((pao2_final > 350) & (compliance_final > 50), 'Suitable', 'Declined')
    recipient_survival_1yr = np.where(transplant_suitability == 'Suitable', 
                                      np.random.choice([1, 0], n_cases, p=[0.85, 0.15]), 
                                      np.nan) # NaN if not transplanted
    
    data = {
        'Case_ID': range(1, n_cases + 1),
        'Date': dates,
        'Donor_Age': donor_age,
        'Donor_Gender': donor_gender,
        'Donor_BMI': donor_bmi,
        'Cause_of_Death': cause_of_death,
        'EVLP_Duration_Hours': evlp_duration_hours,
        'PaO2_Initial': pao2_initial,
        'PaO2_Final': pao2_final,
        'Compliance_Initial': compliance_initial,
        'Compliance_Final': compliance_final,
        'Transplant_Suitability': transplant_suitability,
        'Recipient_Survival_1yr': recipient_survival_1yr
    }
    
    df = pd.DataFrame(data)
    
    # Introduce some missing values/noise for cleaning practice
    mask = np.random.random(n_cases) < 0.05
    df.loc[mask, 'Donor_BMI'] = np.nan
    
    return df

if __name__ == "__main__":
    print("Generating sample EVLP data...")
    df = generate_data()
    
    output_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data', 'raw')
    os.makedirs(output_dir, exist_ok=True)
    
    output_path = os.path.join(output_dir, 'evlp_clinical_data.csv')
    df.to_csv(output_path, index=False)
    print(f"Data saved to {output_path}")
