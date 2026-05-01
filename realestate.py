import streamlit as st
import pandas as pd
import plotly.express as px
from sklearn.linear_model import LinearRegression

#title
st.set_page_config(
		page_title = 'TAIWAN REAL ESTATE',
        page_icon='🏠',
		layout = 'wide',
	)
st.title("TAIWAN REAL ESTATE DASHBOARD")

#load data
df = pd.read_csv("taiwan_real_estate.csv")
#ubah m ke km
df["dist_to_mrt_km"] = (df["dist_to_mrt_m"] / 1000).round(2)



#subheader table
st.subheader("Keterangan Kolom Data Frame")
ket_df = pd.DataFrame({
    "Nama Kolom":[
        "dist_to_mrt_m", 
        "n_convenience", 
        "house_age_years", 
        "price_twd_msq"
    ],
    "Arti" :[
        "Jarak rumah ke stasiun MRT dalam km", 
        "Jumlah fasilitas/convenience store di sekitar rumah", 
        "Umur rumah dalam tahun", 
        "Harga rumah dalam Taiwan Dollar per meter persegi"
]
    
})

with st.expander("Lihat Keterangan Kolom"):
    st.table(ket_df)
    


# Visualization

#slider
st.sidebar.title("Filter Data Real Estate 🔍")

dist_to_mrt_km = st.sidebar.slider(
    "Distance RealEstate to MRT (KM)",
    int(df["dist_to_mrt_km"].min()),
    int(df["dist_to_mrt_km"].max()),
    int(df["dist_to_mrt_km"].min())
)

# FILTER INI YANG KAMU LUPA
filtered_df = df[df["dist_to_mrt_km"] <= dist_to_mrt_km]

st.subheader("Hasil Filter") 
st.write(f"Jumlah data: {filtered_df.shape[0]}") 


#histogram
st.subheader("Histogram Jumlah Real Estate berdasarkan Jarak")
histo_df = px.histogram(
    filtered_df, 
    x="dist_to_mrt_km", 
    nbins=10)

histo_df.update_layout(
    xaxis_title="Jarak ke MRT (KM)",
    yaxis_title="Jumlah Rumah"
)
st.plotly_chart(histo_df, use_container_width=True)


#scatter harga vs jarak
harga_df = px.scatter(
    df,
    x="dist_to_mrt_km",
    y="house_age_years",
    color="price_twd_msq", #warna rumah
    size="n_convenience", #besar titik
    hover_data=["house_age_years","price_twd_msq"],
)

st.plotly_chart(harga_df, use_container_width=True)