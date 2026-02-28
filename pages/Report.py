import streamlit as st
import pandas as pd
import folium
from streamlit_folium import st_folium
import os
from datetime import date

# Page configuration - မြင်ကွင်းကျယ်အောင် လုပ်ထားသည်
st.set_page_config(page_title="Report Incident", layout="wide")

st.title("📝 Report Incident by Pinning Location")
st.markdown("အောက်ပါမြေပုံပေါ်တွင် မှုခင်းဖြစ်ပွားခဲ့သည့်နေရာကို **နှိပ်၍ (Click)** တည်နေရာရွေးချယ်ပါ")

# ၁။ မြေပုံအခြေခံ (ရန်ကုန်မြို့ကို ဗဟိုပြုထားသည်)
# Zoom Level 13 က လမ်းတွေကို သေချာမြင်ရစေသည်
m = folium.Map(location=[16.8409, 96.1735], zoom_start=13)

# ၂။ Interactive Map ကို ပြသခြင်း
# st_folium က အသုံးပြုသူ နှိပ်လိုက်တဲ့နေရာရဲ့ Coordinate တွေကို map_data ထဲကို ပို့ပေးပါလိမ့်မည်
map_data = st_folium(m, height=450, use_container_width=True)

selected_lat = None
selected_lon = None

# User မြေပုံပေါ်မှာ နှိပ်လိုက်တဲ့အခါ တည်နေရာကို ဖမ်းယူခြင်း
if map_data and map_data.get("last_clicked"):
    selected_lat = map_data["last_clicked"]["lat"]
    selected_lon = map_data["last_clicked"]["lng"]
    st.success(f"📍 တည်နေရာရွေးချယ်ပြီးပါပြီ - Latitude: {selected_lat:.6f}, Longitude: {selected_lon:.6f}")

# ၃။ Reporting Form
with st.form("incident_report_form", clear_on_submit=True):
    col1, col2 = st.columns(2)
    
    with col1:
        incident_type = st.selectbox("မှုခင်းအမျိုးအစား (Incident Type)", 
                                     ["Theft", "Robbery", "Pickpocket", "Assault", "Other"])
        location_desc = st.text_input("နေရာအမည် (ဥပမာ - လှည်းတန်းမှတ်တိုင်အနီး)")
        incident_date = st.date_input("ဖြစ်ပွားသည့်ရက်စွဲ", date.today())
    
    with col2:
        # Latitude နဲ့ Longitude ကို User က ရိုက်စရာမလိုဘဲ မြေပုံကရတဲ့တန်ဖိုးကို အလိုအလျောက်ထည့်ပေးထားမည်
        lat_val = st.number_input("Latitude (Automatic)", 
                                  value=selected_lat if selected_lat else 0.0, format="%.6f")
        lon_val = st.number_input("Longitude (Automatic)", 
                                  value=selected_lon if selected_lon else 0.0, format="%.6f")
    
    submit_btn = st.form_submit_button("Submit Report")

    if submit_btn:
        # Validation: နေရာအမည်နဲ့ မြေပုံပေါ်မှာ နှိပ်ထားခြင်းရှိမရှိ စစ်ဆေးခြင်း
        if location_desc and selected_lat:
            # Data ကို CSV သိမ်းရန် စုစည်းခြင်း
            new_entry = pd.DataFrame([{
                'Incident_Type': incident_type,
                'Location_Name': location_desc,
                'Latitude': lat_val,
                'Longitude': lon_val,
                'Date': str(incident_date)
            }])
            
            # CSV ဖိုင်ထဲသို့ သိမ်းဆည်းခြင်း
            if not os.path.isfile('crime_data.csv'):
                new_entry.to_csv('crime_data.csv', index=False)
            else:
                new_entry.to_csv('crime_data.csv', mode='a', index=False, header=False)
            
            st.balloons() # အောင်မြင်ကြောင်း အောင်ပွဲခံသည့် Animation
            st.success("✅ သတင်းပေးပို့မှု အောင်မြင်ပါသည်။ လူထုလုံခြုံရေးအတွက် ကူညီပေးမှုကို ကျေးဇူးတင်ပါသည်။")
        else:
            st.error("⚠️ ကျေးဇူးပြု၍ မြေပုံပေါ်တွင် နေရာတစ်ခုကို အရင်နှိပ်ပေးပါ (သို့မဟုတ်) နေရာအမည်ကို ဖြည့်သွင်းပါ။")