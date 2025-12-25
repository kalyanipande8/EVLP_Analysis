import streamlit as st
import pandas as pd
import plotly.express as px
import os

# Set page config
st.set_page_config(page_title="EVLP Clinical Analytics Dashboard", layout="wide")

# Title
st.title("🫁 EVLP Clinical Data Analysis Platform")
st.markdown("Interactive dashboard for analyzing Ex Vivo Lung Perfusion (EVLP) cases.")

# Load Data
@st.cache_data
def load_data():
    # Try to load processed data, fallback to raw, fallback to generation
    processed_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data', 'processed', 'evlp_cleaned_data.csv')
    if os.path.exists(processed_path):
        return pd.read_csv(processed_path)
    else:
        st.error("Data not found. Please run data generation and cleaning scripts.")
        return pd.DataFrame()

df = load_data()

if not df.empty:
    # Sidebar Filters
    st.sidebar.header("Filters")
    
    # Date Range
    df['Date'] = pd.to_datetime(df['Date'])
    min_date = df['Date'].min()
    max_date = df['Date'].max()
    
    start_date, end_date = st.sidebar.date_input(
        "Select Date Range",
        [min_date, max_date]
    )
    
    # Gender Filter
    gender_filter = st.sidebar.multiselect(
        "Donor Gender",
        options=df['Donor_Gender'].unique(),
        default=df['Donor_Gender'].unique()
    )
    
    # Filter Data
    mask = (df['Date'] >= pd.to_datetime(start_date)) & \
           (df['Date'] <= pd.to_datetime(end_date)) & \
           (df['Donor_Gender'].isin(gender_filter))
    filtered_df = df[mask]
    
    # KPI Metrics
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Cases", len(filtered_df))
    col2.metric("Avg Donor Age", f"{filtered_df['Donor_Age'].mean():.1f}")
    col3.metric("Suitable for Transplant", f"{(filtered_df['Transplant_Suitability'] == 'Suitable').mean():.1%}")
    col4.metric("1-Year Survival Rate", f"{filtered_df['Recipient_Survival_1yr'].mean():.1%}")
    
    # Charts
    st.subheader("Donor Demographics & Outcomes")
    
    col_left, col_right = st.columns(2)
    
    with col_left:
        fig_age = px.histogram(filtered_df, x="Donor_Age", color="Transplant_Suitability", 
                               title="Donor Age Distribution by Suitability",
                               barmode="overlay")
        st.plotly_chart(fig_age, use_container_width=True)
        
    with col_right:
        fig_cause = px.pie(filtered_df, names="Cause_of_Death", title="Donor Cause of Death")
        st.plotly_chart(fig_cause, use_container_width=True)
        
    st.subheader("EVLP Physiological Parameters")
    
    col_pao2, col_comp = st.columns(2)
    
    with col_pao2:
        fig_pao2 = px.scatter(filtered_df, x="PaO2_Initial", y="PaO2_Final", 
                              color="Transplant_Suitability",
                              title="PaO2: Initial vs Final")
        fig_pao2.add_shape(type="line", x0=0, y0=0, x1=600, y1=600, line=dict(dash="dash", color="gray"))
        st.plotly_chart(fig_pao2, use_container_width=True)
        
    with col_comp:
        fig_comp = px.box(filtered_df, x="Transplant_Suitability", y="Delta_Compliance",
                          title="Change in Compliance by Suitability")
        st.plotly_chart(fig_comp, use_container_width=True)

    # Data Table
    st.subheader("Raw Data View")
    st.dataframe(filtered_df)

else:
    st.info("Please generate data to view the dashboard.")
