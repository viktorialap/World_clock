import json
import streamlit as st
import streamlit.components.v1 as components
from datetime import datetime
from zoneinfo import ZoneInfo

st.set_page_config(page_title="WORLD CLOCK", page_icon="📟", layout="centered")

st.markdown("""
<style>
    .stApp {
        background-color: #030805;
        background-image: linear-gradient(rgba(0, 255, 102, 0.04) 50%, rgba(0, 0, 0, 0.25) 50%);
        background-size: 100% 4px;
    }
    h1, h2, h3, label, p, div { font-family: 'Courier New', Courier, monospace !important; }
    h1, h2, h3, label { text-shadow: 0 0 6px rgba(0, 255, 102, 0.65); }
    div[data-baseweb="select"] > div, input {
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
        margin-bottom: 15px;
        box-shadow: 0 0 12px rgba(0, 255, 102, 0.3);
        background-color: rgba(8, 20, 13, 0.9);
    }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="retro-box">
    <h1 style="margin: 0; font-size: 32px; color: #00FF66;">WORLD CLOCK</h1>
    <p style="margin: 5px 0 0 0; font-size: 13px; color: #00FFFF;">ИНТЕРАКТИВНЫЙ 8-БИТНЫЙ ТЕРМИНАЛ ВРЕМЕНИ</p>
</div>
""", unsafe_allow_html=True)

cities_data = {
    "Алматы": ("Asia/Almaty", 220, 56, "#FFE600", "Казахстан • Финансовый центр у гор Алатау"),
    "Бангкок": ("Asia/Bangkok", 244, 86, "#FF3366", "Таиланд • Крупный хаб Юго-Восточной Азии"),
    "Берлин": ("Europe/Berlin", 174, 48, "#00FFFF", "Германия • Технологический центр Европы"),
    "Буэнос-Айрес": ("America/Argentina/Buenos_Aires", 116, 134, "#FFE600", "Аргентина • Южная столица на заливе Ла-Плата"),
    "Владивосток": ("Asia/Vladivostok", 272, 54, "#00FF66", "Россия • Тихоокеанский порт Дальнего Востока"),
    "Воронеж": ("Europe/Moscow", 193, 48, "#00FF66", "Россия • Научный центр Черноземья"),
    "Дели": ("Asia/Kolkata", 224, 73, "#FFE600", "Индия • Историческая столица Южной Азии"),
    "Дубай": ("Asia/Dubai", 206, 75, "#FF3366", "ОАЭ • Деловой центр Ближнего Востока"),
    "Екатеринбург": ("Asia/Yekaterinburg", 212, 42, "#00FF66", "Россия • Столица Урала на границе частей света"),
    "Каир": ("Africa/Cairo", 187, 72, "#FFE600", "Египет • Крупнейший мегаполис Африки"),
    "Калининград": ("Europe/Kaliningrad", 180, 46, "#00FF66", "Россия • Самый западный балтийский порт"),
    "Киев": ("Europe/Kyiv", 187, 49, "#00FFFF", "Украина • Древний город на берегах Днепра"),
    "Лондон": ("Europe/London", 163, 49, "#00FFFF", "Великобритания • Нулевой меридиан мира"),
    "Лос-Анджелес": ("America/Los_Angeles", 68, 66, "#FF3366", "США • Столица кино на Тихом океане"),
    "Мехико": ("America/Mexico_City", 82, 80, "#FFE600", "Мексика • Высокогорный мегаполис"),
    "Минск": ("Europe/Moscow", 185, 46, "#00FFFF", "Беларусь • IT-хаб Восточной Европы"),
    "Москва": ("Europe/Moscow", 191, 45, "#00FF66", "Россия • Крупнейший мегаполис Европы"),
    "Новосибирск": ("Asia/Novosibirsk", 230, 44, "#00FF66", "Россия • Научная столица Сибири"),
    "Нью-Йорк": ("America/New_York", 102, 60, "#FF3366", "США • Деловой центр Восточного побережья"),
    "Париж": ("Europe/Paris", 166, 51, "#00FFFF", "Франция • Европейский центр искусства и науки"),
    "Пекин": ("Asia/Shanghai", 258, 60, "#FF3366", "Китай • Технологический гигант Азии"),
    "Рейкьявик": ("Atlantic/Reykjavik", 147, 34, "#BD00FF", "Исландия • Самая северная столица мира"),
    "Рио-де-Жанейро": ("America/Sao_Paulo", 128, 118, "#FFE600", "Бразилия • Атлантический порт Южной Америки"),
    "Санкт-Петербург": ("Europe/Moscow", 186, 41, "#00FF66", "Россия • Северная столица на берегах Невы"),
    "Сеул": ("Asia/Seoul", 267, 63, "#BD00FF", "Южная Корея • Лидер цифровых технологий"),
    "Сидней": ("Australia/Sydney", 281, 126, "#00FFFF", "Австралия • Крупнейший город Океании"),
    "Сингапур": ("Asia/Singapore", 246, 97, "#BD00FF", "Сингапур • Город-государство на экваторе"),
    "Стамбул": ("Europe/Istanbul", 186, 59, "#FFE600", "Турция • Город сразу в Европе и Азии"),
    "Токио": ("Asia/Tokyo", 278, 65, "#BD00FF", "Япония • Самая населённая агломерация мира"),
    "Торонто": ("America/Toronto", 99, 56, "#FF3366", "Канада • Экономический центр на озере Онтарио")
}
sorted_cities = sorted(cities_data.keys())

