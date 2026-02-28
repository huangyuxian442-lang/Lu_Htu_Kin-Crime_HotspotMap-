SafeCircle Myanmar သည် မိမိမြို့နယ်အတွင်း ဖြစ်ပွားလေ့ရှိသော မှုခင်းများကို အချိန်နှင့်တပြေးညီ ကြည့်ရှုနိုင်ပြီး၊ မိမိသွားမည့်နေရာ၏ လုံခြုံရေးအခြေအနေကို ကြိုတင်စစ်ဆေးနိုင်သည့် Crime Mapping & Safety Awareness Application တစ်ခု ဖြစ်ပါသည်။

Features (အဓိက လုပ်ဆောင်ချက်များ)
Interactive Map: မှုခင်းဖြစ်ပွားရာနေရာများကို မြေပုံပေါ်တွင် အနီရောင် Circle Marker များဖြင့် ရှင်းလင်းစွာ ကြည့်ရှုနိုင်ခြင်း။

Satellite & Clean Views: Standard Map အပြင် Satellite မြေပုံအစစ်ဖြင့်ပါ ကြည့်ရှုနိုင်ခြင်း။

Safety Search: မိမိသွားမည့်နေရာ (Destination) ကို ရှာဖွေပြီး ၎င်းပတ်ဝန်းကျင်ရှိ မှုခင်းအန္တရာယ်ကို စစ်ဆေးနိုင်ခြင်း။

Easy Reporting: မြေပုံပေါ်တွင် တိုက်ရိုက် Pin ထောက်၍ မှုခင်းသတင်းပေးပို့နိုင်ခြင်း (Latitude/Longitude ရိုက်ရန် မလိုပါ)။

Data Analysis: မှုခင်းအမျိုးအစားနှင့် အချိန်အလိုက် ဖြစ်ပွားမှုနှုန်းကို Chart များဖြင့် လေ့လာနိုင်ခြင်း။

Tech Stack (အသုံးပြုထားသော နည်းပညာများ)
Language: Python 3.x

Framework: Streamlit

Mapping: Folium & Streamlit-Folium

Data: Pandas (CSV-based Storage)

Geocoding: Geopy (Nominatim)

Installation (စက်ထဲတွင် ထည့်သွင်းပုံ)
၁။ Project ကို Clone လုပ်ပါ သို့မဟုတ် Download ဆွဲပါ-

Bash
git clone https://github.com/yourusername/safecircle-myanmar.git
cd safecircle-myanmar
၂။ လိုအပ်သော Libraries များကို Install လုပ်ပါ-

Bash
pip install streamlit pandas folium streamlit-folium geopy plotly streamlit-js-eval
၃။ Application ကို Run ပါ-

Bash
streamlit run crime_app.py
📂 Project Structure
crime_app.py - Main Landing Page (Project အကြောင်း မိတ်ဆက်)

pages/

1_🗺️_Map_View.py - Interactive Map နှင့် Search Feature

2_📊_Analysis.py - မှုခင်းအချက်အလက်များကို Graph များဖြင့် ပြသခြင်း

3_📝_Report.py - မှုခင်းအသစ်များကို Pin ထောက်၍ တင်ပြခြင်း

crime_data.csv - မှုခင်းဒေတာများ သိမ်းဆည်းထားသည့်ဖိုင်

Safety Buffer Logic
ဤစနစ်သည် User သွားမည့်နေရာ၏ 1km radius (စိတ်ကြိုက်ချိန်ညှိနိုင်သည်) အတွင်းရှိ မှုခင်းများကို စစ်ဆေးပေးပါသည်။

Incident < 1: Safe Zone ✅

Incident 1-2: Moderate Risk 🟡

Incident > 3: High Risk Area ⚠️

👤 Author
Shwe Wutt Yee Hlaing - ( University of Computer Studies Taunggyi
)
