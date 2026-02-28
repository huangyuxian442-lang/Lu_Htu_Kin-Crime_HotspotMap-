import streamlit as st
import pandas as pd
import plotly.express as px
import os

st.set_page_config(page_title="Safety Trends", layout="wide")

st.title("📊 Safety Trends & Statistical Analysis")
st.markdown("မှုခင်းဖြစ်ပွားမှု ပုံစံများကို အချိန်အလိုက်နှင့် အမျိုးအစားအလိုက် လေ့လာခြင်း")

# ၁။ CSV ဖိုင် ရှိမရှိ စစ်ဆေးပြီး ဒေတာဖတ်ခြင်း
if os.path.exists('crime_data.csv'):
    df = pd.read_csv('crime_data.csv')
    
    # Date Column ကို Python က နားလည်အောင် ပြောင်းလဲခြင်း
    df['Date'] = pd.to_datetime(df['Date'])
    
    # ၂။ Visual Layout ခွဲခြင်း
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("📌 Incident Type Distribution")
        # Pie Chart: ဘယ်အမျိုးအစားက ရာခိုင်နှုန်း ဘယ်လောက်ရှိသလဲ
        fig_pie = px.pie(df, names='Incident_Type', hole=0.4,
                         color_discrete_sequence=px.colors.qualitative.Pastel)
        st.plotly_chart(fig_pie, use_container_width=True)

    with col2:
        st.subheader("📍 Incidents by Location")
        # Bar Chart: ဘယ်နေရာမှာ အဖြစ်များဆုံးလဲ
        loc_counts = df['Location_Name'].value_counts().reset_index()
        fig_bar = px.bar(loc_counts, x='Location_Name', y='count',
                         labels={'count': 'အရေအတွက်', 'Location_Name': 'နေရာ'},
                         color='count', color_continuous_scale='Reds')
        st.plotly_chart(fig_bar, use_container_width=True)

    st.divider()

    # ၃။ Temporal Trend (အချိန်အလိုက် ဖြစ်ပွားမှုနှုန်း)
    st.subheader("📈 Temporal Trends (Over Time)")
    # ရက်စွဲအလိုက် အမှုအရေအတွက်ကို ရေတွက်ခြင်း
    trend_df = df.groupby('Date').size().reset_index(name='Incident_Count')
    trend_df = trend_df.sort_values('Date')
    
    # Line Chart ဆွဲခြင်း
    fig_line = px.line(trend_df, x='Date', y='Incident_Count', 
                        title="Daily Incident Frequency",
                        markers=True)
    st.plotly_chart(fig_line, use_container_width=True)

else:
    st.info("📊 Analysis ပြုလုပ်ရန် အချက်အလက်များ မရှိသေးပါ။ Report Page တွင် ဒေတာ အရင်သွင်းပါ။")