if "belt1" not in st.session_state:
    st.session_state["belt1"] = "Москва"
if "belt2" not in st.session_state:
    st.session_state["belt2"] = "Нью-Йорк"

clicked_city = st.query_params.get("city")
clicked_target = st.query_params.get("target")
if clicked_city in cities_data and clicked_target in ("1", "2"):
    st.session_state[f"belt{clicked_target}"] = clicked_city
    st.query_params.clear()

col1, col2 = st.columns(2)
with col1:
    belt1 = st.selectbox("> ОТКУДА ПЕРЕВОДИМ:", sorted_cities, key="belt1")
with col2:
    belt2 = st.selectbox("> КУДА ПЕРЕВОДИМ:", sorted_cities, key="belt2")

col_time, col_target = st.columns([1, 1])
with col_time:
    time1 = st.time_input("> ВВЕДИТЕ ВРЕМЯ:")
with col_target:
    click_mode = st.radio("> КЛИК ПО КАРТЕ МЕНЯЕТ:", ["Откуда (Зелёный)", "Куда (Голубой)"], horizontal=True)

target_slot = "1" if "Откуда" in click_mode else "2"

now_utc = datetime.now(ZoneInfo("UTC"))
cities_payload = []
for name, (tz_name, cx, cy, color, desc) in cities_data.items():
    local_dt = now_utc.astimezone(ZoneInfo(tz_name))
    off = local_dt.strftime("%z")
    cities_payload.append({
        "name": name, "x": cx, "y": cy, "color": color, "desc": desc,
        "utc": f"UTC{off[:3]}:{off[3:]}", "now": local_dt.strftime("%H:%M")
    })

cities_json = json.dumps(cities_payload, ensure_ascii=False)

