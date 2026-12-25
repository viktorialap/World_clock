import streamlit as st
from datetime import datetime
from zoneinfo import ZoneInfo

st.set_page_config(page_title="WORLD CLOCK 84", page_icon="📟", layout="centered")

# Добавляем неоновое свечение, жёсткие рамки и эффект ретро-монитора
st.markdown("""
<style>
    .stApp {
        background-color: #030805;
        background-image: linear-gradient(rgba(0, 255, 102, 0.04) 50%, rgba(0, 0, 0, 0.25) 50%);
        background-size: 100% 4px;
    }
    h1, h2, h3, label, p, .stMetric {
        font-family: 'Courier New', Courier, monospace !important;
        text-shadow: 0 0 6px rgba(0, 255, 102, 0.7);
    }
    div[data-testid="stMetric"], div[data-baseweb="select"] > div, input {
        border: 1px solid #00FF66 !important;
        border-radius: 0px !important;
        box-shadow: 0 0 8px rgba(0, 255, 102, 0.25);
    }
    .stButton > button {
        background-color: #030805 !important;
        color: #00FF66 !important;
        border: 2px solid #00FF66 !important;
        border-radius: 0px !important;
        font-family: 'Courier New', Courier, monospace !important;
        font-weight: bold !important;
        text-shadow: 0 0 6px #00FF66;
        box-shadow: 0 0 10px rgba(0, 255, 102, 0.4);
        width: 100%;
    }
    .stButton > button:hover {
        background-color: #00FF66 !important;
        color: #030805 !important;
        text-shadow: none;
    }
    .retro-box {
        border: 2px solid #00FF66;
        padding: 15px;
        margin-bottom: 20px;
        box-shadow: 0 0 12px rgba(0, 255, 102, 0.3);
        background-color: rgba(8, 20, 13, 0.85);
    }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="retro-box">
    <p style="margin:0; font-size: 13px;">&gt; This connection is monitored for time sync.</p>
    <h1 style="margin: 5px 0 0 0; font-size: 32px;">WORLD CLOCK // 84</h1>
    <p style="margin:0; font-size: 12px; color: #00CCFF;">СИСТЕМА МИРОВОГО ВРЕМЕНИ v1.984</p>
</div>
""", unsafe_allow_html=True)

cities = {
    "Берлин": "Europe/Berlin",
    "Владивосток": "Asia/Vladivostok",
    "Воронеж": "Europe/Moscow",
    "Дубай": "Asia/Dubai",
    "Екатеринбург": "Asia/Yekaterinburg",
    "Калининград": "Europe/Kaliningrad",
    "Лондон": "Europe/London",
    "Лос-Анджелес": "America/Los_Angeles",
    "Москва": "Europe/Moscow",
    "Новосибирск": "Asia/Novosibirsk",
    "Нью-Йорк": "America/New_York",
    "Париж": "Europe/Paris",
    "Пекин": "Asia/Shanghai",
    "Санкт-Петербург": "Europe/Moscow",
    "Сеул": "Asia/Seoul",
    "Стамбул": "Europe/Istanbul",
    "Токио": "Asia/Tokyo"
}

col1, col2 = st.columns(2)
with col1:
    belt1 = st.selectbox("> ОТКУДА ПЕРЕВОДИМ:", sorted(cities.keys()))
with col2:
    belt2 = st.selectbox("> КУДА ПЕРЕВОДИМ:", sorted(cities.keys()))

time1 = st.time_input("> ВВЕДИТЕ ВРЕМЯ:")

if st.button("[ ЗАПУСТИТЬ ПЕРЕВОД ВРЕМЕНИ ]"):
    now = datetime.now()
    tz1 = ZoneInfo(cities[belt1])
    dt1 = datetime(now.year, now.month, now.day, time1.hour, time1.minute, tzinfo=tz1)
    tz2 = ZoneInfo(cities[belt2])
    dt2 = dt1.astimezone(tz2)

    st.markdown(f"""
    <div class="retro-box" style="margin-top: 20px;">
        <p style="margin:0; color: #00CCFF;">&gt; СТАТУС: СИНХРОНИЗАЦИЯ ЗАВЕРШЕНА</p>
        <p style="margin:5px 0;">{belt1.upper()} ({time1.strftime('%H:%M')}) ➔ {belt2.upper()}</p>
        <h2 style="margin:0; font-size: 42px;">{dt2.strftime('%H:%M')}</h2>
    </div>
    """, unsafe_allow_html=True)
