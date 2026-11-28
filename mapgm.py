import streamlit as st
import folium
from streamlit_folium import st_folium
import math
import random

# Page setup
st.set_page_config(page_title="SST Map Master", page_icon="🗺️", layout="centered")

# --- Haversine Distance (Calculates km between two coordinates) ---
def get_distance(lat1, lon1, lat2, lon2):
    R = 6371  # Earth radius in km
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = math.sin(dlat/2)**2 + math.cos(math.radians(lat1))*math.cos(math.radians(lat2))*math.sin(dlon/2)**2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1-a))
    return R * c

# --- Complete Class 10 SST Syllabus Locations ---
LOCATIONS = [
    # --- HISTORY ---
    {"name": "History: Amritsar (Jallianwala Bagh incident)", "lat": 31.6340, "lon": 74.8723},
    {"name": "History: Chauri Chaura (Calling off Non-Cooperation)", "lat": 26.6427, "lon": 83.5855},
    {"name": "History: Dandi (Civil Disobedience Movement)", "lat": 20.8872, "lon": 72.8420},
    {"name": "History: Champaran (Movement of Indigo Planters)", "lat": 26.6470, "lon": 84.9089},
    {"name": "History: Ahmedabad (Cotton Mill Workers Satyagraha)", "lat": 23.0225, "lon": 72.5714},
    {"name": "History: Kheda (Peasant Satyagraha)", "lat": 22.7506, "lon": 72.6826},
    {"name": "History: Nagpur (INC Session Dec 1920)", "lat": 21.1458, "lon": 79.0882},
    {"name": "History: Madras (INC Session 1927)", "lat": 13.0827, "lon": 80.2707},
    {"name": "History: Calcutta (INC Session Sep 1920)", "lat": 22.5726, "lon": 88.3639},

    # --- GEOGRAPHY ---
    {"name": "Dam: Salal", "lat": 33.1517, "lon": 74.8055},
    {"name": "Dam: Bhakra Nangal", "lat": 31.4093, "lon": 76.3204},
    {"name": "Dam: Tehri", "lat": 30.3789, "lon": 78.4800},
    {"name": "Dam: Rana Pratap Sagar", "lat": 24.9283, "lon": 75.5861},
    {"name": "Dam: Sardar Sarovar", "lat": 21.8315, "lon": 73.7490},
    {"name": "Dam: Hirakud", "lat": 21.5273, "lon": 83.8741},
    {"name": "Dam: Nagarjuna Sagar", "lat": 16.5768, "lon": 79.3134},
    {"name": "Dam: Tungabhadra", "lat": 15.2447, "lon": 76.3314},
    {"name": "Iron Ore Mine: Mayurbhanj", "lat": 21.9333, "lon": 86.7333},
    {"name": "Iron Ore Mine: Durg", "lat": 21.1904, "lon": 81.2849},
    {"name": "Iron Ore Mine: Bailadila", "lat": 18.7303, "lon": 81.2335},
    {"name": "Iron Ore Mine: Bellary", "lat": 15.1394, "lon": 76.9214},
    {"name": "Iron Ore Mine: Kudremukh", "lat": 13.2505, "lon": 75.2507},
    {"name": "Coal Mine: Raniganj", "lat": 23.6153, "lon": 87.1332},
    {"name": "Coal Mine: Bokaro", "lat": 23.7787, "lon": 85.9786},
    {"name": "Coal Mine: Talcher", "lat": 20.9502, "lon": 85.2262},
    {"name": "Coal Mine: Neyveli", "lat": 11.5956, "lon": 79.4883},
    {"name": "Oil Field: Digboi", "lat": 27.3879, "lon": 95.6315},
    {"name": "Oil Field: Naharkatia", "lat": 27.2797, "lon": 95.3414},
    {"name": "Oil Field: Mumbai High (Offshore)", "lat": 19.3873, "lon": 71.3283},
    {"name": "Oil Field: Bassien (Offshore)", "lat": 19.3516, "lon": 72.0305},
    {"name": "Oil Field: Kalol", "lat": 23.2384, "lon": 72.4975},
    {"name": "Oil Field: Ankleshwar", "lat": 21.6264, "lon": 73.0152},
    {"name": "Power Plant: Namrup (Thermal)", "lat": 27.1859, "lon": 95.3400},
    {"name": "Power Plant: Singrauli (Thermal)", "lat": 24.1953, "lon": 82.6841},
    {"name": "Power Plant: Ramagundam (Thermal)", "lat": 18.7618, "lon": 79.4842},
    {"name": "Power Plant: Narora (Nuclear)", "lat": 28.1963, "lon": 78.3846},
    {"name": "Power Plant: Kakrapara (Nuclear)", "lat": 21.2336, "lon": 73.3486},
    {"name": "Power Plant: Tarapur (Nuclear)", "lat": 19.8291, "lon": 72.6586},
    {"name": "Power Plant: Kalpakkam (Nuclear)", "lat": 12.5562, "lon": 80.1751},
    {"name": "Textile Center: Mumbai", "lat": 19.0760, "lon": 72.8777},
    {"name": "Textile Center: Indore", "lat": 22.7196, "lon": 75.8577},
    {"name": "Textile Center: Surat", "lat": 21.1702, "lon": 72.8311},
    {"name": "Textile Center: Kanpur", "lat": 26.4499, "lon": 80.3319},
    {"name": "Textile Center: Coimbatore", "lat": 11.0168, "lon": 76.9558},
    {"name": "Steel Plant: Durgapur", "lat": 23.5204, "lon": 87.3119},
    {"name": "Steel Plant: Bokaro", "lat": 23.7787, "lon": 85.9786},
    {"name": "Steel Plant: Jamshedpur", "lat": 22.8046, "lon": 86.2029},
    {"name": "Steel Plant: Bhilai", "lat": 21.1938, "lon": 81.3509},
    {"name": "Steel Plant: Vijayanagar", "lat": 15.1925, "lon": 76.6669},
    {"name": "Steel Plant: Salem", "lat": 11.6643, "lon": 78.1460},
    {"name": "Software Park: Noida", "lat": 28.5355, "lon": 77.3910},
    {"name": "Software Park: Gandhinagar", "lat": 23.2156, "lon": 72.6369},
    {"name": "Software Park: Mumbai", "lat": 19.0760, "lon": 72.8777},
    {"name": "Software Park: Pune", "lat": 18.5204, "lon": 73.8567},
    {"name": "Software Park: Hyderabad", "lat": 17.3850, "lon": 78.4867},
    {"name": "Software Park: Bengaluru", "lat": 12.9716, "lon": 77.5946},
    {"name": "Software Park: Chennai", "lat": 13.0827, "lon": 80.2707},
    {"name": "Software Park: Thiruvananthapuram", "lat": 8.5241, "lon": 76.9366},
    {"name": "Major Port: Kandla", "lat": 23.0183, "lon": 70.2227},
    {"name": "Major Port: Mumbai", "lat": 18.9667, "lon": 72.8333},
    {"name": "Major Port: Marmagao", "lat": 15.4052, "lon": 73.8016},
    {"name": "Major Port: New Mangalore", "lat": 12.9348, "lon": 74.8055},
    {"name": "Major Port: Kochi", "lat": 9.9312, "lon": 76.2673},
    {"name": "Major Port: Tuticorin", "lat": 8.7642, "lon": 78.1348},
    {"name": "Major Port: Chennai", "lat": 13.0827, "lon": 80.2707},
    {"name": "Major Port: Visakhapatnam", "lat": 17.6868, "lon": 83.2185},
    {"name": "Major Port: Paradip", "lat": 20.2642, "lon": 86.6710},
    {"name": "Major Port: Haldia", "lat": 22.0257, "lon": 88.0583},
    {"name": "Airport: Amritsar (Raja Sansi)", "lat": 31.7096, "lon": 74.7973},
    {"name": "Airport: Delhi (Indira Gandhi)", "lat": 28.5562, "lon": 77.1000},
    {"name": "Airport: Mumbai (Chhatrapati Shivaji)", "lat": 19.0896, "lon": 72.8656},
    {"name": "Airport: Chennai (Meenam Bakkam)", "lat": 12.9941, "lon": 80.1709},
    {"name": "Airport: Kolkata (Netaji Subhash Chandra Bose)", "lat": 22.6520, "lon": 88.4463},
    {"name": "Airport: Hyderabad (Rajiv Gandhi)", "lat": 17.2403, "lon": 78.4294}
]

