# EVLP Clinical Data Analysis Platform

## Project Overview
This project focuses on the analysis of Ex Vivo Lung Perfusion (EVLP) clinical data. It aims to streamline data collection and validation for over 1,200 EVLP cases, analyzing donor demographics and recipient outcomes.

## Features
- **Data Cleaning & Validation**: Automated scripts to process raw clinical data.
- **Clinical Analytics**: Analysis of donor demographics and recipient outcomes.
- **Visualization**: Interactive dashboards to support clinical decision-making.

## Structure
- `data/`: Contains raw and processed data.
- `notebooks/`: Jupyter notebooks for exploratory data analysis (EDA).
- `src/`: Python source code for data generation and processing.
- `dashboards/`: Code for interactive dashboards (Streamlit).

## Setup
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Generate sample data:
   ```bash
   python src/generate_sample_data.py
   ```
3. Run the dashboard:
   ```bash
   streamlit run dashboards/app.py
   ```
