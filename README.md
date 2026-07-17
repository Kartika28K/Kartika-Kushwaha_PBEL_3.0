⚡ WattWise AI

Smart Home Energy Consumption Predictor



WattWise AI is a Machine Learning-powered web application that predicts household energy consumption using \*\*live weather data\*\*, \*\*household activity\*\*, and \*\*time-based features\*\*. The application also estimates daily electricity cost and provides personalized energy-saving recommendations.

Live Demo
🔗 Streamlit App:https://kartika28k-kartika-kushwaha-pbel-3-0-app-kskmfu.streamlit.app/

<img width="1000" height="500" alt="Screenshot 2026-07-17 150458" src="https://github.com/user-attachments/assets/2d28994d-6974-4277-bf0c-18ad6ebebe18" />
<img width="1000" height="500" alt="Screenshot 2026-07-17 150510" src="https://github.com/user-attachments/assets/883063f6-b718-401b-ae18-697a89bef354" />




📌 Features



\- 🌦 Live Weather Retrieval (Temperature, Humidity, Wind Speed, Pressure)

\- 🤖 Machine Learning-based Energy Consumption Prediction

\- 🏠 Household Activity Analysis

\- 💰 Daily Electricity Cost Estimation

\- 📊 Consumption Level Classification (Low / Moderate / High)

\- 💡 AI-based Energy Saving Recommendations

\- 🎨 Interactive Streamlit Dashboard



🛠 Tech Stack



\Programming Language

\- Python 3



\Machine Learning

\- Scikit-learn

\- Joblib



\Data Processing

\- Pandas

\- NumPy



\Web Framework

\- Streamlit



\Weather API

\- Open-Meteo API



\Visualization

\- Streamlit Metrics \& Components



📂 Dataset



The model is trained using the \*\*Appliances Energy Prediction Dataset\*\*, which contains:



\- Indoor Temperature

\- Outdoor Temperature

\- Humidity

\- Atmospheric Pressure

\- Wind Speed

\- Lighting Usage

\- Date \& Time Features

\- Appliance Energy Consumption



Target Variable:



\- \*\*Appliances (Wh)\*\*



⚙️ How the Prediction Works

Step 1 — User Input



The user provides:



\- City Name

\- Household Current Activity

\- Electricity Tariff



Step 2 — Live Weather



The application fetches real-time weather data using the Open-Meteo API.



Retrieved parameters include:



\- Temperature

\- Humidity

\- Wind Speed

\- Pressure



Step 3 — Feature Engineering



Current date and time are extracted automatically:



\- Hour

\- Day

\- Month



Household Activity Level is internally mapped to the model's lighting feature:



| Activity Level | Model Value |

|---------------|------------:|

| Low | 0 |

| Moderate | 10 |

| High | 20 |



Step 4 — AI Prediction



The trained Machine Learning model predicts the expected household energy consumption in \*\*Watt-hours (Wh)\*\* using:



\- Household Activity

\- Outdoor Temperature

\- Humidity

\- Pressure

\- Wind Speed

\- Hour

\- Day

\- Month



💰 Electricity Cost Calculation



The predicted energy is converted into daily consumption using the assumption that the prediction represents approximately \*\*10 minutes\*\* of household usage.



Daily Energy



```

Daily Energy (kWh) = (Predicted Wh / 1000) × 144

```



(There are 144 intervals of 10 minutes in one day.)



Daily Cost



```

Daily Cost = Daily Energy × Electricity Tariff

```



The tariff is selected by the user based on their local electricity provider.





💡 Smart Recommendations



Based on:



\- Predicted Energy Consumption

\- Household Activity

\- Weather Conditions

\- Estimated Daily Cost



the application generates personalized recommendations to encourage energy-efficient usage.





🚀 Running the Project



Install dependencies



```bash

pip install -r requirements.txt

```



Run the application



```bash

streamlit run app.py

```

&#x20;📁 Project Structure



```

WattWise-AI/

│

├── app.py

├── requirements.txt

├── models/

│   └── energy\_prediction\_model.pkl

├── README.md

└── assets/



🎯 Future Improvements



\- Appliance-wise Energy Prediction

\- Monthly Electricity Bill Estimation

\- Historical Usage Dashboard

\- Smart Appliance Scheduling

\- Energy Consumption Trends

\- Carbon Footprint Estimation





👩‍💻 Developed By



**Kartika Kushwaha**

AI- Batch 2, IBM-PBEL





📄 License



This project is developed for educational and academic purposes.

