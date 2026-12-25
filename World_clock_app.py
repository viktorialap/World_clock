import streamlit as st
from datetime import datetime
from zoneinfo import ZoneInfo

st.title("Мировые часы")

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

belt1 = st.selectbox("Откуда переводим:", sorted(cities.keys()))
time1 = st.time_input("Выберите время:")
belt2 = st.selectbox("Куда переводим:", sorted(cities.keys()))

if st.button("Перевести время"):
    now = datetime.now()
    tz1 = ZoneInfo(cities[belt1])
    dt1 = datetime(now.year, now.month, now.day, time1.hour, time1.minute, tzinfo=tz1)
    tz2 = ZoneInfo(cities[belt2])
    dt2 = dt1.astimezone(tz2)

    st.metric(
        label=f"{belt1} ({time1.strftime('%H:%M')}) → {belt2}",
        value=dt2.strftime("%H:%M")
    )
