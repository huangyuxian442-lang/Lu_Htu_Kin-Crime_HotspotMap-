import streamlit as st
import pandas as pd
import os

st.title("🛡️ SafeCircle Myanmar (CSV Mode)")

if os.path.exists('crime_data.csv'):
    df = pd.read_csv('crime_data.csv')
    
    # ကိန်းဂဏန်းများပြခြင်း
    st.metric("Total Reports", len(df))
    st.write("နောက်ဆုံးရရှိသော အချက်အလက်များ:")
    st.dataframe(df.tail(), use_container_width=True)
else:
    st.warning("crime_data.csv ဖိုင် မရှိသေးပါ။ Report Page တွင် ဒေတာ အရင်သွင်းပါ။")