# =====================================================
# IMPORT LIBRARY
# =====================================================
import streamlit as st
import pandas as pd
import plotly.express as px
import numpy as np

# =====================================================
# KONFIGURASI HALAMAN
# =====================================================
st.set_page_config(
    page_title="Dashboard SST Laut Jawa",
    page_icon="🌊",
    layout="wide"
)

# =====================================================
# CUSTOM CSS
# =====================================================
st.markdown("""
<style>

.main {
    background-color: #0E1117;
}

h1, h2, h3 {
    color: white;
}

[data-testid="stMetric"] {
    background-color: #1c1f26;
    border: 1px solid #2d3748;
    padding: 15px;
    border-radius: 15px;
    text-align: center;
}

[data-testid="stMetricLabel"] {
    color: #9CA3AF;
}

[data-testid="stMetricValue"] {
    color: #00E5FF;
    font-size: 28px;
    font-weight: bold;
}

</style>
""", unsafe_allow_html=True)

# =====================================================
# JUDUL
# =====================================================
st.title("🌊 Dashboard SST Laut Jawa")
st.caption("Sea Surface Temperature 2015-2024")

# =====================================================
# LOAD DATA CSV
# =====================================================
df = pd.read_csv("SST_LautJawa_2015_2024.csv")

# =====================================================
# FORMAT WAKTU
# =====================================================
df["time"] = pd.to_datetime(df["time"])

df["Year"] = df["time"].dt.year
df["Month"] = df["time"].dt.month
df["Day"] = df["time"].dt.day

df["Date"] = df["time"].dt.strftime("%Y-%m-%d")

# =====================================================
# METRIC
# =====================================================
col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "SST Rata-rata",
        f"{df['SST'].mean():.2f} °C"
    )

with col2:
    st.metric(
        "SST Maksimum",
        f"{df['SST'].max():.2f} °C"
    )

with col3:
    st.metric(
        "SST Minimum",
        f"{df['SST'].min():.2f} °C"
    )

st.divider()

# =====================================================
# TAB
# =====================================================
tab1, tab2, tab3 = st.tabs([
    "📈 Tren Tahunan",
    "📅 Pola Bulanan",
    "📄 Data Harian"
])

# =====================================================
# TAB 1 - TREN TAHUNAN
# =====================================================
with tab1:

    annual_df = df.groupby(
        "Year"
    )["SST"].mean().reset_index()

    st.subheader("📈 Tren SST Tahunan")

    fig1 = px.line(
        annual_df,
        x="Year",
        y="SST",
        markers=True
    )

    fig1.update_layout(
        plot_bgcolor='#0E1117',
        paper_bgcolor='#0E1117',
        font_color='white',
        xaxis_title='Tahun',
        yaxis_title='SST (°C)'
    )

    st.plotly_chart(fig1, use_container_width=True)

# =====================================================
# TAB 2 - POLA BULANAN
# =====================================================
with tab2:

    monthly_df = df.groupby(
        ["Year", "Month"]
    )["SST"].mean().reset_index()

    st.subheader("📅 Pola Bulanan SST")

    fig2 = px.line(
        monthly_df,
        x="Month",
        y="SST",
        color="Year",
        markers=True
    )

    fig2.update_layout(
        plot_bgcolor='#0E1117',
        paper_bgcolor='#0E1117',
        font_color='white',
        xaxis_title='Bulan',
        yaxis_title='SST (°C)'
    )

    fig2.update_xaxes(
        tickmode='array',
        tickvals=np.arange(1,13,1)
    )

    st.plotly_chart(fig2, use_container_width=True)

# =====================================================
# TAB 3 - DATA HARIAN
# =====================================================
with tab3:

    st.subheader("📄 Data Harian SST")

    # FILTER
    col_filter1, col_filter2 = st.columns(2)

    with col_filter1:

        pilih_tahun = st.selectbox(
            "Pilih Tahun",
            sorted(df["Year"].unique())
        )

    with col_filter2:

        pilih_bulan = st.selectbox(
            "Pilih Bulan",
            sorted(df["Month"].unique())
        )

    # FILTER DATA
    filter_df = df[
        (df["Year"] == pilih_tahun) &
        (df["Month"] == pilih_bulan)
    ]

    st.dataframe(
        filter_df[["Date", "SST"]],
        use_container_width=True
    )

    # GRAFIK HARIAN
    fig3 = px.line(
        filter_df,
        x="Date",
        y="SST",
        markers=True
    )

    fig3.update_layout(
        title=f"SST Harian {pilih_bulan}/{pilih_tahun}",
        plot_bgcolor='#0E1117',
        paper_bgcolor='#0E1117',
        font_color='white',
        xaxis_title='Tanggal',
        yaxis_title='SST (°C)'
    )

    st.plotly_chart(fig3, use_container_width=True)

# =====================================================
# FOOTER
# =====================================================
st.divider()

st.markdown("""
<center>
<h4 style='color:gray;'>
Dashboard SST Laut Jawa © 2026
</h4>
</center>
""", unsafe_allow_html=True)