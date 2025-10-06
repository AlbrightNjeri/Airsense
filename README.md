# AIRSENSE: Smart Air Quality Monitoring System
## Project Report & Documentation

---

## 1. Executive Summary

**Airsense** is a Python-based Internet of Things (IoT) environmental monitoring system designed to track and visualize real-time air quality data. The system promotes environmental awareness and public health by providing accessible, actionable information about air pollution levels in communities.

### Purpose
The primary goal of Airsense is to empower individuals, schools, and communities to monitor air quality in their environment, enabling informed decisions about outdoor activities and health precautions. By making air quality data transparent and easy to understand, Airsense contributes to creating healthier living spaces.

---

## 2. United Nations Sustainable Development Goals (SDGs)

Airsense directly supports two critical UN SDGs:

### **SDG 3: Good Health and Well-being**
Air pollution is one of the leading environmental causes of premature death worldwide. Airsense helps protect public health by:
- Providing real-time warnings about unhealthy air quality conditions
- Enabling vulnerable populations (children, elderly, those with respiratory conditions) to take preventive measures
- Raising awareness about the health impacts of air pollution

### **SDG 13: Climate Action**
Climate change and air quality are intrinsically linked. Airsense contributes to climate action by:
- Creating environmental awareness through continuous monitoring
- Generating data that can inform local climate policies
- Encouraging community engagement with environmental issues
- Providing evidence for the need to reduce emissions

---

## 3. Technical Implementation

### **Python Libraries Used**

| Library | Purpose |
|---------|---------|
| **streamlit** | Web-based dashboard interface with real-time updates |
| **tkinter** | Native desktop GUI application |
| **matplotlib** | Data visualization and trend graphs |
| **pandas** | Data manipulation and historical analysis |
| **csv** | Data logging and persistent storage |
| **datetime** | Timestamp generation for readings |
| **random** | Sensor simulation (replaced by actual sensor in production) |

### **Hardware Integration (Production Setup)**
In a real-world deployment, Airsense would interface with:
- **MQ-135 Air Quality Sensor**: Detects CO2, ammonia, benzene, smoke, and other pollutants
- **Raspberry Pi or Arduino**: Microcontroller for sensor data acquisition
- **GPIO Pins**: Hardware interface for sensor connections
- **Power Supply**: 5V USB power or battery pack for portable deployment

---

## 4. How Airsense Works

### **System Architecture**

```
[Air Quality Sensor (MQ-135)] 
         ↓
[Analog-to-Digital Conversion]
         ↓
[PM2.5 Concentration Reading (µg/m³)]
         ↓
[AQI Calculation Algorithm (EPA Formula)]
         ↓
[Category Classification]
         ↓
[Visual Dashboard Display] + [Data Logging to CSV]
```

### **Step-by-Step Operation**

1. **Sensor Reading**: The MQ-135 sensor continuously monitors air quality, detecting particulate matter (PM2.5) concentration in micrograms per cubic meter (µg/m³).

2. **Data Acquisition**: The Raspberry Pi reads the analog sensor values through GPIO pins and converts them to digital readings.

3. **AQI Calculation**: The system uses the EPA's Air Quality Index formula to convert PM2.5 concentration into a standardized AQI value (0-500 scale).

4. **Category Assignment**: Based on the AQI value, the system assigns a health category:
   - **Good (0-50)**: Air quality is satisfactory
   - **Moderate (51-100)**: Air quality is acceptable
   - **Unhealthy for Sensitive Groups (101-150)**: Sensitive individuals may experience effects
   - **Unhealthy (151-200)**: Everyone may experience health effects
   - **Very Unhealthy (201-300)**: Health alert conditions
   - **Hazardous (301-500)**: Emergency conditions

5. **Visual Display**: The dashboard presents data through:
   - Large, color-coded status indicators
   - Real-time metric displays (PM2.5, AQI, Status)
   - Historical trend graphs showing AQI changes over time
   - Health recommendations based on current conditions

6. **Data Logging**: Every reading is automatically saved to a CSV file with timestamp, allowing for:
   - Long-term trend analysis
   - Historical comparisons
   - Export for research or reporting purposes

### **AQI Calculation Formula**

The system uses linear interpolation based on EPA breakpoints:

```
AQI = ((AQI_high - AQI_low) / (PM_high - PM_low)) × (PM_measured - PM_low) + AQI_low
```

**Example:**
- If PM2.5 = 55 µg/m³ (falls in 35.5-55.4 range)
- Corresponding AQI range: 101-150
- Calculated AQI ≈ 137 (Unhealthy for Sensitive Groups)

---

## 5. Real-World Benefits

### **For Communities**
- **Public Health Protection**: Early warnings allow residents to take protective measures (staying indoors, using masks, closing windows)
- **Environmental Awareness**: Continuous monitoring raises consciousness about local pollution sources
- **Community Engagement**: Shared data fosters collective action on air quality issues

### **For Educational Institutions**
- **Student Safety**: Schools can adjust outdoor activities based on real-time air quality
- **STEM Education**: Hands-on learning tool for environmental science, data analysis, and IoT
- **Research Projects**: Students can conduct air quality studies and correlate with factors like traffic, weather

### **For Urban Planning**
- **Policy Decisions**: Data-driven evidence for implementing pollution control measures
- **Hotspot Identification**: Pinpoint areas with consistently poor air quality
- **Intervention Effectiveness**: Measure impact of environmental policies

### **For Healthcare**
- **Patient Care**: Doctors can advise vulnerable patients (asthma, COPD) based on local air quality
- **Preventive Medicine**: Proactive health warnings reduce respiratory illness incidents
- **Epidemiology**: Long-term data helps study correlations between air quality and health outcomes

