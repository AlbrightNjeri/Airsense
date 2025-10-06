"""
AIRSENSE - Smart Air Quality Monitoring System
A Python-based IoT project for environmental health monitoring
Supports SDG 3 (Good Health) and SDG 13 (Climate Action)
"""

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import time
import random
from datetime import datetime
import csv
import os

# ============================================
# CONFIGURATION AND CONSTANTS
# ============================================

# AQI thresholds and categories
AQI_CATEGORIES = {
    'Good': {'range': (0, 50), 'color': '#00E400', 'description': 'Air quality is satisfactory'},
    'Moderate': {'range': (51, 100), 'color': '#FFFF00', 'description': 'Air quality is acceptable'},
    'Unhealthy for Sensitive Groups': {'range': (101, 150), 'color': '#FF7E00', 'description': 'Sensitive groups may experience health effects'},
    'Unhealthy': {'range': (151, 200), 'color': '#FF0000', 'description': 'Everyone may experience health effects'},
    'Very Unhealthy': {'range': (201, 300), 'color': '#8F3F97', 'description': 'Health alert: everyone may experience serious effects'},
    'Hazardous': {'range': (301, 500), 'color': '#7E0023', 'description': 'Health warning of emergency conditions'}
}

CSV_FILE = 'airsense_data.csv'

# ============================================
# CORE FUNCTIONS
# ============================================

def simulate_sensor_reading():
    """
    Simulates air quality sensor readings (MQ-135 equivalent)
    Returns: PM2.5 concentration in µg/m³
    
    In real implementation, this would read from actual sensor:
    - MQ-135 connected to Raspberry Pi GPIO
    - Reading analog values and converting to concentration
    """
    # Simulate realistic PM2.5 values (0-300 µg/m³)
    # Add some randomness for realistic variation
    base_value = random.uniform(20, 150)
    noise = random.uniform(-10, 10)
    reading = max(0, base_value + noise)
    
    return round(reading, 2)


def calculate_aqi(pm25):
    """
    Calculate Air Quality Index from PM2.5 concentration
    Uses EPA's AQI formula
    
    Args:
        pm25: PM2.5 concentration in µg/m³
    Returns:
        AQI value (integer)
    """
    # PM2.5 breakpoints (concentration ranges)
    pm_breakpoints = [
        (0.0, 12.0, 0, 50),      # Good
        (12.1, 35.4, 51, 100),   # Moderate
        (35.5, 55.4, 101, 150),  # Unhealthy for Sensitive
        (55.5, 150.4, 151, 200), # Unhealthy
        (150.5, 250.4, 201, 300),# Very Unhealthy
        (250.5, 500.4, 301, 500) # Hazardous
    ]
    
    # Find the appropriate breakpoint
    for pm_low, pm_high, aqi_low, aqi_high in pm_breakpoints:
        if pm_low <= pm25 <= pm_high:
            # Linear interpolation formula
            aqi = ((aqi_high - aqi_low) / (pm_high - pm_low)) * (pm25 - pm_low) + aqi_low
            return int(round(aqi))
    
    # If PM2.5 exceeds maximum, return max AQI
    return 500


def get_aqi_category(aqi):
    """
    Determine AQI category based on AQI value
    
    Args:
        aqi: Air Quality Index value
    Returns:
        Dictionary with category info (name, color, description)
    """
    for category, info in AQI_CATEGORIES.items():
        if info['range'][0] <= aqi <= info['range'][1]:
            return {
                'name': category,
                'color': info['color'],
                'description': info['description']
            }
    return {
        'name': 'Hazardous',
        'color': '#7E0023',
        'description': 'Health warning of emergency conditions'
    }


def save_to_csv(timestamp, pm25, aqi, category):
    """
    Save air quality data to CSV file for historical tracking
    
    Args:
        timestamp: Current datetime
        pm25: PM2.5 reading
        aqi: Calculated AQI
        category: AQI category name
    """
    file_exists = os.path.isfile(CSV_FILE)
    
    with open(CSV_FILE, 'a', newline='') as file:
        writer = csv.writer(file)
        
        # Write header if file is new
        if not file_exists:
            writer.writerow(['Timestamp', 'PM2.5', 'AQI', 'Category'])
        
        # Write data
        writer.writerow([timestamp, pm25, aqi, category])


def load_historical_data(max_rows=100):
    """
    Load historical data from CSV file
    
    Args:
        max_rows: Maximum number of recent rows to load
    Returns:
        Pandas DataFrame with historical data
    """
    if os.path.isfile(CSV_FILE):
        df = pd.read_csv(CSV_FILE)
        return df.tail(max_rows)
    return pd.DataFrame(columns=['Timestamp', 'PM2.5', 'AQI', 'Category'])


# ============================================
# STREAMLIT DASHBOARD
# ============================================

