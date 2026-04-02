import streamlit as st
import pandas as pd
from sklearn.linear_model import LogisticRegression
import random

st.set_page_config(page_title="Rain Predictor", layout="centered")

data = pd.DataFrame({
    'temp':[30,32,28,35,25,27,31,29],
    'humidity':[70,60,90,50,95,85,65,80],
    'wind':[10,12,8,15,7,9,11,10],
    'rain':[1,0,1,0,1,0,0,1]
})

X = data[['temp','humidity','wind']]
y = data['rain']

model = LogisticRegression()
model.fit(X,y)

if "temp" not in st.session_state:
    st.session_state.temp = 30
if "humidity" not in st.session_state:
    st.session_state.humidity = 70
if "wind" not in st.session_state:
    st.session_state.wind = 10

def update_temp_slider():
    st.session_state.temp = st.session_state.temp_input

def update_temp_input():
    st.session_state.temp_input = st.session_state.temp

def update_humidity_slider():
    st.session_state.humidity = st.session_state.hum_input

def update_humidity_input():
    st.session_state.hum_input = st.session_state.humidity

def update_wind_slider():
    st.session_state.wind = st.session_state.wind_input

def update_wind_input():
    st.session_state.wind_input = st.session_state.wind

st.title("🌧️ Rain Tomorrow Predictor")
st.write("### Enter Weather Details")

col1, col2 = st.columns([3,1])
with col1:
    st.slider("Temperature 🌡️", 0, 50, key="temp", on_change=update_temp_input)
with col2:
    st.number_input("", min_value=0, max_value=50, key="temp_input", on_change=update_temp_slider)

col3, col4 = st.columns([3,1])
with col3:
    st.slider("Humidity 💧", 0, 100, key="humidity", on_change=update_humidity_input)
with col4:
    st.number_input("", min_value=0, max_value=100, key="hum_input", on_change=update_humidity_slider)

col5, col6 = st.columns([3,1])
with col5:
    st.slider("Wind Speed 🌬️", 0, 30, key="wind", on_change=update_wind_input)
with col6:
    st.number_input("", min_value=0, max_value=30, key="wind_input", on_change=update_wind_slider)

temp = st.session_state.temp
humidity = st.session_state.humidity
wind = st.session_state.wind

if st.button("Predict"):
    pred = model.predict([[temp, humidity, wind]])

    if pred[0] == 1:
        drops_html = ""
        used_positions = set()

        for _ in range(40):
            left = random.randint(1, 95)
            while left in used_positions:
                left = random.randint(1, 95)
            used_positions.add(left)

            duration = round(random.uniform(0.8, 1.5), 2)
            delay = round(random.uniform(0, 0.5), 2)

            drops_html += f'<div class="drop" style="left:{left}%; animation-duration:{duration}s; animation-delay:{delay}s;"></div>'

        st.markdown(f"""
        <style>
        .stApp {{
            background: linear-gradient(135deg, #0f2027, #203a43, #2c5364);
        }}
        .rain {{
            position: fixed;
            width: 100%;
            height: 100%;
            top: 0;
            left: 0;
            pointer-events: none;
        }}
        .drop {{
            position: absolute;
            top: -20px;
            width: 2px;
            height: 18px;
            background: #00bfff;
            animation-name: fall;
            animation-timing-function: linear;
            animation-fill-mode: forwards;
        }}
        @keyframes fall {{
            to {{
                transform: translateY(100vh);
                opacity: 0;
            }}
        }}
        </style>

        <div class="rain">
        {drops_html}
        </div>

        <h2 style='text-align:center; color:#00bfff;'>🌧️ Rain Tomorrow</h2>
        """, unsafe_allow_html=True)

    else:
        st.markdown("""
        <style>
        .stApp {
            background: linear-gradient(135deg, #f7971e, #ffd200);
        }
        </style>
        <h2 style='text-align:center; color:#000000;'>☀️ No Rain Tomorrow</h2>
        """, unsafe_allow_html=True)