---

## 6. Example Outputs

### **Console Output (Simulation Mode)**
```
=== AIRSENSE Air Quality Monitor ===
Timestamp: 2025-10-06 14:23:15
PM2.5 Concentration: 45.3 µg/m³
Air Quality Index: 123
Status: Unhealthy for Sensitive Groups
Recommendation: Sensitive individuals should limit prolonged outdoor activities
---
Timestamp: 2025-10-06 14:23:18
PM2.5 Concentration: 28.7 µg/m³
Air Quality Index: 86
Status: Moderate
Recommendation: Air quality is acceptable for most people
---
```
![Air Quality Chart Screenshot](images/air_quality_chart.png)

### **Dashboard Display**
- **Streamlit Web Interface**: Modern, responsive dashboard accessible from any browser
  - Real-time metrics with color-coded status
  - Interactive historical graphs
  - Health recommendations
  - Data export functionality
  - ![Dashboard Screenshot](images/dashboard_view.png)

### **CSV Data Log Format**
```csv
Timestamp,PM2.5,AQI,Category
2025-10-06 14:23:15,45.3,123,Unhealthy for Sensitive Groups
2025-10-06 14:23:18,28.7,86,Moderate
2025-10-06 14:23:21,62.1,153,Unhealthy
2025-10-06 14:23:24,35.8,101,Unhealthy for Sensitive Groups
```

---

## 7. Installation & Setup

### **Software Requirements**
```bash
# Install required Python packages
pip install streamlit pandas matplotlib

```

### **Running the Application**

**Option 1: Streamlit Dashboard**
```bash
streamlit run airsense_streamlit.py
```
Then open browser to `http://localhost:8501`

8. Advanced Features & Extensions
Cloud Integration

ThingSpeak Integration: Upload data to cloud for remote monitoring

pythonimport requests
API_KEY = 'your_thingspeak_key'
url = f'https://api.thingspeak.com/update?api_key={API_KEY}&field1={aqi}'
requests.get(url)
Multi-Sensor Network
Deploy multiple Airsense units across a city to create an air quality heatmap:

Each unit reports to a central database
Web dashboard displays city-wide air quality map
Identify pollution hotspots and patterns

Machine Learning Integration
Predict future air quality trends:
pythonfrom sklearn.ensemble import RandomForestRegressor
import numpy as np

# Train on historical data
X = historical_data[['hour', 'day_of_week', 'temperature', 'humidity']]
y = historical_data['aqi']
model = RandomForestRegressor()
model.fit(X, y)

# Predict next hour's AQI
prediction = model.predict(current_conditions)

## 9. Code Logic Summary

### **Core Algorithm Flow**

1. **Sensor Simulation/Reading**
   - Generates realistic PM2.5 values (0-300 µg/m³)
   - Adds noise for realistic variation
   - In production: reads from actual MQ-135 sensor

2. **AQI Calculation**
   - Uses EPA's breakpoint table
   - Applies linear interpolation formula
   - Returns standardized AQI value (0-500)

3. **Category Determination**
   - Compares AQI to threshold ranges
   - Assigns health category and color code
   - Provides appropriate health recommendations

4. **Data Visualization**
   - Updates real-time dashboard metrics
   - Plots historical trends on graph
   - Color-codes status indicators

5. **Data Persistence**
   - Appends each reading to CSV file
   - Maintains historical record
   - Enables long-term analysis

### **Key Design Decisions**

- **Modular Functions**: Each component (reading, calculation, display) is separate for easy testing and modification
- **Configurable Thresholds**: AQI categories can be adjusted based on local standards
- **User-Friendly Interface**: Color coding and clear text make data accessible to non-experts
- **Lightweight**: Minimal dependencies for easy deployment on resource-constrained devices

---

## 10. Future Enhancements

1. **Additional Sensors**: Integrate CO2, temperature, humidity, and ozone sensors for comprehensive environmental monitoring

2. **Mobile Application**: Develop iOS/Android apps for on-the-go monitoring

3. **Public API**: Allow third-party applications to access air quality data

4. **Social Features**: Enable users to share data and compare with neighbors

5. **AI-Powered Insights**: Provide personalized recommendations based on user health conditions and local patterns

6. **Energy Efficiency**: Implement sleep modes and solar power for sustainable operation

7. **Calibration Tools**: Auto-calibration routines to maintain sensor accuracy over time

---

## 11. Conclusion

Airsense demonstrates how accessible technology can address critical environmental and health challenges. By combining affordable sensors, open-source software, and user-friendly interfaces, the system makes air quality monitoring available to everyone—not just government agencies and research institutions.

The project's alignment with UN SDGs 3 and 13 reflects a commitment to using technology for social good. As air pollution continues to affect billions of people worldwide, tools like Airsense become essential for:
- **Protecting public health** through early warnings
- **Empowering communities** with environmental data
- **Driving policy change** through evidence-based advocacy
- **Educating future generations** about environmental responsibility

**Airsense is more than a monitoring system—it's a step toward a healthier, more sustainable future.**

---

## 12. References & Resources

- **EPA Air Quality Index**: https://www.airnow.gov/aqi/aqi-basics/
- **WHO Air Quality Guidelines**: https://www.who.int/news-room/fact-sheets/detail/ambient-(outdoor)-air-quality-and-health
- **MQ-135 Sensor Datasheet**: Technical specifications for sensor implementation
- **Raspberry Pi GPIO Documentation**: https://www.raspberrypi.org/documentation/
- **Python Documentation**: https://docs.python.org/

---

**Project by**: Albright Njeri Njoroge  
**Date**: October 2025  
**Version**: 1.0  
**License**: Open Source (MIT License)