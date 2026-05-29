import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import os
from datetime import datetime

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Book Market Intelligence AI",
    page_icon="📚",
    layout="wide"
)

# ---------------- DARK PREMIUM CSS ----------------
st.markdown("""
<style>

/* GLOBAL BACKGROUND */
.stApp {
    background: radial-gradient(circle at top, #0b1220, #050814 60%, #020617);
    color: white;
}

/* HEADER */
.header {
    text-align: center;
    padding: 20px;
    background: rgba(10,12,25,0.85);
    border-bottom: 1px solid rgba(255,255,255,0.08);
    backdrop-filter: blur(20px);
}

.title {
    font-size: 52px;
    font-weight: 800;
}

.gradient {
    background: linear-gradient(90deg,#60a5fa,#a78bfa,#38bdf8);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.subtitle {
    color: #9ca3af;
    font-size: 15px;
}

/* SIDEBAR */
section[data-testid="stSidebar"] {
    background: #0b1220;
    border-right: 1px solid rgba(255,255,255,0.08);
}

/* KPI */
.kpi {
    background: rgba(255,255,255,0.05);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 18px;
    padding: 20px;
    text-align: center;
    transition: 0.3s;
}

.kpi:hover {
    transform: translateY(-6px);
    box-shadow: 0 10px 30px rgba(59,130,246,0.3);
}

.kpi-number {
    font-size: 34px;
    font-weight: bold;
    color: #60a5fa;
}

.kpi-label {
    color: #cbd5e1;
}

/* CHART BOX */
.box {
    background: rgba(255,255,255,0.04);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 16px;
    padding: 10px;
}

/* TABLE */
div[data-testid="stDataFrame"] {
    background: rgba(10,12,25,0.6);
    border-radius: 16px;
    overflow: hidden;
    border: 1px solid rgba(255,255,255,0.08);
}

div[data-testid="stDataFrame"] thead tr th {
    background: #0f172a !important;
    color: white !important;
}

div[data-testid="stDataFrame"] tbody tr td {
    background: #0b1220 !important;
    color: #e2e8f0 !important;
}

div[data-testid="stDataFrame"] tbody tr:hover td {
    background: rgba(59,130,246,0.12) !important;
}

/* SCROLLBAR */
::-webkit-scrollbar {
    width: 8px;
}
::-webkit-scrollbar-thumb {
    background: #334155;
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------
st.markdown("""
<div class="header">
    <div class="title">📚 <span class="gradient">BOOK MARKET</span> INTELLIGENCE AI</div>
    <div class="subtitle">Advanced Real-Time Analytics Dashboard using AI Web Scraping</div>
</div>
""", unsafe_allow_html=True)

# ---------------- DATA ----------------
file_path = "data/books_data.csv"

if os.path.exists(file_path):

    df = pd.read_csv(file_path, on_bad_lines='skip')
    df["Price_Numeric"] = df["Price"].str.replace("£","").astype(float)

    # SIDEBAR
    st.sidebar.title("⚙ Controls")
    max_price = float(df["Price_Numeric"].max())

    price_filter = st.sidebar.slider(
        "Price Range",
        0.0,
        max_price,
        (0.0, max_price)
    )

    df = df[
        (df["Price_Numeric"] >= price_filter[0]) &
        (df["Price_Numeric"] <= price_filter[1])
    ]

    # ---------------- KPI ----------------
    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown(f"""
        <div class="kpi">
            <div class="kpi-number">{len(df)}</div>
            <div class="kpi-label">Total Books</div>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown(f"""
        <div class="kpi">
            <div class="kpi-number">£{df['Price_Numeric'].mean():.2f}</div>
            <div class="kpi-label">Average Price</div>
        </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown(f"""
        <div class="kpi">
            <div class="kpi-number">£{df['Price_Numeric'].max():.2f}</div>
            <div class="kpi-label">Highest Price</div>
        </div>
        """, unsafe_allow_html=True)

    # ---------------- CHARTS ----------------
    st.markdown("## 📊 Market Analytics")

    left, right = st.columns([3,1])

    with left:
        top = df.sort_values("Price_Numeric", ascending=False).head(10)

        fig = px.bar(
            top,
            x="Title",
            y="Price_Numeric",
            color="Price_Numeric",
            template="plotly_dark",
            color_continuous_scale="Turbo"
        )

        fig.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font=dict(color="white"),
            height=500
        )

        st.plotly_chart(fig, use_container_width=True)

    with right:
        stock = df["Stock"].value_counts()

        fig2 = go.Figure(data=[go.Pie(
            labels=stock.index,
            values=stock.values,
            hole=0.7
        )])

        fig2.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(0,0,0,0)"
        )

        st.plotly_chart(fig2, use_container_width=True)

    # ---------------- HISTOGRAM ----------------
    st.markdown("## 📈 Price Distribution")

    fig3 = px.histogram(
        df,
        x="Price_Numeric",
        nbins=20,
        template="plotly_dark",
        color_discrete_sequence=["#60a5fa"]
    )

    st.plotly_chart(fig3, use_container_width=True)

    # ---------------- TABLE ----------------
    st.markdown("## 🗂 Dataset Preview")

    st.dataframe(df, use_container_width=True, height=380)

    # FOOTER
    st.markdown("---")
    st.markdown(f"""
    <center style="color:#94a3b8;">
    🤖 AI Dashboard | {datetime.now().strftime("%d-%m-%Y %H:%M:%S")}
    </center>
    """, unsafe_allow_html=True)

else:
    st.error("Dataset not found")