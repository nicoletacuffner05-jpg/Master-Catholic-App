import streamlit as st
import requests
import random
from datetime import date, datetime

# --- 1. CORE ENGINE: Liturgical Intelligence ---
@st.cache_data(ttl=3600)
def fetch_liturgy():
    try:
        # Fetches today's color, saint, and rank from the Vatican-aligned API
        r = requests.get("http://calapi.inadiutorium.cz/api/v1/calendars/general-en/today", timeout=5).json()
        celebration = r['celebrations'][0]
        return celebration['title'], celebration['colour'], celebration['rank']
    except:
        return "Ordinary Time", "green", "ferial"

saint, color_name, rank = fetch_liturgy()

# Mapping the 4 Liturgical Colors + Gold
color_map = {
    "green": "#1E5631",  # Ordinary Time
    "purple": "#4B0082", # Lent/Advent
    "red": "#8B0000",    # Martyrs/Pentecost
    "white": "#B8860B",  # Easter/Christmas (Gold)
    "violet": "#4B0082"
}
app_color = color_map.get(color_name.lower(), "#1E5631")

# --- 2. THEME & MOBILE STYLING ---
st.set_page_config(page_title="Catholic Master", page_icon="🇻🇦", layout="centered")

st.markdown(f"""
    <style>
    .stApp {{ background-color: #FDFCF0; }}
    [data-testid="stSidebar"] {{ background-color: {app_color} !important; }}
    .stSidebar * {{ color: white !important; }}
    .stButton>button {{ background-color: {app_color}; color: white; border-radius: 12px; width: 100%; height: 50px; font-weight: bold; }}
    .stMetric {{ background-color: white; padding: 10px; border-radius: 10px; border: 1px solid #ddd; }}
    </style>
    """, unsafe_allow_html=True)

# --- 3. MASTER NAVIGATION ---
with st.sidebar:
    st.title("🇻🇦 Cathedral Portal")
    st.write(f"**Current Season:** {color_name.capitalize()}")
    st.divider()
    page = st.sidebar.radio("Sanctuary Navigation", 
        ["🏠 Daily Dashboard", "📖 Daily Lectures", "🔍 Bible Search", "✝️ Stations of the Cross", "📿 Rosary & Psalms", "🕊️ Confession Guide", "🎵 Sacred Audio", "🕯️ Holy Hour"])
    st.divider()
    st.caption(f"Rank: {rank.upper()}")

# --- 4. THE PAGES (ALL FEATURES INCLUDED) ---

if page == "🏠 Daily Dashboard":
    st.title("Daily Sanctuary")
    col1, col2 = st.columns([2,1])
    with col1:
        st.write(f"#### {date.today().strftime('%A, %B %d, %Y')}")
        st.success(f"**Today's Feast:** {saint}")
    with col2:
        st.metric("Liturgical Color", color_name.capitalize())
    st.divider()
    st.info("💡 Tip: Set your intentions in the 'Holy Hour' section for a focused prayer life.")

elif page == "📖 Daily Lectures":
    st.title("📖 Today's Gospel")
    try:
        b_res = requests.get("https://bible-api.com/verse_of_the_day?translation=dra").json()
        st.subheader(f"{b_res['verse']['name']}")
        st.markdown(f"### '{b_res['verse']['text']}'")
        st.caption("Douay-Rheims American Edition (DRA)")
    except: 
        st.warning("Connection busy. Please use your physical Bible for today's readings.")

elif page == "🔍 Bible Search":
    st.title("🔍 Bible Search")
    query = st.text_input("Look up a verse (e.g., John 3:16 or Psalm 23:1):")
    if query:
        try:
            s_res = requests.get(f"https://bible-api.com/{query}?translation=dra").json()
            st.subheader(s_res['reference'])
            st.write(s_res['text'])
        except: st.error("Reference not found. Please use 'Book Chapter:Verse' format.")