def main():
    """
    Main Streamlit application for Airsense dashboard
    """
    # Page configuration
    st.set_page_config(
        page_title="Airsense - Air Quality Monitor",
        page_icon="🌍",
        layout="wide"
    )
    
    # Title and description
    st.title("🌍 Airsense - Smart Air Quality Monitoring System")
    st.markdown("**Real-time air quality monitoring for healthier communities**")
    st.markdown("---")
    
    # Sidebar information
    with st.sidebar:
        st.header("📊 About Airsense")
        st.info("""
        **Purpose:** Monitor air quality in real-time to promote environmental awareness
        
        **UN SDGs Supported:**
        - SDG 3: Good Health and Well-being
        - SDG 13: Climate Action
        
        **Technologies:**
        - Python 3.x
        - Streamlit (Dashboard)
        - Matplotlib (Visualization)
        - CSV (Data Logging)
        """)
        
        st.header("⚙️ Settings")
        auto_refresh = st.checkbox("Auto-refresh (every 3s)", value=True)
        show_graph = st.checkbox("Show Historical Graph", value=True)
    
    # Create placeholders for dynamic content
    metric_cols = st.columns(3)
    status_container = st.container()
    graph_container = st.container()
    data_container = st.container()
    
    # Main monitoring loop
    if auto_refresh:
        # Get current reading
        pm25 = simulate_sensor_reading()
        aqi = calculate_aqi(pm25)
        category_info = get_aqi_category(aqi)
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        # Save to CSV
        save_to_csv(timestamp, pm25, aqi, category_info['name'])
        
        # Display metrics
        with metric_cols[0]:
            st.metric("PM2.5 Concentration", f"{pm25} µg/m³", delta=None)
        
        with metric_cols[1]:
            st.metric("Air Quality Index", aqi, delta=None)
        
        with metric_cols[2]:
            st.metric("Status", category_info['name'], delta=None)
        
        # Display status with color
        with status_container:
            st.markdown(f"""
            <div style="background-color: {category_info['color']}; padding: 20px; border-radius: 10px; text-align: center;">
                <h2 style="color: white; margin: 0;">Air Quality: {category_info['name']}</h2>
                <p style="color: white; margin: 5px 0 0 0;">{category_info['description']}</p>
            </div>
            """, unsafe_allow_html=True)
        
        # Health recommendations
        st.markdown("### 💡 Health Recommendations")
        if aqi <= 50:
            st.success("✅ Air quality is excellent. Perfect for outdoor activities!")
        elif aqi <= 100:
            st.info("ℹ️ Air quality is acceptable. Outdoor activities are generally safe.")
        elif aqi <= 150:
            st.warning("⚠️ Sensitive individuals should limit prolonged outdoor activities.")
        else:
            st.error("🚨 Air quality is poor. Avoid outdoor activities. Use air purifiers indoors.")
        
        # Historical graph
        if show_graph:
            with graph_container:
                st.markdown("### 📈 Historical Air Quality Trends")
                df = load_historical_data()
                
                if not df.empty:
                    fig, ax = plt.subplots(figsize=(10, 4))
                    ax.plot(df.index, df['AQI'], marker='o', linewidth=2, markersize=4, color='#1f77b4')
                    ax.fill_between(df.index, df['AQI'], alpha=0.3, color='#1f77b4')
                    ax.set_xlabel('Reading Number')
                    ax.set_ylabel('AQI Value')
                    ax.set_title('Air Quality Index Over Time')
                    ax.grid(True, alpha=0.3)
                    
                    # Add AQI category background colors
                    ax.axhspan(0, 50, alpha=0.1, color='green')
                    ax.axhspan(51, 100, alpha=0.1, color='yellow')
                    ax.axhspan(101, 150, alpha=0.1, color='orange')
                    ax.axhspan(151, 500, alpha=0.1, color='red')
                    
                    st.pyplot(fig)
                else:
                    st.info("No historical data available yet. Data will appear as readings are collected.")
        
        # Data table
        with data_container:
            st.markdown("### 📋 Recent Readings")
            df = load_historical_data(max_rows=10)
            if not df.empty:
                st.dataframe(df.iloc[::-1], use_container_width=True)  # Reverse to show latest first
            else:
                st.info("No data recorded yet.")
        
        # Auto-refresh
        time.sleep(3)
        st.rerun()
    
    else:
        st.info("👆 Enable 'Auto-refresh' in the sidebar to start monitoring")
        
        # Show historical data even when not auto-refreshing
        with graph_container:
            st.markdown("### 📈 Historical Air Quality Trends")
            df = load_historical_data()
            
            if not df.empty:
                fig, ax = plt.subplots(figsize=(10, 4))
                ax.plot(df.index, df['AQI'], marker='o', linewidth=2, markersize=4, color='#1f77b4')
                ax.fill_between(df.index, df['AQI'], alpha=0.3, color='#1f77b4')
                ax.set_xlabel('Reading Number')
                ax.set_ylabel('AQI Value')
                ax.set_title('Air Quality Index Over Time')
                ax.grid(True, alpha=0.3)
                st.pyplot(fig)


if __name__ == "__main__":
    main()