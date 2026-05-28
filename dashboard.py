# =====================================================
# IMPORT LIBRARY
# =====================================================
import streamlit as st
import pandas as pd
import plotly.express as px
import numpy as np

# =====================================================
# PAGE CONFIG
# =====================================================
st.set_page_config(
    page_title="Dashboard SST Laut Jawa",
    page_icon="🌊",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# =====================================================
# CUSTOM CSS
# =====================================================
st.markdown("""
<style>

/* =====================================================
BACKGROUND
===================================================== */

.stApp {

    background:
    linear-gradient(
        135deg,
        #dbeafe 0%,
        #bfdbfe 40%,
        #93c5fd 100%
    );

    background-size: 400% 400%;

    animation: gradientMove 15s ease infinite;
}

@keyframes gradientMove {

    0% {
        background-position: 0% 50%;
    }

    50% {
        background-position: 100% 50%;
    }

    100% {
        background-position: 0% 50%;
    }
}

/* =====================================================
TITLE
===================================================== */

h1 {

    text-align: center;

    font-size: 55px;

    color: #ffffff;

    font-weight: 800;

    text-shadow:
        0 4px 15px rgba(0,0,0,0.25);
}

h3 {

    color: white;

    font-size: 30px;

    font-weight: 700;
}

p {

    text-align: center;

    color: white;

    font-size: 18px;
}

/* =====================================================
METRIC CARD
===================================================== */

[data-testid="stMetric"] {

    background: rgba(255,255,255,0.18);

    backdrop-filter: blur(12px);

    border-radius: 25px;

    padding: 25px;

    border: 1px solid rgba(255,255,255,0.25);

    transition: 0.3s ease;

    box-shadow:
        0 8px 32px rgba(0,0,0,0.15);
}

[data-testid="stMetric"] label,
[data-testid="stMetric"] div {

    color: white !important;
}

[data-testid="stMetric"]:hover {

    transform: translateY(-8px);
}

/* =====================================================
TAB
===================================================== */

.stTabs [role="tablist"] {

    justify-content: center;

    gap: 20px;

    margin-top: 20px;

    margin-bottom: 20px;
}

.stTabs [role="tab"] {

    background: rgba(255,255,255,0.2);

    backdrop-filter: blur(10px);

    border-radius: 18px;

    padding: 12px 28px;

    font-size: 18px;

    font-weight: 600;

    color: white;

    transition: 0.3s ease;

    border: 1px solid rgba(255,255,255,0.2);
}

.stTabs [role="tab"]:hover {

    transform: scale(1.05);

    background: rgba(255,255,255,0.3);
}

/* TAB AKTIF */

.stTabs [aria-selected="true"] {

    background: linear-gradient(
        135deg,
        #2563eb,
        #1d4ed8
    ) !important;

    color: white !important;

    font-weight: 700 !important;

    border: 1px solid rgba(255,255,255,0.3);

    box-shadow:
        0 8px 25px rgba(37,99,235,0.45);

    transform: scale(1.03);
}

/* PAKSA TEKS TAB AKTIF PUTIH */

.stTabs [aria-selected="true"] p {

    color: white !important;
}

/* =====================================================
CHART
===================================================== */

[data-testid="stPlotlyChart"] {

    background: rgba(15,23,42,0.35);

    backdrop-filter: blur(14px);

    -webkit-backdrop-filter: blur(14px);

    padding: 20px;

    border-radius: 25px;

    border: 1px solid rgba(255,255,255,0.18);

    transition: 0.3s ease;

    box-shadow:
        0 8px 32px rgba(0,0,0,0.18);
}

[data-testid="stPlotlyChart"]:hover {

    transform: scale(1.01);

    box-shadow:
        0 15px 40px rgba(0,0,0,0.25);
}

/* =====================================================
TABLE
===================================================== */

[data-testid="stDataFrame"] {

    background: rgba(15,23,42,0.45) !important;

    backdrop-filter: blur(14px);

    border-radius: 25px;

    padding: 12px;

    border: 1px solid rgba(255,255,255,0.15);

    box-shadow:
        0 8px 32px rgba(0,0,0,0.18);
}

/* Isi tabel */

[data-testid="stDataFrame"] * {

    color: white !important;

    background-color: transparent !important;
}

/* Header tabel */

thead tr th {

    background-color: rgba(255,255,255,0.08) !important;

    color: #93c5fd !important;

    font-weight: bold !important;

    font-size: 16px !important;
}

/* Hover */

tbody tr:hover {

    background-color: rgba(255,255,255,0.08) !important;
}

/* =====================================================
SELECTBOX
===================================================== */

.stSelectbox label {

    color: white !important;

    font-weight: bold;

    font-size: 16px;
}

.stSelectbox > div > div {

    background: rgba(255,255,255,0.2);

    backdrop-filter: blur(10px);

    border-radius: 15px;

    color: white !important;

    border: 1px solid rgba(255,255,255,0.2);
}

/* =====================================================
FOOTER
===================================================== */

footer {

    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)

# =====================================================
# TITLE
# =====================================================
st.title("🌊 Dashboard SST Laut Jawa")

st.markdown("""
### Sea Surface Temperature Analysis 2015–2024
""")

# =====================================================
# LOAD DATA
# =====================================================
df = pd.read_csv("SST_LautJawa_2015_2024.csv")

# =====================================================
# FORMAT DATE
# =====================================================
df["time"] = pd.to_datetime(df["time"])

df["Year"] = df["time"].dt.year
df["Month"] = df["time"].dt.month
df["Day"] = df["time"].dt.day

df["Date"] = df["time"].dt.strftime("%Y-%m-%d")

# =====================================================
# METRICS
# =====================================================
col1, col2, col3 = st.columns(3)

with col1:

    st.metric(
        "🌡️ SST Rata-rata",
        f"{df['SST'].mean():.2f} °C"
    )

with col2:

    st.metric(
        "🔥 SST Maksimum",
        f"{df['SST'].max():.2f} °C"
    )

with col3:

    st.metric(
        "❄️ SST Minimum",
        f"{df['SST'].min():.2f} °C"
    )

st.markdown("<br>", unsafe_allow_html=True)

# =====================================================
# TABS
# =====================================================
tab1, tab2, tab3 = st.tabs([
    "📈 Tren Tahunan",
    "📅 Pola Bulanan",
    "📄 Data Harian"
])

# =====================================================
# TAB 1
# =====================================================
with tab1:

    st.subheader("📈 Tren SST Tahunan")

    annual_df = df.groupby(
        "Year"
    )["SST"].mean().reset_index()

    fig1 = px.line(
        annual_df,
        x="Year",
        y="SST",
        markers=True
    )

    fig1.update_traces(
        line=dict(width=4),
        marker=dict(size=9)
    )

    fig1.update_layout(

        plot_bgcolor='rgba(255,255,255,0.08)',
        paper_bgcolor='rgba(0,0,0,0)',

        title=dict(
            text="Tren SST Tahunan",
            font=dict(
                size=24,
                color="white"
            )
        ),

        font=dict(
            family="Arial Black",
            color='white',
            size=16
        ),

        xaxis=dict(

            title=dict(
                text='Tahun',
                font=dict(
                    color='white',
                    size=18
                )
            ),

            tickfont=dict(
                color='white',
                size=14
            ),

            gridcolor='rgba(255,255,255,0.15)'
        ),

        yaxis=dict(

            title=dict(
                text='SST (°C)',
                font=dict(
                    color='white',
                    size=18
                )
            ),

            tickfont=dict(
                color='white',
                size=14
            ),

            gridcolor='rgba(255,255,255,0.15)'
        ),

        hovermode='x unified'
    )

    st.plotly_chart(
        fig1,
        use_container_width=True
    )

# =====================================================
# TAB 2
# =====================================================
with tab2:

    st.subheader("📅 Pola Bulanan SST")

    monthly_df = df.groupby(
        ["Year", "Month"]
    )["SST"].mean().reset_index()

    fig2 = px.line(
        monthly_df,
        x="Month",
        y="SST",
        color="Year",
        markers=True
    )

    fig2.update_traces(
        line=dict(width=3),
        marker=dict(size=7)
    )

    fig2.update_layout(

        plot_bgcolor='rgba(255,255,255,0.08)',
        paper_bgcolor='rgba(0,0,0,0)',

        title=dict(
            text="Pola SST Bulanan",
            font=dict(
                size=24,
                color="white"
            )
        ),

        font=dict(
            family="Arial Black",
            color='white',
            size=16
        ),

        legend=dict(
            font=dict(
                color='white'
            )
        ),

        xaxis=dict(

            title=dict(
                text='Bulan',
                font=dict(
                    color='white',
                    size=18
                )
            ),

            tickfont=dict(
                color='white',
                size=14
            ),

            gridcolor='rgba(255,255,255,0.15)'
        ),

        yaxis=dict(

            title=dict(
                text='SST (°C)',
                font=dict(
                    color='white',
                    size=18
                )
            ),

            tickfont=dict(
                color='white',
                size=14
            ),

            gridcolor='rgba(255,255,255,0.15)'
        ),

        hovermode='x unified'
    )

    fig2.update_xaxes(
        tickmode='array',
        tickvals=np.arange(1,13,1)
    )

    st.plotly_chart(
        fig2,
        use_container_width=True
    )

# =====================================================
# TAB 3
# =====================================================
with tab3:

    st.subheader("📄 Data Harian SST")

    col_filter1, col_filter2 = st.columns(2)

    with col_filter1:

        pilih_tahun = st.selectbox(
            "📅 Pilih Tahun",
            sorted(df["Year"].unique())
        )

    with col_filter2:

        pilih_bulan = st.selectbox(
            "🗓️ Pilih Bulan",
            sorted(df["Month"].unique())
        )

    filter_df = df[
        (df["Year"] == pilih_tahun) &
        (df["Month"] == pilih_bulan)
    ]

    st.dataframe(
        filter_df[["Date", "SST"]],
        use_container_width=True
    )

    fig3 = px.line(
        filter_df,
        x="Date",
        y="SST",
        markers=True
    )

    fig3.update_traces(
        line=dict(width=3),
        marker=dict(size=7)
    )

    fig3.update_layout(

        title=dict(
            text=f"SST Harian {pilih_bulan}/{pilih_tahun}",
            font=dict(
                size=24,
                color="white"
            )
        ),

        plot_bgcolor='rgba(255,255,255,0.08)',

        paper_bgcolor='rgba(0,0,0,0)',

        font=dict(
            family="Arial Black",
            color='white',
            size=16
        ),

        xaxis=dict(

            title=dict(
                text='Tanggal',
                font=dict(
                    color='white',
                    size=18
                )
            ),

            tickfont=dict(
                color='white',
                size=14
            ),

            gridcolor='rgba(255,255,255,0.15)'
        ),

        yaxis=dict(

            title=dict(
                text='SST (°C)',
                font=dict(
                    color='white',
                    size=18
                )
            ),

            tickfont=dict(
                color='white',
                size=14
            ),

            gridcolor='rgba(255,255,255,0.15)'
        ),

        hovermode='x unified'
    )

    st.plotly_chart(
        fig3,
        use_container_width=True
    )

# =====================================================
# FOOTER
# =====================================================
st.markdown("<br><br>", unsafe_allow_html=True)

st.markdown("""
<center>

<h4 style='color:white;'>

🌊 Dashboard SST Laut Jawa © 2026

</h4>

</center>
""", unsafe_allow_html=True)