# --- Game State Initialization ---
if "game_started" not in st.session_state:
    st.session_state.game_started = False
    st.session_state.q_list = []
    st.session_state.idx = 0
    st.session_state.score = 0
    st.session_state.guessed = False
    st.session_state.guess_lat = None
    st.session_state.guess_lon = None

def next_q():
    st.session_state.idx += 1
    st.session_state.guessed = False
    st.session_state.guess_lat = None
    st.session_state.guess_lon = None

def reset_game():
    st.session_state.game_started = False
    st.session_state.guessed = False

st.title("🗺️ Class 10 SST Map Master")

# --- Startup Screen / Category Filter ---
if not st.session_state.game_started:
    st.write("### Welcome! Choose your practice mode:")
    mode = st.radio("Select Syllabus Area:", ["All Topics (Mixed)", "History Only", "Geography Only"])
    
    st.write("Click on the map to plot the syllabus location. The closer you are, the higher your score!")
    
    if st.button("Start Game", type="primary"):
        # Filter the location pool based on user selection
        if mode == "History Only":
            pool = [loc for loc in LOCATIONS if loc["name"].startswith("History")]
        elif mode == "Geography Only":
            pool = [loc for loc in LOCATIONS if not loc["name"].startswith("History")]
        else:
            pool = LOCATIONS
            
        # Select 5 random questions from the filtered pool
        st.session_state.q_list = random.sample(pool, min(5, len(pool)))
        st.session_state.idx = 0
        st.session_state.score = 0
        st.session_state.game_started = True
        st.rerun()

