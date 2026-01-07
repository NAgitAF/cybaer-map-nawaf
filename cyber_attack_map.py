import folium
import random
from datetime import datetime
from folium.plugins import AntPath

# =============================
# إعدادات عامة
# =============================
REFRESH_SECONDS = 5
MAP_TITLE = "NAWAF | LIVE CYBER ATTACK MAP"
TARGET = (24.7136, 46.6753)  # الهدف (مثال)

SOURCES = [
    ("Russia", 55.7558, 37.6173),
    ("China", 39.9042, 116.4074),
    ("USA", 38.9072, -77.0369),
    ("Germany", 52.5200, 13.4050),
    ("Iran", 35.6892, 51.3890),
    ("India", 28.6139, 77.2090),
    ("Brazil", -15.7939, -47.8828),
    ("France", 48.8566, 2.3522),
]

ATTACK_TYPES = [
    ("DDoS Flood", "red"),
    ("Brute Force", "orange"),
    ("Malware C2", "purple"),
    ("Port Scanning", "yellow"),
    ("SQL Injection", "cyan"),
    ("Ransomware Beacon", "lime"),
]

# =============================
# إنشاء الخريطة
# =============================
m = folium.Map(
    location=[20, 0],
    zoom_start=2,
    tiles="CartoDB dark_matter"
)

# =============================
# لوحة SOC
# =============================
total_attacks = random.randint(80, 300)

panel = f"""
<div style="
position: fixed;
top: 10px;
left: 10px;
width: 340px;
background: rgba(0,0,0,0.85);
color: #00ffcc;
padding: 14px;
border-radius: 14px;
font-family: monospace;
z-index: 9999;
box-shadow: 0 0 20px #00ffcc;
">
<h2>⚡ {MAP_TITLE}</h2>
STATUS: <span style="color:lime;">LIVE</span><br>
ATTACKS: <span style="color:red;">{total_attacks}</span><br>
UPDATED: {datetime.now().strftime('%H:%M:%S')}
<hr style="border:1px solid #00ffcc;">
MODE: MONITORING<br>
ENGINE: PYTHON + FOLIUM
</div>
"""
m.get_root().html.add_child(folium.Element(panel))

# =============================
# الهدف
# =============================
folium.Marker(
    TARGET,
    popup="🎯 MAIN TARGET",
    icon=folium.Icon(color="blue", icon="shield")
).add_to(m)

# =============================
# توليد الهجمات
# =============================
for _ in range(random.randint(10, 20)):
    country, lat, lon = random.choice(SOURCES)
    attack, color = random.choice(ATTACK_TYPES)

    # نقطة المصدر
    folium.CircleMarker(
        [lat, lon],
        radius=6,
        color=color,
        fill=True,
        fill_color=color,
        popup=f"""
        🌍 {country}<br>
        💣 {attack}<br>
        ⏱ {datetime.now().strftime('%H:%M:%S')}
        """
    ).add_to(m)

    # خيط متحرك
    AntPath(
        locations=[[lat, lon], TARGET],
        color=color,
        weight=3,
        opacity=0.85,
        dash_array=[10, 20],
        pulse_color="#00ffff",
        delay=random.randint(600, 1200)
    ).add_to(m)

# =============================
# صوت إنذار (اختياري)
# =============================
sound = """
<audio autoplay>
<source src="https://assets.mixkit.co/sfx/preview/mixkit-alarm-digital-clock-beep-989.mp3" type="audio/mpeg">
</audio>
"""
m.get_root().html.add_child(folium.Element(sound))

# =============================
# تحديث تلقائي
# =============================
refresh = f"""
<script>
setTimeout(function(){{
    location.reload();
}}, {REFRESH_SECONDS * 1000});
</script>
"""
m.get_root().html.add_child(folium.Element(refresh))

# =============================
# حفظ
# =============================
m.save("map.html")
print("🔥 LIVE CYBER ATTACK MAP READY")