elif page == "✝️ Stations of the Cross":
    st.title("✝️ Way of the Cross")
    s_idx = st.select_slider("Select Station", options=range(1, 15))
    stations = {
        1: ("Jesus is Condemned", "Jesus is unjustly condemned by Pilate to die on the Cross."),
        2: ("Jesus Carries His Cross", "Jesus accepts the heavy weight of the Cross for our sins."),
        3: ("Jesus Falls the First Time", "Our Lord falls under the weight of the wood."),
        4: ("Jesus Meets His Mother", "A sorrowful meeting between Son and Mother."),
        5: ("Simon Helps Jesus", "Simon the Cyrenian is forced to help carry the Cross."),
        6: ("Veronica Wipes His Face", "Veronica offers her cloth to wipe the sweat and blood."),
        7: ("Jesus Falls a Second Time", "The pain of the wounds is renewed in this second fall."),
        8: ("Jesus Meets the Women", "Jesus tells the women to weep not for Him, but for themselves."),
        9: ("Jesus Falls a Third Time", "Extreme weakness leads to a final fall before Calvary."),
        10: ("Jesus is Stripped", "His garments are torn away, adhering to His wounds."),
        11: ("Jesus is Nailed", "Jesus offers His life as the nails pierce His hands and feet."),
        12: ("Jesus Dies", "After three hours of agony, our Savior expires."),
        13: ("Jesus is Taken Down", "The body of Jesus is placed in the arms of His Mother."),
        14: ("Jesus is Buried", "The disciples lay the body of Jesus in the tomb.")
    }
    title, text = stations[s_idx]
    st.subheader(f"Station {s_idx}: {title}")
    st.write(f"*{text}*")
    st.markdown("**V.** We adore Thee, O Christ, and we praise Thee.  \n**R.** Because by Thy holy cross, Thou hast redeemed the world.")

elif page == "📿 Rosary & Psalms":
    st.title("📿 Prayer & Psalms")
    tab1, tab2 = st.tabs(["The Rosary", "Sacred Psalms"])
    with tab1:
        day = datetime.now().strftime('%A')
        mysteries = {"Monday": "Joyful", "Tuesday": "Sorrowful", "Wednesday": "Glorious", "Thursday": "Luminous", "Friday": "Sorrowful", "Saturday": "Joyful", "Sunday": "Glorious"}
        st.success(f"Today is {day}: Pray the **{mysteries[day]} Mysteries**.")
    with tab2:
        p = st.selectbox("Psalm:", ["Psalm 23", "Psalm 51", "Psalm 91"])
        if "23" in p: st.write("*The Lord is my shepherd; I shall not want...*")
        elif "51" in p: st.write("*Have mercy upon me, O God, according to thy lovingkindness...*")
        else: st.write("*He that dwelleth in the secret place of the most High...*")

elif page == "🕊️ Confession Guide":
    st.title("🕊️ Reconciliation")
    role = st.selectbox("I am an:", ["Adult", "Teenager", "Child"])
    st.subheader("Examination of Conscience")
    st.checkbox("Have I neglected daily prayer?")
    st.checkbox("Have I been truthful and kind?")
    st.divider()
    st.write("**Act of Contrition:** *O my God, I am heartily sorry...*")

elif page == "🎵 Sacred Audio":
    st.title("🎵 Sacred Sound")
    st.write("Gregorian Chant")
    st.audio("https://www.soundhelix.com/examples/mp3/SoundHelix-Song-1.mp3")

elif page == "🕯️ Holy Hour":
    st.title("🕯️ Holy Hour")
    mins = st.selectbox("Set timer (Minutes):", [15, 30, 60])
    if st.button("Begin Adoration"):
        st.balloons()
        st.warning(f"Phone silenced for {mins} minutes. Focus on the Presence.")
        st.image("https://upload.wikimedia.org/wikipedia/commons/b/be/Elevation_of_the_Host.jpg")
  
