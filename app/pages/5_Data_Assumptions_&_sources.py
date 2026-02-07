import yaml
import streamlit as st
from pathlib import Path

# ---------- PAGE CONFIG ----------
st.set_page_config(page_title="Data Assumptions & Sources", page_icon="🔍", layout="wide")

# ---------- GLOBAL NEON DARK THEME ----------
st.markdown("""
<style>

:root {
    --bg1:#0f172a;
    --bg2:#0b1220;
    --card:#0f1b2d;
    --border:#1e293b;
    --text:#e2e8f0;
    --muted:#94a3b8;
    --neon1:#45f1a0;
    --neon2:#37b3f5;
}

html, body, .block-container {
    background: linear-gradient(135deg, var(--bg1), var(--bg2)) !important;
    color: var(--text) !important;
    font-family: Inter, sans-serif;
}

/* Title */
.page-title {
    font-size: 42px;
    font-weight: 800;
    background: linear-gradient(135deg, var(--neon1), var(--neon2));
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: 8px;
}

.sub-text {
    color: var(--muted);
    margin-top: -8px;
    margin-bottom: 30px;
    font-size: 17px;
}

/* Grid */
.card-container {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(330px, 1fr));
    gap: 26px;
    margin-top: 20px;
}

/* Cards */
.card {
    background: var(--card);
    padding: 26px;
    border-radius: 18px;
    border: 1px solid var(--border);
    box-shadow: 0 0 0 transparent;
    transition: 0.28s ease;
}

.card:hover {
    transform: translateY(-4px);
    border-color: var(--neon2);
    box-shadow: 0 0 18px rgba(55,179,245,0.28);
}

.card h4 {
    margin-bottom: 14px;
    font-size: 22px;
    font-weight: 700;
    color: var(--text);
}

/* Source tag */
.source-tag {
    font-size: 13px;
    background: rgba(69,241,160,0.08);
    padding: 6px 12px;
    border-radius: 8px;
    display: inline-block;
    margin-top: 12px;
    border: 1px solid rgba(69,241,160,0.22);
    color: var(--neon1);
}

/* Disclaimer */
.disclaimer-box {
    background: rgba(255, 170, 0, 0.06);
    padding: 18px 22px;
    border-radius: 14px;
    border-left: 5px solid #ffb92e;
    margin-top: 45px;
    font-size: 15px;
    color: var(--muted);
}

</style>
""", unsafe_allow_html=True)

# ---------- TITLE ----------
st.markdown("""
<style>
.center-header {
    text-align: center;
    margin-top: -10px;
    margin-bottom: 25px;
}
.center-title {
    font-size: 2.8rem;
    font-weight: 800;
    background: linear-gradient(90deg, var(--neon1), var(--neon2));
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}
.center-subtitle {
    font-size: 1.1rem;
    color: var(--muted);
    margin-top: -8px;
}
</style>

<div class="center-header">
    <div class="center-title">🔍 Data Assumptions & Sources</div>
    <div class="center-subtitle">Reference emission factors used to compute your CarbonLens footprint.</div>
</div>
""", unsafe_allow_html=True)

# ---------- LOAD YAML ----------
EF_PATH = Path(__file__).resolve().parents[2] / "config" / "emission_factors.yaml"

try:
    with open(EF_PATH, "r", encoding="utf-8") as f:
        data = yaml.safe_load(f) or {}
except Exception:
    data = {
        "factors": {
            "electricity_kg_per_kwh": 0.82,
            "travel": {"car_kg_per_km": 0.21, "bus_kg_per_km": 0.09, "train_kg_per_km": 0.04},
            "food_monthly_kg": {"veg": 120, "mixed": 160, "nonveg": 216}
        }
    }

# ---------- CARD GRID ----------
st.markdown('<div class="card-container">', unsafe_allow_html=True)

# ELECTRICITY CARD
st.markdown(f"""
<div class="card">
    <h4>⚡ Electricity</h4>
    <p><b>{data["factors"]["electricity_kg_per_kwh"]} kg CO₂</b> per kWh</p>
    <div class="source-tag">CEA Baseline v18 (India)</div>
</div>
""", unsafe_allow_html=True)

# TRAVEL CARD
st.markdown(f"""
<div class="card">
    <h4>🚗 Travel Emissions</h4>
    <p>
        Car: <b>{data["factors"]["travel"]["car_kg_per_km"]}</b> kg/km<br>
        Bus: <b>{data["factors"]["travel"]["bus_kg_per_km"]}</b> kg/km<br>
        Train: <b>{data["factors"]["travel"]["train_kg_per_km"]}</b> kg/km
    </p>
    <div class="source-tag">IEA / MoEFCC</div>
</div>
""", unsafe_allow_html=True)

# FOOD CARD
st.markdown(f"""
<div class="card">
    <h4>🍽️ Monthly Food Emissions</h4>
    <p>
        Vegetarian: <b>{data["factors"]["food_monthly_kg"]["veg"]}</b> kg/month<br>
        Mixed: <b>{data["factors"]["food_monthly_kg"]["mixed"]}</b> kg/month<br>
        Non-Veg: <b>{data["factors"]["food_monthly_kg"]["nonveg"]}</b> kg/month
    </p>
    <div class="source-tag">FAO / IPCC</div>
</div>
""", unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)

# ---------- DISCLAIMER ----------
st.markdown("""
<div class="disclaimer-box">
<b>Disclaimer:</b> These emission factors are global estimates from IPCC, IEA, FAO, and CEA India.
Values vary based on country grid mix, transportation efficiency, and dietary patterns.
</div>
""", unsafe_allow_html=True)
