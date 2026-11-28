import streamlit as st
import folium
from folium.plugins import MiniMap, Fullscreen
from streamlit_folium import st_folium
import math
import random
import time

# --- Page Setup ---
st.set_page_config(page_title="SST Map Master", page_icon="🗺️", layout="wide")

# --- Developer Info Sidebar ---
st.sidebar.title("👨‍💻 Developer Info")
st.sidebar.write("**Name:** Trimbakesh")
st.sidebar.write("**School:** PM SHRI KV BBK")
st.sidebar.info("Built for Class 10 SST Board Exam Preparation. Good luck!")

# --- Distance Calculator ---
def get_distance(lat1, lon1, lat2, lon2):
    R = 6371
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = math.sin(dlat/2)**2 + math.cos(math.radians(lat1))*math.cos(math.radians(lat2))*math.sin(dlon/2)**2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1-a))
    return R * c

# --- Complete Class 10 SST Syllabus Locations ---
LOCATIONS = [
    {"name": "History: Amritsar (Jallianwala Bagh incident)", "lat": 31.6340, "lon": 74.8723},
    {"name": "History: Chauri Chaura (Calling off Non-Cooperation)", "lat": 26.6427, "lon": 83.5855},
    {"name": "History: Dandi (Civil Disobedience Movement)", "lat": 20.8872, "lon": 72.8420},
    {"name": "History: Champaran (Movement of Indigo Planters)", "lat": 26.6470, "lon": 84.9089},
    {"name": "History: Ahmedabad (Cotton Mill Workers Satyagraha)", "lat": 23.0225, "lon": 72.5714},
    {"name": "History: Kheda (Peasant Satyagraha)", "lat": 22.7506, "lon": 72.6826},
    {"name": "History: Nagpur (INC Session Dec 1920)", "lat": 21.1458, "lon": 79.0882},
    {"name": "History: Madras (INC Session 1927)", "lat": 13.0827, "lon": 80.2707},
    {"name": "History: Calcutta (INC Session Sep 1920)", "lat": 22.5726, "lon": 88.3639},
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
    st.session_state.p1_score = 0
    st.session_state.p2_score = 0
    st.session_state.current_player = 1
    st.session_state.guessed = False
    st.session_state.pending_lat = None
    st.session_state.pending_lon = None
    st.session_state.guess_lat = None
    st.session_state.guess_lon = None
    st.session_state.start_time = 0

def next_q():
    st.session_state.idx += 1
    st.session_state.guessed = False
    st.session_state.pending_lat = None
    st.session_state.pending_lon = None
    st.session_state.guess_lat = None
    st.session_state.guess_lon = None
    st.session_state.start_time = time.time()
    
    if st.session_state.game_mode == "Local VS (Pass & Play)":
        st.session_state.current_player = 2 if st.session_state.current_player == 1 else 1

def reset_game():
    st.session_state.game_started = False
    st.session_state.guessed = False
    st.session_state.pending_lat = None
    st.session_state.pending_lon = None

def lock_location():
    st.session_state.guess_lat = st.session_state.pending_lat
    st.session_state.guess_lon = st.session_state.pending_lon
    st.session_state.guessed = True

st.title("🗺️ Class 10 SST Map Master")

# --- Startup Screen / Main Menu ---
if not st.session_state.game_started:
    st.write("### Welcome! Configure your game:")
    
    col1, col2 = st.columns(2)
    with col1:
        syllabus_area = st.selectbox("Select Syllabus Area:", ["All Topics (Mixed)", "History Only", "Geography Only"])
    with col2:
        game_mode = st.selectbox("Select Game Mode:", ["Standard (5 Questions)", "Unlimited Practice", "Time Attack (15s limit)", "Local VS (Pass & Play)"])
    
    if st.button("Start Game", type="primary", use_container_width=True):
        st.session_state.game_mode = game_mode
        
        if syllabus_area == "History Only":
            pool = [loc for loc in LOCATIONS if loc["name"].startswith("History")]
        elif syllabus_area == "Geography Only":
            pool = [loc for loc in LOCATIONS if not loc["name"].startswith("History")]
        else:
            pool = LOCATIONS
            
        if game_mode == "Unlimited Practice":
            st.session_state.q_list = random.sample(pool, len(pool))
        elif game_mode == "Local VS (Pass & Play)":
            st.session_state.q_list = random.sample(pool, min(10, len(pool)))
        else:
            st.session_state.q_list = random.sample(pool, min(5, len(pool)))
            
        st.session_state.idx = 0
        st.session_state.score = 0
        st.session_state.p1_score = 0
        st.session_state.p2_score = 0
        st.session_state.current_player = 1
        st.session_state.start_time = time.time()
        st.session_state.game_started = True
        st.rerun()

# --- Active Game Logic ---
else:
    if st.session_state.idx < len(st.session_state.q_list):
        current_loc = st.session_state.q_list[st.session_state.idx]
        mode = st.session_state.game_mode
        
        col1, col2 = st.columns([3, 1])
        with col1:
            if mode == "Local VS (Pass & Play)":
                player_color = "🔵" if st.session_state.current_player == 1 else "🔴"
                st.subheader(f"Round {(st.session_state.idx // 2) + 1} of 5 - {player_color} Player {st.session_state.current_player}'s Turn")
            elif mode == "Unlimited Practice":
                st.subheader(f"Question {st.session_state.idx + 1}")
            else:
                st.subheader(f"Question {st.session_state.idx + 1} of {len(st.session_state.q_list)}")
                
            st.markdown(f"### 📍 Find: **{current_loc['name']}**")
            
        with col2:
            if mode == "Local VS (Pass & Play)":
                st.markdown(f"**P1 Score:** {st.session_state.p1_score}")
                st.markdown(f"**P2 Score:** {st.session_state.p2_score}")
            else:
                st.markdown(f"### Score: {st.session_state.score}")
        
        # UI for Locking the Location
        if st.session_state.pending_lat and not st.session_state.guessed:
            st.warning("📍 Point selected! Click below to confirm.")
            st.button("🔒 Lock Location", on_click=lock_location, type="primary", use_container_width=True)
        elif not st.session_state.guessed:
            st.info("Click anywhere on the map to place your pointer.")

        # --- Enhanced Map Logic ---
        # Base map setup
        m = folium.Map(location=[22.0, 79.0], zoom_start=4.5, min_zoom=4)
        
        # Add cool plugins
        Fullscreen(position='topleft').add_to(m)
        MiniMap(toggle_display=True, position='bottomright').add_to(m)
        
        # Add layer control for Satellite vs Street Map
        folium.TileLayer(
            'https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}',
            attr='Esri',
            name='Satellite View'
        ).add_to(m)
        folium.LayerControl().add_to(m)
        
        # Show pending pointer if user clicked but hasn't locked
        if st.session_state.pending_lat and not st.session_state.guessed:
            folium.Marker(
                (st.session_state.pending_lat, st.session_state.pending_lon), 
                tooltip="Pending Guess", 
                icon=folium.Icon(color="blue", icon="pushpin")
            ).add_to(m)
        
        # Show final results if locked
        if st.session_state.guessed:
            actual_coords = (current_loc['lat'], current_loc['lon'])
            guess_coords = (st.session_state.guess_lat, st.session_state.guess_lon)
            
            folium.Marker(actual_coords, tooltip="Correct Location", icon=folium.Icon(color="green", icon="check")).add_to(m)
            folium.Marker(guess_coords, tooltip="Your Locked Guess", icon=folium.Icon(color="red", icon="remove")).add_to(m)
            folium.PolyLine([actual_coords, guess_coords], color="blue", weight=2, dash_array="5").add_to(m)
        
        # Render the map
        map_data = st_folium(m, width=1200, height=600, key=f"map_{st.session_state.idx}_{st.session_state.guessed}")
        
        # Handle map clicks for the pointer
        if map_data and map_data.get("last_clicked") and not st.session_state.guessed:
            new_lat = map_data["last_clicked"]["lat"]
            new_lon = map_data["last_clicked"]["lng"]
            
            # If the user clicked a new spot, update the pending coordinates and refresh
            if st.session_state.pending_lat != new_lat or st.session_state.pending_lon != new_lon:
                st.session_state.pending_lat = new_lat
                st.session_state.pending_lon = new_lon
                st.rerun()

        # Scoring Logic (Happens after pressing the Lock button)
        if st.session_state.guessed:
            time_taken = time.time() - st.session_state.start_time
            dist = get_distance(st.session_state.guess_lat, st.session_state.guess_lon, current_loc['lat'], current_loc['lon'])
            
            pts = 0
            if dist < 50: pts = 100
            elif dist < 150: pts = 80
            elif dist < 300: pts = 50
            elif dist < 500: pts = 20
            
            if mode == "Time Attack (15s limit)":
                if time_taken > 15:
                    pts = 0
                    st.error(f"⏰ Time's up! You took {time_taken:.1f} seconds. (0 points)")
                else:
                    st.success(f"⚡ Fast! You answered in {time_taken:.1f} seconds.")
            
            if mode == "Local VS (Pass & Play)":
                if st.session_state.current_player == 1:
                    st.session_state.p1_score += pts
                else:
                    st.session_state.p2_score += pts
            else:
                st.session_state.score += pts
            
            st.info(f"You were **{int(dist)} km** away! Earned **{pts} points**.")
            st.button("Next Question", on_click=next_q, type="primary")

    else:
        st.balloons()
        if st.session_state.game_mode == "Local VS (Pass & Play)":
            st.success("🎉 Game Over!")
            st.write(f"### Player 1: {st.session_state.p1_score} | Player 2: {st.session_state.p2_score}")
            if st.session_state.p1_score > st.session_state.p2_score:
                st.write("## 🔵 Player 1 Wins!")
            elif st.session_state.p2_score > st.session_state.p1_score:
                st.write("## 🔴 Player 2 Wins!")
            else:
                st.write("## 🤝 It's a Tie!")
        else:
            max_score = len(st.session_state.q_list) * 100
            st.success(f"🎉 Game Over! Final Score: {st.session_state.score} / {max_score}")
            
        st.button("Return to Main Menu", on_click=reset_game)