# --- Active Game Logic ---
else:
    if st.session_state.idx < len(st.session_state.q_list):
        current_loc = st.session_state.q_list[st.session_state.idx]
        
        col1, col2 = st.columns([3, 1])
        with col1:
            st.subheader(f"Question {st.session_state.idx + 1} of {len(st.session_state.q_list)}")
            st.markdown(f"### 📍 Find: **{current_loc['name']}**")
        with col2:
            st.markdown(f"### Score: {st.session_state.score}")
        
        # Initialize the map of India
        m = folium.Map(location=[22.0, 79.0], zoom_start=4.5, min_zoom=4)
        
        # If the user has made a guess, show the results on the map
        if st.session_state.guessed:
            actual_coords = (current_loc['lat'], current_loc['lon'])
            guess_coords = (st.session_state.guess_lat, st.session_state.guess_lon)
            
            folium.Marker(actual_coords, tooltip="Correct Location", icon=folium.Icon(color="green", icon="check")).add_to(m)
            folium.Marker(guess_coords, tooltip="Your Guess", icon=folium.Icon(color="red", icon="remove")).add_to(m)
            folium.PolyLine([actual_coords, guess_coords], color="blue", weight=2, dash_array="5").add_to(m)
        
        # Render the map
        map_data = st_folium(m, width=700, height=500, key=f"map_{st.session_state.idx}_{st.session_state.guessed}")
        
        # Handle user clicking the map
        if map_data and map_data.get("last_clicked") and not st.session_state.guessed:
            st.session_state.guess_lat = map_data["last_clicked"]["lat"]
            st.session_state.guess_lon = map_data["last_clicked"]["lng"]
            st.session_state.guessed = True
            st.rerun()

        # Calculate score after a guess
        if st.session_state.guessed:
            dist = get_distance(st.session_state.guess_lat, st.session_state.guess_lon, current_loc['lat'], current_loc['lon'])
            
            # Scoring logic based on proximity
            pts = 0
            if dist < 50: pts = 100
            elif dist < 150: pts = 80
            elif dist < 300: pts = 50
            elif dist < 500: pts = 20
            
            st.session_state.score += pts
            
            st.info(f"You were **{int(dist)} km** away! You earned **{pts} points**.")
            st.button("Next Question", on_click=next_q, type="primary")

    else:
        # End of game screen
        st.balloons()
        max_score = len(st.session_state.q_list) * 100
        st.success(f"🎉 Game Over! Final Score: {st.session_state.score} / {max_score}")
        
        percentage = (st.session_state.score / max_score) * 100
        if percentage >= 80:
            st.write("🔥 You are a Map Master! Board exams stand no chance.")
        elif percentage >= 50:
            st.write("👍 Good job! Just a little more practice needed.")
        else:
            st.write("📚 Keep practicing your syllabus maps!")
            
        st.button("Return to Main Menu", on_click=reset_game)