map_html = f"""<!DOCTYPE html>
<html><head><style>
  body {{ margin:0; padding:0; background:transparent; font-family:'Courier New',monospace; color:#00FF66; user-select:none; }}
  .wrap {{ position:relative; border:2px solid #00FF66; background:#020604; padding:10px; box-shadow:0 0 12px rgba(0,255,102,0.3); }}
  .hdr {{ display:flex; justify-content:space-between; font-size:11px; color:#00FFFF; margin-bottom:6px; }}
  svg {{ width:100%; height:auto; display:block; background:#030A07; border:1px solid #00FF66; }}
  .node {{ cursor:pointer; }}
  .node:hover {{ stroke:#FFFFFF; stroke-width:1.5; }}
  @keyframes blink {{ 0%,100% {{ opacity:1; }} 50% {{ opacity:0.25; }} }}
  .blink {{ animation:blink 1s infinite; }}
  #tt {{ display:none; position:absolute; background:rgba(3,12,8,0.96); border:2px solid #00FFFF; box-shadow:0 0 12px rgba(0,255,255,0.5); padding:8px 10px; font-size:12px; max-width:230px; pointer-events:none; z-index:100; }}
</style></head><body>
<div class="wrap" id="box">
  <div class="hdr"><span>&gt; 8-BIT WORLD RADAR [30 УЗЛОВ]</span><span>НАВЕДИ: СВОДКА • КЛИК: ВЫБОР</span></div>
  <svg viewBox="30 15 275 145">
    <g stroke="#00FF66" stroke-width="0.2" stroke-opacity="0.2">
      <line x1="30" y1="50" x2="305" y2="50"/><line x1="30" y1="85" x2="305" y2="85"/><line x1="30" y1="120" x2="305" y2="120"/>
      <line x1="100" y1="15" x2="100" y2="160"/><line x1="170" y1="15" x2="170" y2="160"/><line x1="240" y1="15" x2="240" y2="160"/>
    </g>
    <g fill="#260A14" stroke="#FF3366" stroke-width="0.7">
      <rect x="45" y="30" width="50" height="12"/><rect x="55" y="42" width="55" height="14"/><rect x="62" y="56" width="45" height="12"/><rect x="72" y="68" width="22" height="10"/><rect x="85" y="78" width="12" height="8"/>
    </g>
    <rect x="112" y="22" width="24" height="14" fill="#1B0A2B" stroke="#BD00FF" stroke-width="0.7"/>
    <g fill="#262106" stroke="#FFE600" stroke-width="0.7">
      <rect x="102" y="90" width="26" height="14"/><rect x="106" y="104" width="30" height="18"/><rect x="110" y="122" width="20" height="18"/><rect x="112" y="140" width="10" height="16"/>
    </g>
    <g fill="#062426" stroke="#00FFFF" stroke-width="0.7">
      <rect x="158" y="36" width="36" height="10"/><rect x="156" y="46" width="40" height="14"/>
    </g>
    <g fill="#262106" stroke="#FFE600" stroke-width="0.7">
      <rect x="154" y="66" width="42" height="16"/><rect x="162" y="82" width="38" height="22"/><rect x="172" y="104" width="24" height="24"/><rect x="202" y="108" width="6" height="12"/>
    </g>
    <g fill="#0A2615" stroke="#00FF66" stroke-width="0.7">
      <rect x="196" y="32" width="86" height="16"/><rect x="196" y="48" width="80" height="18"/><rect x="202" y="66" width="62" height="14"/><rect x="222" y="80" width="32" height="12"/><rect x="276" y="58" width="6" height="14"/>
    </g>
    <g fill="#1B0A2B" stroke="#BD00FF" stroke-width="0.7">
      <rect x="252" y="108" width="32" height="20"/><rect x="288" y="132" width="8" height="6"/>
    </g>
    <g id="layer"></g>
  </svg>
  <div id="tt"><div id="tt-n" style="font-weight:bold;color:#FFE600;"></div><div id="tt-t" style="color:#00FF66;font-weight:bold;margin:2px 0;"></div><div id="tt-d" style="color:#C8FFE0;font-size:11px;"></div></div>
</div>
<script>
const cities = {cities_json};
const sFrom = "{belt1}", sTo = "{belt2}", slot = "{target_slot}";
const layer = document.getElementById("layer"), tt = document.getElementById("tt"), box = document.getElementById("box");
const ns = "http://w3.org";
const c1 = cities.find(c => c.name === sFrom), c2 = cities.find(c => c.name === sTo);
if (c1 && c2) {{
  const l = document.createElementNS(ns, "line");
  l.setAttribute("x1", c1.x); l.setAttribute("y1", c1.y); l.setAttribute("x2", c2.x); l.setAttribute("y2", c2.y);
  l.setAttribute("stroke", "#FFFFFF"); l.setAttribute("stroke-width", "1"); l.setAttribute("stroke-dasharray", "3,2");
  layer.appendChild(l);
}}
cities.forEach(c => {{
  const isF = c.name === sFrom, isT = c.name === sTo, act = isF || isT, sz = act ? 6 : 3.6;
  const r = document.createElementNS(ns, "rect");
  r.setAttribute("x", c.x - sz/2); r.setAttribute("y", c.y - sz/2); r.setAttribute("width", sz); r.setAttribute("height", sz);
  r.setAttribute("fill", isF ? "#00FF66" : (isT ? "#00FFFF" : c.color));
  r.setAttribute("class", act ? "node blink" : "node");
  r.addEventListener("mousemove", e => {{
    const b = box.getBoundingClientRect();
    document.getElementById("tt-n").textContent = c.name.toUpperCase() + " (" + c.utc + ")";
    document.getElementById("tt-t").textContent = "СЕЙЧАС: " + c.now;
    document.getElementById("tt-d").textContent = c.desc;
    tt.style.display = "block";
    let lx = e.clientX - b.left + 12, ty = e.clientY - b.top - 10;
    if (lx + 235 > b.width) lx = e.clientX - b.left - 235;
    if (ty + 85 > b.height) ty = b.height - 90;
    tt.style.left = Math.max(5, lx) + "px"; tt.style.top = Math.max(5, ty) + "px";
  }});
  r.addEventListener("mouseleave", () => {{ tt.style.display = "none"; }});
  r.addEventListener("click", () => {{
    const u = new URL(window.parent.location.href);
    u.searchParams.set("city", c.name); u.searchParams.set("target", slot);
    window.parent.location.href = u.toString();
  }});
  layer.appendChild(r);
  if (act) {{
    const t = document.createElementNS(ns, "text");
    t.setAttribute("x", c.x); t.setAttribute("y", isF ? c.y - 6 : c.y + 11);
    t.setAttribute("fill", isF ? "#00FF66" : "#00FFFF"); t.setAttribute("font-size", "6.5");
    t.setAttribute("font-family", "Courier New"); t.setAttribute("font-weight", "bold"); t.setAttribute("text-anchor", "middle");
    t.textContent = c.name.toUpperCase();
    layer.appendChild(t);
  }}
}});
</script>
</body></html>"""

components.html(map_html, height=345)

if st.button("ПЕРЕВЕСТИ ВРЕМЯ"):
    now = datetime.now()
    tz1 = ZoneInfo(cities_data[belt1][0])
    dt1 = datetime(now.year, now.month, now.day, time1.hour, time1.minute, tzinfo=tz1)
    tz2 = ZoneInfo(cities_data[belt2][0])
    dt2 = dt1.astimezone(tz2)

    st.markdown(f"""
    <div class="retro-box" style="margin-top: 10px;">
        <p style="margin:0; color: #00FFFF;">&gt; СТАТУС: СИНХРОНИЗАЦИЯ ЗАВЕРШЕНА</p>
        <p style="margin:5px 0;">{belt1.upper()} ({time1.strftime('%H:%M')}) ➔ {belt2.upper()}</p>
        <h2 style="margin:0; font-size: 42px; color: #00FF66;">{dt2.strftime('%H:%M')}</h2>
    </div>
    """, unsafe_allow_html=True)
