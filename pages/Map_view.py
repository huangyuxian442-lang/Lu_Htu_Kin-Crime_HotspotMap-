import streamlit as st
import pandas as pd
import folium
from streamlit_folium import st_folium
import os
from geopy.geocoders import Nominatim
from math import radians, cos, sin, asin, sqrt

# Page Configuration
st.set_page_config(page_title="SafeCircle Map", layout="wide")

# ၁။ အကွာအဝေးတွက်ချက်သည့် Function (Haversine Formula)
def calculate_distance(lat1, lon1, lat2, lon2):
    R = 6371 # ကမ္ဘာ့အချင်းဝက် (km)
    dLat, dLon = radians(lat2 - lat1), radians(lon2 - lon1)
    a = sin(dLat/2)**2 + cos(radians(lat1)) * cos(radians(lat2)) * sin(dLon/2)**2
    return R * 2 * asin(sqrt(a))

st.title("🗺️ Interactive Safety Map & Route Planner")
st.markdown("မှုခင်းတည်နေရာများကို ကြည့်ရှုရန်နှင့် သွားမည့်နေရာ၏ လုံခြုံရေးကို စစ်ဆေးရန်")

# CSV ဖိုင်ရှိမရှိ စစ်ဆေးခြင်း
if os.path.exists('crime_data.csv'):
    df = pd.read_csv('crime_data.csv')
    
    # --- SIDEBAR SETTINGS ---
    st.sidebar.header("🎨 Map Customization")
    
    # မြေပုံစတိုင် ရွေးချယ်မှု
    map_style = st.sidebar.selectbox("Choose Map Style", 
                                     ["Standard", "Satellite (Google)", "Clean Light"])
    
    st.sidebar.divider()
    st.sidebar.header("🔍 Destination Search")
    destination = st.sidebar.text_input("ဘယ်ကို သွားမလို့လဲ? (ဥပမာ- Hledan)", "")
    radius = st.sidebar.slider("Safety Buffer Radius (km)", 0.5, 5.0, 1.0)

    # Map Tiles သတ်မှတ်ခြင်း
    tiles, attr = "OpenStreetMap", "OpenStreetMap"
    if map_style == "Satellite (Google)":
        tiles = "https://mt1.google.com/vt/lyrs=y&x={x}&y={y}&z={z}"
        attr = "Google Satellite"
    elif map_style == "Clean Light":
        tiles = "cartodbpositron"
        attr = "CartoDB"

    dest_lat, dest_lon = None, None

    # နေရာကို Geocoding လုပ်ခြင်း (Lat/Lon ရှာခြင်း)
    if destination:
        try:
            geolocator = Nominatim(user_agent="safecircle_app_v1")
            location = geolocator.geocode(destination + ", Yangon")
            if location:
                dest_lat, dest_lon = location.latitude, location.longitude
                st.sidebar.success(f"📍 တည်နေရာတွေ့ရှိပါသည်")
            else:
                st.sidebar.error("နေရာရှာမတွေ့ပါ။ အမည်မှန်ကန်အောင် ရိုက်ပါ။")
        except:
            st.sidebar.warning("Search service is busy. Please wait.")

    # --- MAP BUILDING ---
    # User ရှာထားရင် အဲ့ဒီနေရာကို ဗဟိုပြုမယ်၊ မရှာထားရင် ရန်ကုန်ကို ဗဟိုပြုမယ်
    start_loc = [dest_lat, dest_lon] if dest_lat else [16.8409, 96.1735]
    m = folium.Map(location=start_loc, zoom_start=13, tiles=tiles, attr=attr)

    crime_in_radius = 0

    # ၂။ မှုခင်း Point များကို မြေပုံပေါ်တင်ခြင်း (CircleMarker သုံး၍ ပိုမိုထင်ရှားစေခြင်း)
    for _, row in df.iterrows():
        is_near = False
        if dest_lat:
            dist = calculate_distance(dest_lat, dest_lon, row['Latitude'], row['Longitude'])
            if dist <= radius:
                is_near = True
                crime_in_radius += 1
        
        # အဖြူစက်မပါဘဲ အနီရောင်ရင့်ရင့် CircleMarker
        folium.CircleMarker(
            location=[row['Latitude'], row['Longitude']],
            radius=10,
            color='darkred', # အနားသတ်အရောင်
            weight=2,
            fill=True,
            fill_color='red' if not dest_lat or is_near else 'orange', 
            fill_opacity=0.8,
            popup=f"<b>Incident:</b> {row['Incident_Type']}<br><b>Location:</b> {row['Location_Name']}",
            tooltip=row['Incident_Type']
        ).add_to(m)

    # ၃။ ရှာဖွေထားသော Destination ကို အပြာရောင် Pin ဖြင့်ပြခြင်း
    if dest_lat:
        folium.Marker(
            [dest_lat, dest_lon], 
            tooltip="Your Destination", 
            icon=folium.Icon(color='blue', icon='flag')
        ).add_to(m)
        
        # Buffer Circle ဆွဲခြင်း
        folium.Circle(
            [dest_lat, dest_lon], 
            radius=radius*1000, 
            color='blue', 
            fill=True, 
            fill_opacity=0.1
        ).add_to(m)
        
        # Safety Alert Feedback
        if crime_in_radius >= 3:
            st.error(f"⚠️ **High Risk Area:** {radius}km ပတ်လည်တွင် မှုခင်း {crime_in_radius} ခုရှိသည်။ သတိထားပါ။")
        elif crime_in_radius > 0:
            st.warning(f"🟡 **Moderate Risk:** {radius}km ပတ်လည်တွင် မှုခင်း {crime_in_radius} ခုရှိသည်။")
        else:
            st.success(f"✅ **Safe Zone:** ဤပတ်ဝန်းကျင်တွင် မှုခင်းမှတ်တမ်း မရှိပါ။ စိတ်ချစွာသွားနိုင်သည်။")

    # မြေပုံကို Display လုပ်ခြင်း
    st_folium(m, use_container_width=True, height=600)

else:
    st.warning("⚠️ CSV ဖိုင်မရှိသေးပါ။ ကျေးဇူးပြု၍ Report Page တွင် ဒေတာအရင်သွင်းပါ။")