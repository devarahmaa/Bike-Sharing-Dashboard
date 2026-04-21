import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

#1. Konfigurasi Halaman
st.set_page_config(page_title="Analisis Bike Shering", layout="wide")

#2. Load data
df_hour=pd. read_csv("hour.csv")
df_day=pd.read_csv("day.csv")
df_hour['time_category']=pd.cut(df_hour['hr'],
                                bins=[0, 6, 11, 15, 19, 24],
                                labels=['Dini Hari', 'Pagi', 'Siang', 'Sore', 'Malam'])

st.title("Proyek Analisis Data: Bike Shering")
st.markdown("Dashboard ini disusun berdasarkan analisis data untuk menjawab pola penggunaan bike.")

#Sidebar Menu
st.sidebar.title("Menu Pilihan")
pilihan=st.sidebar.selectbox("Pilih Analisis:", ("Ringkasan", "1. Pola Jam Sibuk & Hari Libur", "2. Sensitivitas Cuaca", "3. Analisis Clustering Waktu"))

#Logika
if pilihan == "Ringkasan":
    st.markdown("### Dashboard Analisis Data Bike Sharing")
    st.write("Silahkan pilih menu di sidebar untuk melihat hasil analisis.")
    st.info("Project ini menghasilkan pola perilaku pengguna berdasarkan waktu dan kondisi cuaca.")
elif pilihan == "1. Pola Jam Sibuk & Hari Libur":
    st.subheader("Pola Perilaku Penyewaan Bike (Jam Sibuk)")
    fig1, ax1=plt.subplots(figsize=(10, 5))
    sns.lineplot(data=df_hour, x='hr', y='cnt', hue='workingday', ax=ax1, palette='viridis')
    ax1.set_title("Tren Penyewaan: Hari Kerja vs Hari Libur")
    ax1.set_xlabel("Jam (0-23)")
    ax1.set_ylabel("Jumlah Penyewaan")
    st.pyplot(fig1)
    st.write("Insight: Hari kerja memiliki pola bimodal (puncak jam 07.00 dan 17.00), sedangkan hari libur lebih fokus pada jam reksreasi.")

elif pilihan == "2. Sensitivitas Cuaca":
    st.subheader("2. Sensitivitas Cuaca (Casual vs Registered)")
    fig2,ax2=plt.subplots(figsize=(10, 5))
    df_melt=df_day.melt(id_vars=['weathersit'], value_vars=['casual', 'registered'], var_name='user_type', value_name='count')
    sns.barplot(data=df_melt, x='weathersit', y='count', hue='user_type', ax=ax2, palette='muted')
    ax2.set_title("Volume Penyewaan berdasarkan Kondisi Cuaca")
    ax2.set_xlabel("Kondisi Cuaca (1=Cerah, 2=Berkabut, =Hujan/Salju)")
    ax2.set_ylabel("Jumlah Penyewaan")
    st.pyplot(fig2)
    st.write("Insight: Pengguna Casual sangat sensitif terhadap cuaca buruk.")

elif pilihan =="3. Analisis Clustering Waktu":
    st.subheader("Clustering Waktu (Binning)")
    fig_cluster, ax_cluster=plt.subplots()
    df_hour.groupby('time_category')['cnt'].mean().plot(kind='bar', ax=ax_cluster, color='skyblue')
    ax_cluster.set_ylabel ("Rata-rata Penyewaan")
    st.pyplot(fig_cluster)
    st.write("Insight: Pengelompokkan waktu menunjukkan lonjakan pengguna.")

#Ringkasan Analisis
st.sidebar.markdown("### Kesimpulan Analisis")
st.sidebar.info("""
- **Hari Kerja:** Pola bimodal (puncak jam 08.00 dan 17.00).
- **Hari libur:** Pola unimodal (rekreasi).
- **Cuaca:** Pengguna kasual sangat sensitif terhadap cuaca buruk dibandingkan pengguna registered.
""")
