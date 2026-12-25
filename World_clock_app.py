import streamlit as st
from datetime import datetime
from zoneinfo import ZoneInfo

st.title("Мировые часы")

cities = {
    "мск": "Europe/Moscow",
    "москва": "Europe/Moscow",
    "спб": "Europe/Moscow",
    "питер": "Europe/Moscow",
    "воронеж": "Europe/Moscow",
    "врн": "Europe/Moscow",
    "екб": "Asia/Yekaterinburg",
    "екатеринбург": "Asia/Yekaterinburg",
    "нск": "Asia/Novosibirsk",
    "новосибирск": "Asia/Novosibirsk",
    "владивосток": "Asia/Vladivostok",
    "калининград": "Europe/Kaliningrad",
    "нй": "America/New_York",
    "нью-йорк": "America/New_York",
    "ла": "America/Los_Angeles",
    "лос-анджелес": "America/Los_Angeles",
    "лондон": "Europe/London",
    "париж": "Europe/Paris",
    "берлин": "Europe/Berlin",
    "стамбул": "Europe/Istanbul",
    "дубай": "Asia/Dubai",
    "пекин": "Asia/Shanghai",
    "токио": "Asia/Tokyo",
    "сеул": "Asia/Seoul"
}

full_names = {
    "мск": "Москва",
    "москва": "Москва",
    "спб": "Санкт-Петербург",
    "питер": "Санкт-Петербург",
    "воронеж": "Воронеж",
    "врн": "Воронеж",
    "екб": "Екатеринбург",
    "екатеринбург": "Екатеринбург",
    "нск": "Новосибирск",
    "новосибирск": "Новосибирск",
    "владивосток": "Владивосток",
    "калининград": "Калининград",
    "нй": "Нью-Йорк",
    "нью-йорк": "Нью-Йорк",
    "ла": "Лос-Анджелес",
    "лос-анджелес": "Лос-Анджелес",
    "лондон": "Лондон",
    "париж": "Париж",
    "берлин": "Берлин",
    "стамбул": "Стамбул",
    "дубай": "Дубай",
    "пекин": "Пекин",
    "токио": "Токио",
    "сеул": "Сеул"
}

belt1 = st.selectbox("Откуда переводим:", list(cities.keys()))
time1 = st.time_input("Выберите время:")
belt2 = st.selectbox("Куда переводим:", list(cities.keys()))

if st.button("Перевести время"):
    now = datetime.now()
    tz1 = ZoneInfo(cities[belt1])
    dt1 = datetime(now.year, now.month, now.day, time1.hour, time1.minute, tzinfo=tz1)
    tz2 = ZoneInfo(cities[belt2])
    dt2 = dt1.astimezone(tz2)

    st.metric(
        label=f"{full_names[belt1]} ({time1.strftime('%H:%M')}) → {full_names[belt2]}",
        value=dt2.strftime("%H:%M")
    )
